;;; snakeoil-mode-tests.el --- Tests of the Emacs mode -*- lexical-binding: t; -*-

;; SPDX-License-Identifier: MPL-2.0

;;; Commentary:

;; emacs -Q --batch --eval "(package-initialize)" -L tools/emacs \
;;   -l tools/emacs/snakeoil-mode-tests.el -f ert-run-tests-batch-and-exit
;; The snippet tests are skipped without YASnippet.

;;; Code:

(require 'ert)
(require 'cl-lib)
(require 'snakeoil-mode)

(defconst snakeoil-tests-model "# SPDX-License-Identifier: MPL-2.0
\"\"\"A clock.\"\"\"
import snakeoil as so


class Clock(so.Part):
    \"\"\"Rings.\"\"\"

    class Bell(so.Part):
        volume: so.attribute[int]

    link = so.connect(Bell.a, Bell.b)


class Usage(so.StateMachine):
    subject = Clock

    class Idle(so.State):
        initial = True

    @so.on(\"start\", Idle, Idle)
    def start(c: Clock) -> None: ...


@so.requirement(id=\"REQ-1\")
class Rings:
    \"\"\"It rings on time.\"\"\"


@so.requirement(id=\"REQ-2\")
def quiet(c: Clock) -> bool:
    return True
")

(defmacro snakeoil-tests-with (&rest body)
  "Run BODY with `file' visiting a copy of the model."
  `(let* ((file (make-temp-file "explore" nil ".pyoil" snakeoil-tests-model))
          (buffer (find-file-noselect file)))
     (unwind-protect (with-current-buffer buffer ,@body)
       (with-current-buffer buffer (set-buffer-modified-p nil))
       (kill-buffer buffer)
       (delete-file file))))

(defun snakeoil-tests-line (name)
  (cadr (split-string (snakeoil-item-line (snakeoil-item-find name)) ": ")))

(ert-deftest snakeoil-suggest-lists-items-with-maturity ()
  (snakeoil-tests-with
   (should (equal (mapcar #'snakeoil-item-name (snakeoil-items))
                  '("(file)" "Clock" "Clock.Bell" "Clock.link" "Usage" "Usage.Idle"
                    "Usage.start" "Rings" "quiet")))
   (should (equal (snakeoil-tests-line "(file)") "file (file) [described]"))
   (should (equal (snakeoil-tests-line "Rings") "requirement Rings (REQ-1) [only words]"))
   (should (equal (snakeoil-tests-line "REQ-2") "requirement quiet (REQ-2) [exact]"))
   (should (equal (snakeoil-tests-line "Clock.Bell") "part Clock.Bell [no description]"))
   (should (equal (snakeoil-tests-line "Usage.start") "transition Usage.start [no description]"))))

(ert-deftest snakeoil-suggest-accept-replaces-but-does-not-save ()
  (snakeoil-tests-with
   (let ((text "@so.requirement(id=\"REQ-1\")\nclass Rings:\n    \"\"\"It rings.\"\"\"\n\n    subject = Clock\n    constraint = lambda c: True"))
     (should (string-prefix-p "Shown" (snakeoil-suggest-tool-suggest file "REQ-1" "replace" text "exact")))
     (should-not (buffer-modified-p))
     (snakeoil-suggest-accept)
     (should (equal (snakeoil-tests-line "Rings") "requirement Rings (REQ-1) [exact]"))
     (should (= (length (snakeoil-items)) 9))
     (should (buffer-modified-p))
     (should (equal (snakeoil-suggest-tool-answers file) "Rings: accepted"))
     (should (equal (snakeoil-suggest-tool-answers file) "No suggestions.")))))

(ert-deftest snakeoil-suggest-new-item-gets-the-indentation-of-its-neighbour ()
  (snakeoil-tests-with
   (snakeoil-suggest-tool-suggest file "Clock.Bell" "after" "class Button(so.Part):\n    \"\"\"Stops it.\"\"\"" "missing")
   (snakeoil-suggest-accept)
   (should (equal (snakeoil-tests-line "Clock.Button") "part Clock.Button [described]"))
   (snakeoil-suggest-tool-suggest file "(file)" "after" "class Last(so.Part): ..." "at the end")
   (snakeoil-suggest-accept)
   (should (equal (snakeoil-item-name (car (last (snakeoil-items)))) "Last"))))

(ert-deftest snakeoil-suggest-reject-tells-why ()
  (snakeoil-tests-with
   (snakeoil-suggest-tool-suggest file "Rings" "replace" "class Rings: ..." "short")
   (should (string-match-p "not answered" (snakeoil-suggest-tool-suggest file "Rings" "after" "x = 1" "again")))
   (snakeoil-suggest-reject "keep my words")
   (should (equal (snakeoil-suggest-tool-answers file) "Rings: rejected - keep my words"))
   (should (equal (buffer-string) snakeoil-tests-model))))

(ert-deftest snakeoil-suggest-never-overwrites-a-change-of-the-person ()
  (snakeoil-tests-with
   (snakeoil-suggest-tool-suggest file "Rings" "replace" "class Rings: ..." "short")
   (goto-char (point-min))
   (search-forward "on time")
   (insert " and loudly")
   (goto-char (snakeoil-item-beg (snakeoil-item-find "Rings")))
   (should-error (snakeoil-suggest-accept) :type 'user-error)
   (should (string-match-p "and loudly" (buffer-string)))
   (should (string-prefix-p "Rings: outdated" (snakeoil-suggest-tool-answers file)))))

(ert-deftest snakeoil-suggest-tools-refuse-other-files ()
  (should (string-prefix-p "ERROR:" (snakeoil-suggest-tool-items "/etc/passwd")))
  (should (string-prefix-p "ERROR:" (snakeoil-suggest-tool-items "/no/such.pyoil"))))

(defvar claude-code-ide-mcp-server-tools)
(defvar claude-code-ide-enable-mcp-server)

(ert-deftest snakeoil-suggest-enabling-adds-each-tool-once ()
  (let ((claude-code-ide-mcp-server-tools '((:name "other")))
        (claude-code-ide-enable-mcp-server nil))
    (cl-letf (((symbol-function 'claude-code-ide-make-tool)
               (lambda (&rest spec) (push spec claude-code-ide-mcp-server-tools))))
      (snakeoil-enable-claude-tools)
      (snakeoil-enable-claude-tools)
      (should claude-code-ide-enable-mcp-server)
      (should (equal (sort (mapcar (lambda (s) (plist-get s :name))
                                   claude-code-ide-mcp-server-tools)
                           #'string<)
                     '("other" "snakeoil_answers" "snakeoil_items"
                       "snakeoil_show" "snakeoil_suggest"))))))

(ert-deftest snakeoil-keys-and-menu-reach-the-commands ()
  (snakeoil-tests-with
   (dolist (pair '(("M-n" . snakeoil-next-item) ("M-p" . snakeoil-previous-item)
                   ("M-l" . snakeoil-list-items)))
     (should (eq (key-binding (kbd (car pair))) (cdr pair)))
     (should (where-is-internal (cdr pair) snakeoil-menu)))
   (snakeoil-suggest-mode 1)
   (should (eq (key-binding (kbd "C-c C-k")) 'snakeoil-suggest-reject))
   ;; Without a pending suggestion C-c C-a is left to the major mode, which may use it.
   (should-not (eq (key-binding (kbd "C-c C-a")) 'snakeoil-suggest-accept))
   (snakeoil-suggest-tool-suggest file "Clock.Bell" "after" "class Button(so.Part): ..." "a")
   (should (eq (key-binding (kbd "C-c C-a")) 'snakeoil-suggest-accept))))

(ert-deftest snakeoil-suggest-answers-lead-to-the-next-suggestion ()
  (snakeoil-tests-with
   (snakeoil-suggest-tool-suggest file "Clock.Bell" "after" "class Button(so.Part): ..." "a")
   (snakeoil-suggest-tool-suggest file "Rings" "replace" "class Rings: ..." "b")
   (snakeoil-suggest-tool-suggest file "quiet" "replace" "def quiet(c): ..." "c")
   (should (equal (snakeoil-suggest--lighter) " Suggest[3 open]"))
   ;; Away from every suggestion: go to the next one, answer nothing.
   (goto-char (point-min))
   (should-error (snakeoil-suggest-accept) :type 'user-error)
   (should (= (length (snakeoil-suggest--pending)) 3))
   (should (looking-at-p "class Bell"))
   ;; Then the same key three times answers all three.
   (snakeoil-suggest-accept)
   (should (looking-at-p "@so.requirement(id=\"REQ-1\")"))
   (snakeoil-suggest-reject "no")
   (should (looking-at-p "@so.requirement(id=\"REQ-2\")"))
   (snakeoil-suggest-accept)
   (should (equal (snakeoil-suggest--lighter) " Suggest"))
   (should (equal (snakeoil-suggest-tool-answers file)
                  "Clock.Bell: accepted\nRings: rejected - no\nquiet: accepted"))))

;;;; Long suggestions (REQ-EMC-030)

(defconst snakeoil-tests-long
  (mapconcat (lambda (n) (format "class P%d(so.Part): ..." n)) (number-sequence 1 60) "\n"))

(defun snakeoil-tests-shown ()
  "What is displayed below the item of the only suggestion."
  (overlay-get (snakeoil-suggestion-overlay (car snakeoil-suggest--all)) 'after-string))

(ert-deftest snakeoil-suggest-long-text-has-a-window-that-scrolls ()
  (snakeoil-tests-with
   (snakeoil-suggest-tool-suggest file "(file)" "after" snakeoil-tests-long "long")
   ;; Below the item only the beginning, and how to see the rest.
   (should (string-search "class P1(" (snakeoil-tests-shown)))
   (should-not (string-search "class P60(" (snakeoil-tests-shown)))
   (should (string-search "C-c C-l" (snakeoil-tests-shown)))
   (let ((view (snakeoil-suggest--view-of (car snakeoil-suggest--all))))
     (should (get-buffer-window view t))
     (with-current-buffer view
       ;; Real text, so point reaches the last line.
       (goto-char (point-max))
       (should (search-backward "class P60(" nil t))
       (should buffer-read-only)
       (should (eq (key-binding (kbd "C-c C-a")) 'snakeoil-suggest-view-accept))
       (should (eq (key-binding (kbd "C-c C-k")) 'snakeoil-suggest-view-reject))
       (snakeoil-suggest-view-accept))
     (should-not (buffer-live-p view)))
   (should (string-search "class P60(" (buffer-string)))
   (should (equal (snakeoil-suggest-tool-answers file) "(file): accepted"))))

(ert-deftest snakeoil-suggest-short-text-stays-below-its-item ()
  (snakeoil-tests-with
   (snakeoil-suggest-tool-suggest file "Rings" "replace" "class Rings: ..." "short")
   (should (string-search "class Rings: ..." (snakeoil-tests-shown)))
   (should-not (snakeoil-suggest--view-of (car snakeoil-suggest--all)))
   ;; It can be opened all the same.
   (snakeoil-suggest-view)
   (should (snakeoil-suggest--view-of (car snakeoil-suggest--all)))))

(ert-deftest snakeoil-suggest-the-view-answers-its-own-suggestion ()
  (snakeoil-tests-with
   (snakeoil-suggest-tool-suggest file "Clock.Bell" "after" snakeoil-tests-long "long")
   (let ((view (snakeoil-suggest--view-of (car snakeoil-suggest--all))))
     (snakeoil-suggest-tool-suggest file "Rings" "replace" "class Rings: ..." "short")
     ;; Point is at the other one.
     (snakeoil-item-show (snakeoil-item-find "Rings"))
     (with-current-buffer view (snakeoil-suggest-view-reject "too long"))
     (should-not (buffer-live-p view)))
   (should (equal (snakeoil-suggest-tool-answers file) "Clock.Bell: rejected - too long\nRings: pending"))
   (should (= (length (snakeoil-suggest--pending)) 1))))

;;;; Derived modes

(define-derived-mode snakeoil-tests-derived-mode snakeoil-mode "Derived")

(ert-deftest snakeoil-derived-mode-keeps-keys-and-open-suggestions ()
  (snakeoil-tests-with
   (snakeoil-suggest-tool-suggest file "Rings" "replace" "class Rings: ..." "short")
   (snakeoil-tests-derived-mode)
   (should (eq (key-binding (kbd "M-n")) 'snakeoil-next-item))
   (should snakeoil-suggest-mode)
   (should (= (length (snakeoil-suggest--pending)) 1))
   (snakeoil-suggest-accept)
   (should (equal (snakeoil-suggest-tool-answers file) "Rings: accepted"))))

;;;; Snippets

(defmacro snakeoil-tests-in-empty-model (&rest body)
  "Run BODY in a new, empty model file in its own folder."
  `(let* ((folder (make-temp-file "snippets" t))
          (buffer (find-file-noselect (expand-file-name "model.pyoil" folder))))
     (unwind-protect (with-current-buffer buffer ,@body)
       (with-current-buffer buffer (set-buffer-modified-p nil))
       (kill-buffer buffer)
       (delete-directory folder t))))

(defun snakeoil-tests-expand (key &optional column)
  "Insert what the snippet KEY gives with its defaults, at COLUMN of a new line."
  (goto-char (point-max))
  (insert (make-string (or column 0) ?\s) key)
  (should (yas-expand))
  (yas-exit-all-snippets)
  (goto-char (point-max))
  (unless (bolp) (insert "\n"))
  (insert "\n"))

(ert-deftest snakeoil-snippets-give-a-model-that-translates ()
  (skip-unless (require 'yasnippet nil t))
  (snakeoil-tests-in-empty-model
   (snakeoil-tests-expand "Pre")
   (should (string-prefix-p "\"\"\"" (buffer-string)))
   (snakeoil-tests-expand "attrdef")
   (snakeoil-tests-expand "pdef")
   (snakeoil-tests-expand "apart")
   (snakeoil-tests-expand "Part")
   (snakeoil-tests-expand "attri" 4)
   (insert "\nclass Pair(Part):\n    \"\"\"Two connected parts.\"\"\"\n\n"
           "    class Left(Part):\n        signal: Signal\n\n"
           "    class Right(Part):\n        signal: Conjugate[Signal]\n\n")
   (snakeoil-tests-expand "Con" 4)
   (snakeoil-tests-expand "Port" 4)
   (insert "\n")
   (snakeoil-tests-expand "Act")
   (insert "    class First(Action):\n        result: Param[Out, bool]\n\n"
           "    class Second(Action):\n        received: Param[In, bool]\n\n")
   (snakeoil-tests-expand "Flow" 4)
   (insert "\n")
   (snakeoil-tests-expand "smach")
   (snakeoil-tests-expand "State" 4)
   (snakeoil-tests-expand "Entry" 8)
   (snakeoil-tests-expand "Exit" 8)
   (snakeoil-tests-expand "Trans" 4)
   (snakeoil-tests-expand "Trig" 4)
   (insert "\n")
   (snakeoil-tests-expand "Req")
   (snakeoil-tests-expand "reqdef")
   (save-buffer)
   (let ((process-environment
          (append (list (concat "PYTHONPATH=" (expand-file-name "src" snakeoil-mode-root))
                        "PYTHONDONTWRITEBYTECODE=1")
                  process-environment)))
     (with-temp-buffer
       (let ((status (call-process (snakeoil-mode--program "python3") nil t nil
                                   "-m" "snakeoil" "translate"
                                   (expand-file-name "model.pyoil" folder))))
         (should (equal (list status (and (/= status 0) (buffer-string))) '(0 nil))))))))

(ert-deftest snakeoil-snippets-are-offered-in-the-mode ()
  (skip-unless (require 'yasnippet nil t))
  (snakeoil-tests-in-empty-model
   (should (bound-and-true-p yas-minor-mode))
   (snakeoil-tests-expand "impso")
   (should (string-prefix-p "from snakeoil import Part" (buffer-string)))
   ;; Ordinary words of a model stay as they are, so that TAB after them only indents.
   (dolist (word '("part" "port" "state" "flow" "act" "con" "req" "trans" "pre" "attr"))
     (goto-char (point-max))
     (insert "\n    " word)
     (should-not (yas-expand)))))

(ert-deftest snakeoil-snippets-are-offered-by-completion ()
  (skip-unless (require 'yasnippet nil t))
  (snakeoil-tests-in-empty-model
   ;; First, so that a popup such as Corfu shows the snippet and not a name that only
   ;; contains its letters, such as ChildProcessError for Pre.
   (should (eq (car completion-at-point-functions) #'snakeoil-snippet-completion-at-point))
   (insert "Pre")
   (let ((found (snakeoil-snippet-completion-at-point)))
     (should (equal (all-completions "Pre" (nth 2 found)) '("Pre")))
     (should (string-search "preamble"
                            (funcall (plist-get (nthcdr 3 found) :annotation-function) "Pre"))))
   ;; TAB, or choosing it in the popup, expands it.
   (completion-at-point)
   (yas-exit-all-snippets)
   (should (string-search "from snakeoil import" (buffer-string)))
   (should-not (string-search "Pre\n" (buffer-string)))
   ;; Anything else is left to the other completions.
   (dolist (word '("Pa" "Prefix" "Partial" "re" "part"))
     (goto-char (point-max))
     (insert "\n" word)
     (should-not (snakeoil-snippet-completion-at-point)))))

(ert-deftest snakeoil-next-id-follows-the-ids-of-the-folder ()
  (snakeoil-tests-in-empty-model
   (should (equal (snakeoil-next-id) "REQ-001"))
   (write-region "@requirement(id=\"REQ-AB-007\")\nclass A: ...\n" nil (expand-file-name "other.pyoil" folder))
   (should (equal (snakeoil-next-id) "REQ-AB-008"))
   (insert "@requirement(id=\"REQ-CD-002\")\nclass B: ...\n@requirement(id=\"REQ-CD-003\")\nclass C: ...\n")
   ;; The prefix of this file counts first.
   (should (equal (snakeoil-next-id) "REQ-CD-004"))))

;;;; Drawing

(defconst snakeoil-tests-list "\"\"\"A reading list.\"\"\"

from snakeoil import Conjugate, In, Out, Part, Port, PortDef, connect


class Titles(PortDef):
    \"\"\"Titles go out, the list comes back.\"\"\"

    add: Port[Out, str]
    shown: Port[In, str]


class App(Part):
    \"\"\"The application.\"\"\"

    class ReadingList(Part):
        \"\"\"Keeps the titles.\"\"\"

        window: Conjugate[Titles]
        spare: Conjugate[Titles]

    class Window(Part):
        \"\"\"Shows them.\"\"\"

        books: Titles
        more: Titles

    show = connect(Window.books, ReadingList.window)
"
  "A part with two inner parts, four ports and one connection.")

(defmacro snakeoil-tests-drawn (&rest body)
  "Draw `snakeoil-tests-list' from a model buffer and run BODY in the picture.
`model' is the buffer of the model; nothing is saved."
  `(snakeoil-tests-in-empty-model
    (insert snakeoil-tests-list)
    (let ((model (current-buffer)))
      (goto-char (point-min))
      (search-forward "class Window")
      (let ((picture (snakeoil-draw)))
        (unwind-protect (with-current-buffer picture (ignore model) ,@body)
          (kill-buffer picture))))))

(defun snakeoil-tests-map-ids ()
  "The ids of the clickable areas of the picture."
  (mapcar #'cadr (plist-get (cdr (get-text-property (point-min) 'display)) :map)))

(ert-deftest snakeoil-draw-shows-the-part-with-its-ports-and-connections ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-drawn
   (should (derived-mode-p 'snakeoil-draw-mode))
   (should (equal (plist-get snakeoil-draw--data :part) "App"))
   (let ((ids (snakeoil-tests-map-ids)))
     (dolist (id '(port:Window.books port:Window.more port:ReadingList.window
                   port:ReadingList.spare line:show))
       (should (memq id ids)))
     (should (commandp (lookup-key (current-local-map) (vector 'port:Window.more 'mouse-1)))))
   (let ((svg (plist-get (cdr (get-text-property (point-min) 'display)) :data)))
     (dolist (text '(">Window<" ">ReadingList<" ">books<" ">window<" "<polyline"))
       (should (string-search text svg))))
   ;; The model was read from the buffer, not from a file, and nothing was saved.
   (should (buffer-modified-p model))))

(ert-deftest snakeoil-draw-connects-two-clicked-ports-after-a-yes ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-drawn
   (cl-letf (((symbol-function 'y-or-n-p) (lambda (&rest _) t)))
     (should-not (snakeoil-draw-click 'port:Window.more))
     (should (equal snakeoil-draw--selected "Window.more"))
     (snakeoil-draw-click 'port:ReadingList.spare))
   (with-current-buffer model
     (should (string-search "    show = connect(Window.books, ReadingList.window)
    more_to_spare = connect(Window.more, ReadingList.spare)
" (buffer-string))))
   (should-not snakeoil-draw--selected)
   ;; Drawn again, with the new line.
   (should (memq 'line:more_to_spare (snakeoil-tests-map-ids)))))

(ert-deftest snakeoil-draw-refuses-what-does-not-fit ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-drawn
   (let ((before (with-current-buffer model (buffer-string))))
     (snakeoil-draw-click 'port:Window.books)
     (should (string-search "both ends are on Window" (snakeoil-draw-click 'port:Window.more)))
     (snakeoil-draw-click 'port:Window.books)
     (should (string-search "already connected by show"
                            (snakeoil-draw-click 'port:ReadingList.window)))
     ;; A derived mode may refuse, too.
     (let ((snakeoil-draw-connect-functions (list (lambda (_a _b) "the gate is closed"))))
       (snakeoil-draw-click 'port:Window.more)
       (should (equal (snakeoil-draw-click 'port:ReadingList.spare) "the gate is closed")))
     ;; And the person may say no.
     (cl-letf (((symbol-function 'y-or-n-p) (lambda (&rest _) nil)))
       (snakeoil-draw-click 'port:Window.more)
       (snakeoil-draw-click 'port:ReadingList.spare))
     (should (equal (with-current-buffer model (buffer-string)) before)))))

(ert-deftest snakeoil-draw-marks-a-clicked-connection-in-the-model ()
  "REQ-EMC-023: no question; the statement is marked, and removing it is editing the text."
  (skip-unless (executable-find "node"))
  (snakeoil-tests-drawn
   (let ((before (with-current-buffer model (buffer-string)))
         (transient-mark-mode t))
     (cl-letf (((symbol-function 'read-char-choice) (lambda (&rest _) (error "asked")))
               ((symbol-function 'y-or-n-p) (lambda (&rest _) (error "asked"))))
       (should-not (snakeoil-draw-click 'line:show)))
     (should (eq (current-buffer) model))
     (should (region-active-p))
     (should (equal (buffer-substring (region-beginning) (region-end))
                    "    show = connect(Window.books, ReadingList.window)\n"))
     (should (= (point) (region-beginning)))
     (should (equal (buffer-string) before))
     (should-not (boundp 'snakeoil-draw-remove-functions)))))

(ert-deftest snakeoil-draw-colors-the-parts-a-derived-mode-names ()
  (skip-unless (executable-find "node"))
  (let ((snakeoil-draw-part-color-function
         (lambda (name) (and (equal name "Window") "#ffa500"))))
    (snakeoil-tests-drawn
     (should (string-search "fill=\"#ffa500\""
                            (plist-get (cdr (get-text-property (point-min) 'display)) :data))))))

(ert-deftest snakeoil-draw-names-node-when-it-is-missing ()
  (snakeoil-tests-in-empty-model
   (insert snakeoil-tests-list)
   ;; A path with Python and nothing else.
   (make-symbolic-link (executable-find "python3") (expand-file-name "python3" folder))
   (let ((exec-path (list folder))
         (process-environment (cons (concat "PATH=" folder) process-environment)))
     (should (string-search "Node" (cadr (should-error (snakeoil-draw) :type 'user-error)))))))

;;;; REQ-EMC-017 (nested parts), 025 to 028

(defconst snakeoil-tests-nested "\"\"\"Parts inside parts.\"\"\"

from snakeoil import Conjugate, In, Out, Part, Port, PortDef, connect


class Titles(PortDef):
    \"\"\"Both ways.\"\"\"

    add: Port[Out, str]
    shown: Port[In, str]


class Outer(Part):
    \"\"\"The whole.\"\"\"

    class Hub(Part):
        \"\"\"Has parts of its own.\"\"\"

        feed: Titles

        class Left(Part):
            \"\"\"Sends.\"\"\"

            out: Titles

        class Right(Part):
            \"\"\"Receives.\"\"\"

            back: Conjugate[Titles]

    class Screen(Part):
        \"\"\"Shows.\"\"\"

        view: Conjugate[Titles]

    show = connect(Hub.feed, Screen.view)
"
  "A part with a nested part that has inner parts of its own.")

(defun snakeoil-tests-svg ()
  "The SVG text of the picture."
  (plist-get (cdr (get-text-property (point-min) 'display)) :data))

(ert-deftest snakeoil-draw-puts-arrowheads-where-the-flow-goes ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-drawn
   ;; Titles has an output and an input: one arrowhead at each end of `show'.
   (let ((svg (snakeoil-tests-svg)))
     (should (= (with-temp-buffer (insert svg) (goto-char (point-min)) (how-many "<polygon"))
                2)))))

(ert-deftest snakeoil-draw-opens-a-box-and-goes-up ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-in-empty-model
   (insert snakeoil-tests-nested)
   (let ((model (current-buffer)))
     (goto-char (point-min))
     (search-forward "class Outer")
     (let ((picture (snakeoil-draw)))
       (unwind-protect
           (with-current-buffer picture
             (should (equal (plist-get snakeoil-draw--data :part) "Outer"))
             (should (memq 'box:Hub (snakeoil-tests-map-ids)))
             (should (string-search "no inner parts" (snakeoil-draw-click 'box:Screen)))
             (should-not (snakeoil-draw-click 'box:Hub))
             (should (equal (plist-get snakeoil-draw--data :part) "Hub"))
             ;; A connection inside Hub is added to Hub.
             (cl-letf (((symbol-function 'y-or-n-p) (lambda (&rest _) t)))
               (snakeoil-draw-click 'port:Left.out)
               (should-not (snakeoil-draw-click 'port:Right.back)))
             (with-current-buffer model
               (should (string-search "            back: Conjugate[Titles]
        out_to_back = connect(Left.out, Right.back)
" (buffer-string))))
             (should-not (snakeoil-draw-up))
             (should (equal (plist-get snakeoil-draw--data :part) "Outer"))
             (should (string-search "outermost" (snakeoil-draw-up))))
         (kill-buffer picture))))))

(ert-deftest snakeoil-draw-draws-only-the-marked-parts ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-in-empty-model
   (insert snakeoil-tests-list)
   (goto-char (point-min))
   (search-forward "class Window")
   (let ((transient-mark-mode t))
     (push-mark (line-beginning-position) t t)
     (search-forward "more: Titles")
     (let ((picture (snakeoil-draw)))
       (unwind-protect
           (with-current-buffer picture
             (should (equal (plist-get snakeoil-draw--data :only) '("Window")))
             (should (equal (mapcar (lambda (b) (plist-get b :name))
                                    (plist-get snakeoil-draw--data :boxes))
                            '("Window")))
             (should-not (memq 'line:show (snakeoil-tests-map-ids)))
             (snakeoil-draw-again)
             (should (equal (plist-get snakeoil-draw--data :only) '("Window"))))
         (kill-buffer picture))))))

(ert-deftest snakeoil-draw-zooms-within-limits-and-keeps-the-clicks ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-drawn
   (let ((width (plist-get snakeoil-draw--data :width))
         (area (lambda () (car (seq-find (lambda (a) (eq (cadr a) 'port:Window.books))
                                         (plist-get (cdr (get-text-property (point-min) 'display))
                                                    :map))))))
     (should (= snakeoil-draw--scale 1))
     (let ((before (funcall area)))
       (snakeoil-draw-zoom 2)
       (should (= snakeoil-draw--scale 2))
       ;; The picture and its clickable areas grow together.
       (should (string-search (format "width=\"%d\"" (ceiling (* 2 width))) (snakeoil-tests-svg)))
       (should (equal (funcall area)
                      (cons 'rect (cons (cons (* 2 (car (cadr before))) (* 2 (cdr (cadr before))))
                                        (cons (* 2 (car (cddr before))) (* 2 (cdr (cddr before)))))))))
     ;; Not beyond the limits: the picture never vanishes.
     (dotimes (_ 20) (snakeoil-draw-zoom 0.5))
     (should (>= (* snakeoil-draw--scale (max width (plist-get snakeoil-draw--data :height)))
                 snakeoil-draw-smallest))
     (dotimes (_ 20) (snakeoil-draw-zoom 2))
     (should (= snakeoil-draw--scale snakeoil-draw-largest))
     ;; Drawing again keeps the scale.
     (snakeoil-draw-again)
     (should (= snakeoil-draw--scale snakeoil-draw-largest)))))

(ert-deftest snakeoil-draw-zooms-about-the-point-under-the-mouse ()
  ;; A point 100 pixels into the picture, seen 40 pixels from the window's edge,
  ;; is at 200 after doubling: the window then begins at 160.
  (should (equal (snakeoil-draw--anchored 100 50 40 10 2) '(160 . 90)))
  ;; Never before the beginning of the picture.
  (should (equal (snakeoil-draw--anchored 10 5 40 10 0.5) '(0 . 0))))

(ert-deftest snakeoil-draw-acts-in-the-picture-that-was-clicked ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-drawn
   ;; A click runs its command in the buffer of the selected window, which may be another one.
   (let* ((picture (current-buffer))
          (window (display-buffer picture))
          (event (list 'mouse-1 (list window 1 '(0 . 0) 0)))
          (command (lookup-key (current-local-map) (vector 'port:Window.more 'mouse-1))))
     (with-current-buffer model
       (funcall command event))
     (should (equal (buffer-local-value 'snakeoil-draw--selected picture) "Window.more")))))

(ert-deftest snakeoil-draw-shows-the-piece-of-the-picture-in-view ()
  (skip-unless (executable-find "node"))
  (snakeoil-tests-drawn
   (let ((width (plist-get snakeoil-draw--data :width))
         (height (plist-get snakeoil-draw--data :height)))
     (cl-letf (((symbol-function 'snakeoil-draw--window-size) (lambda () '(100 . 60))))
       (snakeoil-draw-zoom 2)
       ;; Zoomed about the middle of the view of 100 by 60.
       (should (equal snakeoil-draw--view '(50 . 30)))
       (snakeoil-draw-scroll -50 -30)
       (snakeoil-draw-scroll 30 20)
       (should (equal snakeoil-draw--view '(30 . 20)))
       (let ((svg (snakeoil-tests-svg)))
         (should (string-search "width=\"100\"" svg))
         (should (string-search "viewBox=\"15.0 10.0 50.0 30.0\"" svg)))
       ;; The clickable areas move with the view.
       (let ((books (seq-find (lambda (p) (equal (plist-get p :id) "Window.books"))
                              (plist-get snakeoil-draw--data :ports)))
             (area (car (seq-find (lambda (a) (eq (cadr a) 'port:Window.books))
                                  (plist-get (cdr (get-text-property (point-min) 'display)) :map)))))
         (should (= (car (cadr area)) (- (round (* 2 (round (- (plist-get books :x) 3)))) 30))))
       ;; Not beyond the edges of the picture.
       (snakeoil-draw-scroll 10000 10000)
       (should (equal snakeoil-draw--view (cons (- (ceiling (* 2 width)) 100)
                                                 (- (ceiling (* 2 height)) 60))))
       (snakeoil-draw-scroll -10000 -10000)
       (should (equal snakeoil-draw--view '(0 . 0)))))))

(provide 'snakeoil-mode-tests)
;;; snakeoil-mode-tests.el ends here
