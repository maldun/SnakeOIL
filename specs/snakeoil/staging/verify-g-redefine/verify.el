;;; verify.el --- Set Verified on the items of G-REDEFINE  -*- lexical-binding: t; -*-

;; SPDX-License-Identifier: MPL-2.0
;;
;; Run by maldun in the running Emacs (requirement-mode loaded), from the main checkout:
;;   emacsclient --eval '(load-file "specs/snakeoil/staging/verify-g-redefine/verify.el")'
;;
;; It asks once, with the list of IDs; the yes is maldun's confirmation of the gate.  Each item
;; is set with `requirement-set-status-by-id', so the Status line and the History record
;; ("Verified confirmed in Emacs on <date>", REQ-STA-007) are written as `C-c C-t' writes them.
;; A visited, unmodified buffer is saved; a modified one is left for maldun to save.
;; Only items that are Implemented are set; any other status is reported and left alone.

(require 'requirement-mode)

(let* ((default-directory
        (file-name-as-directory
         (expand-file-name "../.." (file-name-directory (or load-file-name buffer-file-name)))))
       (ids '("REQ-STR-048" "REQ-STR-049" "REQ-STR-050"
              "REQ-DGN-052" "REQ-DGN-053" "REQ-DGN-054" "REQ-DGN-055"
              "REQ-SRD-070" "REQ-SRD-138"
              "REQ-SWR-006" "REQ-SWR-043" "REQ-SWR-072"
              "FB-04"))
       (status-of (lambda (id)
                    (let ((item (requirement--find-item id)))
                      (unless item (user-error "No definition of %s below %s" id default-directory))
                      (with-temp-buffer
                        (insert-file-contents (plist-get item :file))
                        (goto-char (point-min))
                        (re-search-forward (format "^#+ +%s\\b" (regexp-quote id)))
                        (let ((end (save-excursion
                                     (if (re-search-forward "^#+ " nil t) (point) (point-max)))))
                          (if (re-search-forward "^- Status: *\\(.*\\)$" end t)
                              (string-trim (match-string 1))
                            "none"))))))
       (ready (seq-filter (lambda (id) (equal (funcall status-of id) "Implemented")) ids))
       (other (seq-remove (lambda (id) (member id ready)) ids)))
  (when other
    (message "Not Implemented, left alone: %s"
             (mapconcat (lambda (id) (format "%s (%s)" id (funcall status-of id))) other ", ")))
  (if (not ready)
      (message "verify.el: nothing to set")
    (if (not (yes-or-no-p (format "G-REDEFINE: set Verified on %s? "
                                  (mapconcat #'identity ready ", "))))
        (message "verify.el: nothing changed")
      (dolist (id ready)
        (requirement-set-status-by-id id "Verified" t))
      (message "verify.el: Verified set on %d items: %s"
               (length ready) (mapconcat #'identity ready ", ")))))

;;; verify.el ends here
