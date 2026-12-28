;;; snakeoil-items.el --- Go through the items of a model -*- lexical-binding: t; -*-

;; SPDX-License-Identifier: MPL-2.0

;;; Commentary:

;; The items of a model file (requirements, parts, state machines, connections ...), how mature
;; each one is, and commands to walk through them or list them.

;;; Code:

(require 'cl-lib)
(require 'seq)
(require 'subr-x)
(require 'treesit)

(defface snakeoil-current-item '((t :inherit highlight :extend t))
  "Face of the item that is being looked at."
  :group 'python)

(cl-defstruct snakeoil-item name kind id beg end column maturity doc)

(defvar-local snakeoil-item--current nil "Overlay on the item being looked at.")

(defconst snakeoil-file-item "(file)" "Name of the item for the file as a whole.")

(defvar snakeoil-item-kinds
  '(("Part" . "part") ("StateMachine" . "state machine") ("State" . "state")
    ("PortDef" . "port") ("Action" . "action") ("Attribute" . "type") ("Enum" . "type")
    ("Requirement" . "requirement") ("Derivation" . "derivation"))
  "Base class and the kind it gives.  Other libraries add their own.")

;;;; Items

(defun snakeoil-item--text (node) (and node (treesit-node-text node t)))
(defun snakeoil-item--field (node name) (treesit-node-child-by-field-name node name))

(defun snakeoil-item--last-name (text)
  "TEXT without a module in front: so.Part gives Part."
  (car (last (split-string text "\\." t))))

(defun snakeoil-item--decorators (outer)
  "Texts of the decorators of OUTER."
  (mapcar #'snakeoil-item--text
          (seq-filter (lambda (n) (equal (treesit-node-type n) "decorator"))
                      (treesit-node-children outer t))))

(defun snakeoil-item--doc (block)
  "Docstring in BLOCK without quotes, or nil."
  (let* ((first (seq-find (lambda (n) (not (equal (treesit-node-type n) "comment")))
                          (and block (treesit-node-children block t))))
         (string (and first (if (equal (treesit-node-type first) "expression_statement")
                                (treesit-node-child first 0 t)
                              first))))
    (when (and string (equal (treesit-node-type string) "string"))
      (let ((text (string-trim (snakeoil-item--text string) "[rRuU]?\\(?:\"\"\"\\|'''\\|[\"']\\)"
                               "\\(?:\"\"\"\\|'''\\|[\"']\\)")))
        (unless (string-blank-p text) (string-trim text))))))

(defun snakeoil-item--constraint-p (block)
  "Non-nil if BLOCK defines `constraint'."
  (seq-some (lambda (n)
              (string-match-p "\\`\\(?:@staticmethod\\s-+\\)?\\(?:def constraint\\_>\\|constraint\\s-*=\\)"
                              (snakeoil-item--text n)))
            (treesit-node-children block t)))

(defun snakeoil-item--kind (node decorators known)
  "Kind of the class or function NODE with DECORATORS; KNOWN maps names to kinds."
  (let ((marks (mapconcat #'identity decorators " ")))
    (cond
     ((string-match-p "@\\(?:\\w+\\.\\)?requirement\\_>" marks) "requirement")
     ((string-match-p "@\\(?:\\w+\\.\\)?\\(?:on\\|after\\|transition\\)\\_>" marks) "transition")
     ((equal (treesit-node-type node) "class_definition")
      (let* ((bases (snakeoil-item--field node "superclasses"))
             (names (mapcar (lambda (n) (snakeoil-item--last-name (snakeoil-item--text n)))
                            (and bases (treesit-node-children bases t)))))
        (or (seq-some (lambda (n) (or (cdr (assoc n snakeoil-item-kinds))
                                      (cdr (assoc n known))))
                      names)
            "class"))))))

(defun snakeoil-item--maturity (kind function-p block doc)
  "How far an item of KIND with BLOCK and DOC is."
  (cond ((equal kind "requirement")
         (cond ((or function-p (snakeoil-item--constraint-p block)) "exact")
               (doc "only words")
               (t "only a name")))
        (doc "described")
        (t "no description")))

(defun snakeoil-item--walk (parent prefix known)
  "Items below the node PARENT; PREFIX is the path so far, KNOWN the kinds by name."
  (let (found)
    (dolist (outer (treesit-node-children parent t))
      (let* ((decorated (equal (treesit-node-type outer) "decorated_definition"))
             (node (if decorated (snakeoil-item--field outer "definition") outer))
             (function-p (equal (treesit-node-type node) "function_definition"))
             (class-p (equal (treesit-node-type node) "class_definition")))
        (cond
         ((or function-p class-p)
          (let* ((marks (and decorated (snakeoil-item--decorators outer)))
                 (kind (or (snakeoil-item--kind node marks known)
                           (and function-p (string-empty-p prefix) "example run")))
                 (short (snakeoil-item--text (snakeoil-item--field node "name")))
                 (block (snakeoil-item--field node "body"))
                 (doc (snakeoil-item--doc block))
                 (id (seq-some (lambda (m)
                                 (and (string-match "\\_<id\\s-*=\\s-*[\"']\\([^\"']+\\)" m)
                                      (match-string 1 m)))
                               marks)))
            (when kind
              (push (cons short kind) known)
              (push (make-snakeoil-item
                     :name (concat prefix short) :kind kind :id id :doc doc
                     :beg (treesit-node-start outer) :end (treesit-node-end outer)
                     :column (save-excursion (goto-char (treesit-node-start outer))
                                             (current-column))
                     :maturity (snakeoil-item--maturity kind function-p block doc))
                    found)
              (when (and class-p (not (equal kind "requirement")))
                (setq found (append (reverse (snakeoil-item--walk
                                              block (concat prefix short ".") known))
                                    found))))))
         ((string-match "\\`\\(\\w+\\)\\s-*=\\s-*\\(?:\\w+\\.\\)?connect(" (snakeoil-item--text node))
          (push (make-snakeoil-item
                 :name (concat prefix (match-string 1 (snakeoil-item--text node)))
                 :kind "connection" :maturity "exact"
                 :beg (treesit-node-start node) :end (treesit-node-end node)
                 :column (save-excursion (goto-char (treesit-node-start node))
                                         (current-column)))
                found)))))
    (nreverse found)))

(defun snakeoil-items ()
  "The items of the current buffer in the order of the file."
  (unless (treesit-ready-p 'python t)
    (user-error "The tree-sitter grammar for Python is missing"))
  (save-restriction
    (widen)
    (let* ((root (treesit-parser-root-node (treesit-parser-create 'python)))
           (doc (snakeoil-item--doc root)))
      (cons (make-snakeoil-item
             :name snakeoil-file-item :kind "file" :doc doc :column 0
             :beg (point-min) :end (point-max)
             :maturity (if doc "described" "no description"))
            (snakeoil-item--walk root "" nil)))))

(defun snakeoil-item-find (name)
  "The item called NAME (or with NAME as ID) in the current buffer."
  (or (seq-find (lambda (i) (or (equal name (snakeoil-item-name i))
                                (equal name (snakeoil-item-id i))))
                (snakeoil-items))
      (user-error "No item '%s'" name)))

;;;; Showing and moving

(defun snakeoil-item-show (item)
  "Move to ITEM and highlight it, unless it is the whole file."
  (let ((beg (snakeoil-item-beg item)))
    (snakeoil-item-highlight
     beg (if (equal (snakeoil-item-kind item) "file") beg (snakeoil-item-end item)))))

(defun snakeoil-item-highlight (beg end)
  "Move to BEG and highlight the text up to END."
  (goto-char beg)
  (if (overlayp snakeoil-item--current)
      (move-overlay snakeoil-item--current beg end)
    (setq snakeoil-item--current (make-overlay beg end))
    (overlay-put snakeoil-item--current 'face 'snakeoil-current-item))
  (let ((window (get-buffer-window (current-buffer) t)))
    (when window
      (set-window-point window beg)
      (with-selected-window window (recenter 3)))))

(defun snakeoil-next-item (&optional back)
  "Go to the next item; with BACK to the previous one."
  (interactive)
  (let* ((others (cdr (snakeoil-items)))
         (item (if back
                   (seq-find (lambda (i) (< (snakeoil-item-beg i) (point))) (reverse others))
                 (seq-find (lambda (i) (> (snakeoil-item-beg i) (point))) others))))
    (unless item (user-error "No further item"))
    (snakeoil-item-show item)
    (message "%s" (snakeoil-item-line item))))

(defun snakeoil-previous-item () "Go to the previous item." (interactive) (snakeoil-next-item t))

(defun snakeoil-item-line (item)
  "One line about ITEM."
  (format "%d: %s %s%s [%s]" (line-number-at-pos (snakeoil-item-beg item) t)
          (snakeoil-item-kind item) (snakeoil-item-name item)
          (if (snakeoil-item-id item) (format " (%s)" (snakeoil-item-id item)) "")
          (snakeoil-item-maturity item)))

(defun snakeoil-list-items ()
  "Show all items of this file with how mature they are."
  (interactive)
  (let ((source buffer-file-name)
        (lines (mapcar #'snakeoil-item-line (snakeoil-items))))
    (with-current-buffer (get-buffer-create "*snakeoil items*")
      (let ((inhibit-read-only t))
        (erase-buffer)
        (dolist (line lines) (insert source ":" line "\n")))
      (grep-mode)
      (goto-char (point-min))
      (display-buffer (current-buffer)))))

(provide 'snakeoil-items)
;;; snakeoil-items.el ends here
