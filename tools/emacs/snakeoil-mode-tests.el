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
   (dolist (pair '(("C-c C-a" . snakeoil-suggest-accept) ("C-c C-k" . snakeoil-suggest-reject)))
     (should (eq (key-binding (kbd (car pair))) (cdr pair))))))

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
   (snakeoil-tests-expand "Trans" 4)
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

(ert-deftest snakeoil-next-id-follows-the-ids-of-the-folder ()
  (snakeoil-tests-in-empty-model
   (should (equal (snakeoil-next-id) "REQ-001"))
   (write-region "@requirement(id=\"REQ-AB-007\")\nclass A: ...\n" nil (expand-file-name "other.pyoil" folder))
   (should (equal (snakeoil-next-id) "REQ-AB-008"))
   (insert "@requirement(id=\"REQ-CD-002\")\nclass B: ...\n@requirement(id=\"REQ-CD-003\")\nclass C: ...\n")
   ;; The prefix of this file counts first.
   (should (equal (snakeoil-next-id) "REQ-CD-004"))))

(provide 'snakeoil-mode-tests)
;;; snakeoil-mode-tests.el ends here
