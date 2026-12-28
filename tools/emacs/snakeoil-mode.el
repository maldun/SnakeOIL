;;; snakeoil-mode.el --- Python mode for SnakeOIL model files -*- lexical-binding: t; -*-

;; SPDX-License-Identifier: MPL-2.0

;;; Commentary:

;; Opens `.pyoil' files in a mode derived from `python-mode' and checks them
;; with ruff and mypy (manual test M-B, outcome OC-2).  Highlighting,
;; indentation and editing are those of `python-mode'.
;;
;;   (load "/path/to/SnakeOIL/tools/emacs/snakeoil-mode.el")
;;
;; C-c C-v    check the file; M-g n and M-g p walk through the findings.
;; M-n, M-p   next, previous item of the model; M-l lists them all.
;;
;; Snippets come with the mode and are used if YASnippet is installed.  Suggestions of
;; Claude need claude-code-ide (M-x snakeoil-enable-claude-tools).  Both are optional.

;;; Code:

(require 'python)
(require 'compile)
(require 'easymenu)

(defconst snakeoil-mode-directory
  (file-name-directory (or load-file-name buffer-file-name))
  "Folder of this file.")

(add-to-list 'load-path snakeoil-mode-directory)
(require 'snakeoil-items)
(require 'snakeoil-suggest)
(require 'snakeoil-draw)

(defconst snakeoil-mode-root
  (expand-file-name "../../" (file-name-directory
                              (or load-file-name buffer-file-name)))
  "Root of the SnakeOIL repository this file belongs to.")

(defun snakeoil-mode--program (name)
  "Return NAME from the repository's virtual environment, else from the path."
  (let ((local (expand-file-name (concat ".venv/bin/" name) snakeoil-mode-root)))
    (if (file-executable-p local) local name)))

(defun snakeoil-mode-check-command (file)
  "Return the shell command that checks FILE.
Both checkers always run; the command fails if either of them does."
  (let ((file (shell-quote-argument (expand-file-name file))))
    (format (concat "%s check --output-format concise --extension pyoil:python %s; "
                    "r=$?; MYPYPATH=%s %s --strict %s && exit $r")
            (shell-quote-argument (snakeoil-mode--program "ruff"))
            file
            (shell-quote-argument (expand-file-name "src" snakeoil-mode-root))
            (shell-quote-argument (snakeoil-mode--program "mypy"))
            file)))

(defun snakeoil-check ()
  "Run the style check and the type check on the current model file."
  (interactive)
  (unless buffer-file-name
    (user-error "This buffer has no file"))
  (save-some-buffers nil (lambda () (derived-mode-p 'snakeoil-mode)))
  (compilation-start (snakeoil-mode-check-command buffer-file-name)
                     nil (lambda (_) "*snakeoil-check*")))

;;;; Snippets

(defun snakeoil-next-id ()
  "The requirement ID after the highest one of this file, else of its folder.
The prefix is that of the last ID found, \"REQ-001\" if there is none."
  (let ((pattern "\\_<id=\"\\([^\"\n]*-\\)\\([0-9]+\\)\"")
        (buffer (current-buffer))
        own all)
    (cl-flet ((collect ()
                (let (found)
                  (save-excursion
                    (save-restriction
                      (widen)
                      (goto-char (point-min))
                      (while (re-search-forward pattern nil t)
                        (push (cons (match-string-no-properties 1) (match-string-no-properties 2))
                              found))))
                  found)))
      (setq own (collect))
      (when buffer-file-name
        (dolist (file (directory-files (file-name-directory buffer-file-name) t
                                       "\\`[^.#].*\\.pyoil\\'"))
          (unless (equal file (buffer-file-name buffer))
            (with-temp-buffer
              (insert-file-contents file)
              (setq all (append (collect) all)))))))
    (let* ((prefix (or (car (car own)) (car (car all)) "REQ-"))
           (numbers (seq-keep (lambda (id) (and (equal (car id) prefix) (cdr id)))
                              (append own all))))
      (format (format "%%s%%0%dd" (if numbers (length (car numbers)) 3))
              prefix (1+ (apply #'max 0 (mapcar #'string-to-number numbers)))))))

(defvar yas-snippet-dirs)
(declare-function yas-load-directory "yasnippet")
(declare-function yas-minor-mode "yasnippet")

(with-eval-after-load 'yasnippet
  (let ((snippets (expand-file-name "snippets" snakeoil-mode-directory)))
    (add-to-list 'yas-snippet-dirs snippets t)
    (yas-load-directory snippets)))

(defun snakeoil-mode--snippets ()
  "Switch on the snippets, if YASnippet is installed."
  (when (require 'yasnippet nil t)
    (yas-minor-mode 1)))

;;;###autoload
(define-derived-mode snakeoil-mode python-mode "SnakeOIL"
  "Major mode for SnakeOIL model files, which are Python.")

(add-hook 'snakeoil-mode-hook #'snakeoil-mode--snippets)

(define-key snakeoil-mode-map (kbd "C-c C-v") #'snakeoil-check)
(define-key snakeoil-mode-map (kbd "C-c C-d") #'snakeoil-draw)
(define-key snakeoil-mode-map (kbd "M-n") #'snakeoil-next-item)
(define-key snakeoil-mode-map (kbd "M-p") #'snakeoil-previous-item)
(define-key snakeoil-mode-map (kbd "M-l") #'snakeoil-list-items)

(easy-menu-define snakeoil-menu snakeoil-mode-map
  "Menu of `snakeoil-mode'."
  '("SnakeOIL"
    ["Check the file" snakeoil-check]
    ["Next item" snakeoil-next-item]
    ["Previous item" snakeoil-previous-item]
    ["List of all items" snakeoil-list-items]
    "---"
    ["Offer the tools to Claude" snakeoil-enable-claude-tools
     :active (locate-library "claude-code-ide")]))

;;;###autoload
(add-to-list 'auto-mode-alist '("\\.pyoil\\'" . snakeoil-mode))

;; Model files that were open before this file was loaded change mode too.
(dolist (buffer (buffer-list))
  (with-current-buffer buffer
    (when (and buffer-file-name (string-suffix-p ".pyoil" buffer-file-name))
      (snakeoil-mode))))

(provide 'snakeoil-mode)
;;; snakeoil-mode.el ends here
