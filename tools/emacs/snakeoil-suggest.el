;;; snakeoil-suggest.el --- Suggestions of an agent in a model file -*- lexical-binding: t; -*-

;; SPDX-License-Identifier: MPL-2.0

;;; Commentary:

;; An agent shows a text below the item it belongs to.  Only the person accepts it, and
;; nothing is saved for them.  C-c C-a accepts (while one is pending), C-c C-k rejects with a reason.
;; A long text is shown there only in part, because point cannot move into it; the whole of it opens
;; in a window of its own, where it scrolls and the same keys answer.  C-c C-l opens it again.
;;
;; M-x snakeoil-enable-claude-tools offers the tools to Claude.  It needs claude-code-ide,
;; which is optional: without it everything else of the mode works.

;;; Code:

(require 'easymenu)
(require 'snakeoil-items)

(defface snakeoil-suggestion-face '((t :inherit diff-added :extend t))
  "Face of a suggested text."
  :group 'python)
(defface snakeoil-suggestion-reason '((t :inherit font-lock-comment-face :weight bold))
  "Face of the reason and the keys of a suggestion."
  :group 'python)

(defcustom snakeoil-suggest-lines 12
  "The most lines of a suggestion shown below its item.
A longer one is opened in a window of its own, where it can be scrolled."
  :type 'integer :group 'python)

(cl-defstruct snakeoil-suggestion
  item how text reason original overlay (state "pending") (comment ""))

(defvar-local snakeoil-suggest--all nil "Suggestions of this buffer, newest first.")
;; A change between derived modes must not lose what waits for an answer.
(put 'snakeoil-suggest--all 'permanent-local t)

(defun snakeoil-suggest--indent (text column)
  "TEXT with its own common indentation replaced by COLUMN blanks."
  (with-temp-buffer
    (insert (string-trim text "\n+" "[\n ]+"))
    (let ((least most-positive-fixnum))
      (goto-char (point-min))
      (while (not (eobp))
        (unless (looking-at-p "\\s-*$") (setq least (min least (current-indentation))))
        (forward-line 1))
      (goto-char (point-min))
      (while (not (eobp))
        (if (looking-at-p "\\s-*$")
            (delete-region (point) (line-end-position))
          (delete-char least)
          (insert (make-string column ?\s)))
        (forward-line 1)))
    (buffer-string)))

(defun snakeoil-suggest--pending ()
  "Pending suggestions of the buffer in the order of the file."
  (sort (seq-filter (lambda (s) (equal (snakeoil-suggestion-state s) "pending"))
                    snakeoil-suggest--all)
        (lambda (a b) (< (overlay-start (snakeoil-suggestion-overlay a))
                         (overlay-start (snakeoil-suggestion-overlay b))))))

(defun snakeoil-suggest--head (how reason)
  "The line above a suggestion: HOW it is meant, its REASON and the keys."
  (format "── %s: %s   [C-c C-a accept, C-c C-k reject]\n"
          (if (equal how "replace") "Instead" "New, after this") reason))

(defun snakeoil-suggest--beginning (text)
  "TEXT as it is shown below its item: at most `snakeoil-suggest-lines' lines."
  (let* ((lines (split-string text "\n"))
         (more (- (length lines) snakeoil-suggest-lines)))
    (if (<= more 0)
        (propertize text 'face 'snakeoil-suggestion-face)
      (concat (propertize (string-join (seq-take lines snakeoil-suggest-lines) "\n")
                          'face 'snakeoil-suggestion-face)
              (propertize (format "\n── %d more lines: C-c C-l shows all of it" more)
                          'face 'snakeoil-suggestion-reason)))))

(defun snakeoil-suggest (name how text reason)
  "Show TEXT below the item NAME with REASON; HOW is \"replace\" or \"after\"."
  (unless (member how '("replace" "after")) (user-error "How must be replace or after"))
  (let* ((item (snakeoil-item-find name))
         (file-p (equal (snakeoil-item-kind item) "file")))
    (when (and file-p (equal how "replace")) (user-error "The whole file cannot be replaced"))
    (when (seq-find (lambda (s) (equal (snakeoil-suggestion-item s) (snakeoil-item-name item)))
                    (snakeoil-suggest--pending))
      (user-error "'%s' has a suggestion that is not answered yet" name))
    (let* ((new (snakeoil-suggest--indent text (snakeoil-item-column item)))
           (beg (snakeoil-item-beg item)) (end (snakeoil-item-end item))
           (overlay (make-overlay beg end nil nil nil)))
      (overlay-put overlay 'after-string
                   (concat "\n"
                           (propertize (snakeoil-suggest--head how reason) 'face 'snakeoil-suggestion-reason)
                           (snakeoil-suggest--beginning new) "\n"))
      (push (make-snakeoil-suggestion
             :item (snakeoil-item-name item) :how how :text new :reason reason
             :original (buffer-substring-no-properties beg end) :overlay overlay)
            snakeoil-suggest--all)
      (snakeoil-item-show item)
      (when file-p (goto-char (point-max)))
      (when (> (length (split-string new "\n")) snakeoil-suggest-lines)
        (snakeoil-suggest-view (car snakeoil-suggest--all))))))

(defun snakeoil-suggest--at-point ()
  "The pending suggestion at point, or the only one there is."
  (let ((pending (snakeoil-suggest--pending)))
    (or (car (last (seq-filter
                    (lambda (s) (let ((o (snakeoil-suggestion-overlay s)))
                                  (<= (overlay-start o) (point) (overlay-end o))))
                    pending)))
        (and (null (cdr pending)) (car pending))
        (progn
          (unless pending (user-error "No suggestion to answer"))
          (snakeoil-suggest--go-to-next)
          (user-error "Moved to the next of %d open suggestions: answer it now" (length pending))))))

(defun snakeoil-suggest--go-to-next ()
  "Go to the next pending suggestion after point, or to the first.
Return it, or nil if there is none."
  (let* ((pending (snakeoil-suggest--pending))
         (next (or (seq-find (lambda (s) (> (overlay-start (snakeoil-suggestion-overlay s))
                                            (point)))
                             pending)
                   (car pending))))
    (when next
      (let* ((overlay (snakeoil-suggestion-overlay next))
             (file-p (equal (snakeoil-suggestion-item next) snakeoil-file-item))
             (beg (if file-p (overlay-end overlay) (overlay-start overlay))))
        (snakeoil-item-highlight beg (overlay-end overlay)))
      next)))

(defun snakeoil-suggest--answered (what)
  "Go to the next open suggestion and say WHAT was done and how many are left."
  (let ((next (snakeoil-suggest--go-to-next)))
    (if next
        (message "%s. %d still open, next: %s" what (length (snakeoil-suggest--pending))
                 (snakeoil-suggestion-item next))
      (message "%s. No suggestion is open" what))))

(defun snakeoil-suggest--close (suggestion state comment)
  "Give SUGGESTION its STATE and COMMENT and take it off the screen."
  (when-let* ((view (snakeoil-suggest--view-of suggestion)))
    (dolist (window (get-buffer-window-list view nil t)) (quit-window nil window))
    (kill-buffer view))
  (setf (snakeoil-suggestion-state suggestion) state
        (snakeoil-suggestion-comment suggestion) comment)
  (delete-overlay (snakeoil-suggestion-overlay suggestion)))

(defun snakeoil-suggest-accept (&optional suggestion)
  "Put SUGGESTION, or the one at point, into the buffer; the file is not saved."
  (interactive)
  (let* ((suggestion (or suggestion (snakeoil-suggest--at-point)))
         (overlay (snakeoil-suggestion-overlay suggestion))
         (beg (overlay-start overlay)) (end (overlay-end overlay))
         (text (snakeoil-suggestion-text suggestion))
         (replace (equal (snakeoil-suggestion-how suggestion) "replace")))
    (when (and replace (not (equal (buffer-substring-no-properties beg end)
                                   (snakeoil-suggestion-original suggestion))))
      (snakeoil-suggest--close suggestion "outdated" "the item was changed in the meantime")
      (user-error "The item was changed after the suggestion: ask for a new one"))
    (save-excursion
      (if replace
          (progn (goto-char beg)
                 (delete-region beg end)
                 (insert (string-trim-left text)))
        (goto-char end)
        (skip-chars-backward "\n")
        (insert (if (string-match-p "\\`\\S-" text) "\n\n\n" "\n\n") text)))
    (snakeoil-suggest--close suggestion "accepted" "")
    (snakeoil-suggest--answered "Accepted, not saved yet")))

(defun snakeoil-suggest-reject (comment &optional suggestion)
  "Reject SUGGESTION, or the one at point; COMMENT tells the agent why."
  (interactive (progn (snakeoil-suggest--at-point) (list (read-string "Why (may be empty): "))))
  (snakeoil-suggest--close (or suggestion (snakeoil-suggest--at-point)) "rejected" comment)
  (snakeoil-suggest--answered "Rejected"))

;;;; The whole text in a window of its own (REQ-EMC-030)

(defvar-local snakeoil-suggest--viewed nil
  "In a view: the suggestion and the buffer of its model, as (SUGGESTION . BUFFER).")

(defun snakeoil-suggest--view-of (suggestion)
  "The buffer that shows all of SUGGESTION, or nil."
  (seq-find (lambda (buffer)
              (eq suggestion (car (buffer-local-value 'snakeoil-suggest--viewed buffer))))
            (buffer-list)))

(defvar snakeoil-suggest-view-mode-map (make-sparse-keymap) "Keys of a view.")
(define-key snakeoil-suggest-view-mode-map (kbd "C-c C-a") #'snakeoil-suggest-view-accept)
(define-key snakeoil-suggest-view-mode-map (kbd "C-c C-k") #'snakeoil-suggest-view-reject)
(define-key snakeoil-suggest-view-mode-map (kbd "q") #'quit-window)

(define-minor-mode snakeoil-suggest-view-mode
  "Shows the whole text of a suggestion, to read and to answer."
  :lighter " Suggestion")

(defun snakeoil-suggest-view (&optional suggestion)
  "Show all of SUGGESTION, or of the one at point, in a window that scrolls."
  (interactive)
  (let* ((suggestion (or suggestion (snakeoil-suggest--at-point)))
         (model (current-buffer))
         (view (or (snakeoil-suggest--view-of suggestion)
                   (generate-new-buffer (format "*Suggestion: %s*" (snakeoil-suggestion-item suggestion))))))
    (with-current-buffer view
      (unless snakeoil-suggest--viewed
        (insert (snakeoil-suggestion-text suggestion) "\n")
        ;; The colors of the language, without what hooks add for real files.
        (delay-mode-hooks (python-mode))
        (setq snakeoil-suggest--viewed (cons suggestion model)
              header-line-format (concat " " (string-trim (snakeoil-suggest--head
                                                           (snakeoil-suggestion-how suggestion)
                                                           (snakeoil-suggestion-reason suggestion)))))
        (snakeoil-suggest-view-mode 1)
        (set-buffer-modified-p nil)
        (setq buffer-read-only t)
        (goto-char (point-min))))
    (display-buffer view '((display-buffer-reuse-window display-buffer-pop-up-window
                                                        display-buffer-use-some-window)
                           (inhibit-same-window . t)))))

(defun snakeoil-suggest--in-model (answer)
  "Call ANSWER with the suggestion of this view, in the buffer of its model."
  (let ((suggestion (car snakeoil-suggest--viewed)) (model (cdr snakeoil-suggest--viewed)))
    (unless (buffer-live-p model) (user-error "The model of this suggestion is closed"))
    (with-current-buffer model (funcall answer suggestion))))

(defun snakeoil-suggest-view-accept ()
  "Accept the suggestion of this view; the file is not saved."
  (interactive)
  (snakeoil-suggest--in-model #'snakeoil-suggest-accept))

(defun snakeoil-suggest-view-reject (comment)
  "Reject the suggestion of this view; COMMENT tells the agent why."
  (interactive "sWhy (may be empty): ")
  (snakeoil-suggest--in-model (lambda (suggestion) (snakeoil-suggest-reject comment suggestion))))

;;;; Tools for the agent

(defun snakeoil-suggest--buffer (path)
  "Buffer of the model file PATH."
  (let ((file (expand-file-name path)))
    (unless (and (string-suffix-p ".pyoil" file) (file-regular-p file))
      (user-error "No .pyoil file: %s" path))
    (find-file-noselect file)))

(defmacro snakeoil-suggest--tool (path &rest body)
  "Run BODY in the buffer of PATH; an error becomes a text for the agent."
  (declare (indent 1))
  `(condition-case problem
       (with-current-buffer (snakeoil-suggest--buffer ,path)
         (snakeoil-suggest-mode 1)
         ,@body)
     (error (format "ERROR: %s" (error-message-string problem)))))

(defun snakeoil-suggest-tool-items (path)
  "Items of the model at PATH, one per line, with their first line of prose."
  (snakeoil-suggest--tool path
    (mapconcat (lambda (i)
                 (concat (snakeoil-item-line i)
                         (when (snakeoil-item-doc i)
                           (concat " " (car (split-string (snakeoil-item-doc i) "\n"))))))
               (snakeoil-items) "\n")))

(defun snakeoil-suggest-tool-show (path name)
  "Show the item NAME of PATH to the person and return its text."
  (snakeoil-suggest--tool path
    (let ((item (snakeoil-item-find name)))
      (display-buffer (current-buffer))
      (snakeoil-item-show item)
      (buffer-substring-no-properties (snakeoil-item-beg item) (snakeoil-item-end item)))))

(defun snakeoil-suggest-tool-suggest (path name how text reason)
  "Show the person TEXT as a suggestion for the item NAME of PATH (HOW, REASON)."
  (snakeoil-suggest--tool path
    (display-buffer (current-buffer))
    (snakeoil-suggest name how text reason)
    "Shown. The person accepts or rejects it in Emacs; ask snakeoil_answers afterwards."))

(defun snakeoil-suggest-tool-answers (path)
  "Answers of the person to the suggestions for PATH; each is told once."
  (snakeoil-suggest--tool path
    (let ((all (reverse snakeoil-suggest--all)))
      (setq snakeoil-suggest--all (snakeoil-suggest--pending))
      (if all
          (mapconcat (lambda (s)
                       (concat (snakeoil-suggestion-item s) ": "
                               (snakeoil-suggestion-state s)
                               (unless (string-empty-p (snakeoil-suggestion-comment s))
                                 (concat " - " (snakeoil-suggestion-comment s)))))
                     all "\n")
        "No suggestions."))))

(declare-function claude-code-ide-make-tool "claude-code-ide-mcp-server")
(defvar claude-code-ide-mcp-server-tools)
(defvar claude-code-ide-enable-mcp-server)

;;;###autoload
(defun snakeoil-enable-claude-tools ()
  "Offer four tools for .pyoil files to Claude; later sessions see them.
This needs the optional package claude-code-ide."
  (interactive)
  (unless (fboundp 'claude-code-ide-make-tool) (require 'claude-code-ide nil t))
  (unless (fboundp 'claude-code-ide-make-tool) (user-error "This needs claude-code-ide"))
  ;; Enabling again replaces the tools instead of adding them a second time.
  (setq claude-code-ide-enable-mcp-server t
        claude-code-ide-mcp-server-tools
        (seq-remove (lambda (spec)
                      (string-prefix-p "snakeoil_" (or (plist-get spec :name) "")))
                    (bound-and-true-p claude-code-ide-mcp-server-tools)))
  (let ((path '(:name "path" :type string :description "Absolute path of the .pyoil file"))
        (name '(:name "name" :type string
                      :description "Name of the item as listed, for example Usage.Idle, or its ID; (file) for the end of the file")))
    (claude-code-ide-make-tool
     :function #'snakeoil-suggest-tool-items :name "snakeoil_items"
     :description "List requirements, parts, state machines, transitions and connections of a .pyoil file, with line, ID and maturity. Reads the Emacs buffer, unsaved changes included."
     :args (list path))
    (claude-code-ide-make-tool
     :function #'snakeoil-suggest-tool-show :name "snakeoil_show"
     :description "Highlight one item in the person's Emacs and return its text. Use it before talking about an item."
     :args (list path name))
    (claude-code-ide-make-tool
     :function #'snakeoil-suggest-tool-suggest :name "snakeoil_suggest"
     :description "Show a suggested text below an item. Changes nothing: only the person can accept it."
     :args (list path name
                 '(:name "how" :type string :enum ["replace" "after"]
                         :description "replace the item, or add the text after it")
                 '(:name "text" :type string :description "Complete SnakeOIL text of the item")
                 '(:name "reason" :type string :description "Why, one short line")))
    (claude-code-ide-make-tool
     :function #'snakeoil-suggest-tool-answers :name "snakeoil_answers"
     :description "What the person accepted or rejected, with their reasons."
     :args (list path))))

(defun snakeoil-suggest--lighter ()
  "Text for the mode line, with the number of open suggestions."
  (let ((open (length (snakeoil-suggest--pending))))
    (if (zerop open) " Suggest" (format " Suggest[%d open]" open))))

(defvar snakeoil-suggest-mode-map (make-sparse-keymap) "Keys of `snakeoil-suggest-mode'.")

;; Outside the defvar, so that loading the file again also updates the keys.
;; C-c C-a accepts only while a suggestion is pending; otherwise the key falls through to the major
;; mode, which may use it for something else (the workflow modes sign a gate with it).
(define-key snakeoil-suggest-mode-map (kbd "C-c C-a")
            '(menu-item "" snakeoil-suggest-accept
                        :filter (lambda (command) (and (snakeoil-suggest--pending) command))))
(define-key snakeoil-suggest-mode-map (kbd "C-c C-k") #'snakeoil-suggest-reject)
(define-key snakeoil-suggest-mode-map (kbd "C-c C-l")
            '(menu-item "" snakeoil-suggest-view
                        :filter (lambda (command) (and (snakeoil-suggest--pending) command))))

(easy-menu-define snakeoil-suggest-menu snakeoil-suggest-mode-map
  "Menu of `snakeoil-suggest-mode'."
  '("Suggestions"
    ["Show all of the suggestion" snakeoil-suggest-view :active (snakeoil-suggest--pending)]
    ["Accept suggestion" snakeoil-suggest-accept :active (snakeoil-suggest--pending)]
    ["Reject suggestion..." snakeoil-suggest-reject :active (snakeoil-suggest--pending)]))

;;;###autoload
(define-minor-mode snakeoil-suggest-mode
  "Answer the suggestions of an agent in this model file."
  :lighter (:eval (snakeoil-suggest--lighter))
  (unless snakeoil-suggest-mode
    (mapc (lambda (s) (snakeoil-suggest--close s "withdrawn" "the mode was switched off"))
          (snakeoil-suggest--pending))
    (when (overlayp snakeoil-item--current) (delete-overlay snakeoil-item--current))
    (setq snakeoil-item--current nil)))

(put 'snakeoil-suggest-mode 'permanent-local t)

(provide 'snakeoil-suggest)
;;; snakeoil-suggest.el ends here
