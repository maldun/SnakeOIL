;;; snakeoil-mode.el --- Python mode for SnakeOIL model files -*- lexical-binding: t; -*-

;; SPDX-License-Identifier: LGPL-3.0-or-later

;;; Commentary:

;; Opens `.pyio' files in a mode derived from `python-mode' and checks them
;; with ruff and mypy (manual test M-B, outcome OC-2).  Highlighting,
;; indentation and editing are those of `python-mode'; nothing is added.
;;
;;   (load "/path/to/SnakeOIL/tools/emacs/snakeoil-mode.el")
;;
;; C-c C-v  check the file; M-g n and M-g p walk through the findings.

;;; Code:

(require 'python)
(require 'compile)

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
    (format (concat "%s check --output-format concise --extension pyio:python %s; "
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

;;;###autoload
(define-derived-mode snakeoil-mode python-mode "SnakeOIL"
  "Major mode for SnakeOIL model files, which are Python.")

(define-key snakeoil-mode-map (kbd "C-c C-v") #'snakeoil-check)

;;;###autoload
(add-to-list 'auto-mode-alist '("\\.pyio\\'" . snakeoil-mode))

;; Model files that were open before this file was loaded change mode too.
(dolist (buffer (buffer-list))
  (with-current-buffer buffer
    (when (and buffer-file-name (string-suffix-p ".pyio" buffer-file-name))
      (snakeoil-mode))))

(provide 'snakeoil-mode)
;;; snakeoil-mode.el ends here
