;;; snakeoil-draw.el --- Draw a part and connect its ports by clicking -*- lexical-binding: t; -*-

;; SPDX-License-Identifier: MPL-2.0

;;; Commentary:

;; `snakeoil-draw' (C-c C-d in a model) shows the part at point as a picture: each inner part a
;; box, its ports on the edges (what goes out on the right, what comes in on the left), each
;; connection a line.  The picture is made from the text of the buffer each time, by
;; tools/snakeoil_diagram.py, and laid out by ELK in Node (REQ-EMC-017 to 024).
;;
;; Click a port and then another: the mode checks that they fit, proposes
;; `NAME = connect(A.p, B.q)' and adds it to the class of the part after a yes.  Nothing is
;; saved.  Click a connection to see its line in the model.  Keys: g draws again, c connects by
;; name, q closes.  A derived mode may refuse a connection (`snakeoil-draw-connect-functions') and
;; color the boxes (`snakeoil-draw-part-color-function').

;;; Code:

(require 'seq)
(require 'subr-x)
(require 'svg)

(declare-function snakeoil-mode--program "snakeoil-mode")
(defvar snakeoil-mode-root)

(defvar snakeoil-draw-connect-functions nil
  "Functions that may refuse a new connection.
Each is called with the two ports, such as \"Window.books\", and returns
nil, or the reason why they must not be connected.")

(defvar snakeoil-draw-part-color-function nil
  "A function that gives the box of an inner part a color, or nil.
Called with the name of the inner part; returns a color such as
\"#ffa500\", or nil for the usual one.")

(defconst snakeoil-draw--program
  (expand-file-name "../snakeoil_diagram.py"
                    (file-name-directory (or load-file-name buffer-file-name)))
  "The program that reads the model and lays it out.")

(defvar snakeoil-draw-mode-map)  ; defined with the mode, below

(defvar-local snakeoil-draw--model nil "The buffer of the model that is drawn.")
(defvar-local snakeoil-draw--line nil "The line of the model where the drawn part is.")
(defvar-local snakeoil-draw--data nil "What the program said about the part, as a plist.")
(defvar-local snakeoil-draw--selected nil "The port clicked first, such as \"Window.books\".")

;;;; Asking the program

(defun snakeoil-draw--run (model &rest arguments)
  "Run the program with ARGUMENTS on the text of MODEL.
Return its answer as a plist."
  (let ((process-environment
         (append (list (concat "PYTHONPATH=" (expand-file-name "src" snakeoil-mode-root))
                       "PYTHONDONTWRITEBYTECODE=1")
                 process-environment))
        (errors (make-temp-file "snakeoil-draw"))
        (out (generate-new-buffer " *snakeoil-draw-out*")))
    (unwind-protect
        (let ((code (with-current-buffer model
                      (save-restriction
                        (widen)
                        (apply #'call-process-region (point-min) (point-max)
                               (snakeoil-mode--program "python3") nil (list out errors) nil
                               snakeoil-draw--program arguments)))))
          (unless (eql code 0)
            (user-error "Cannot draw: %s"
                        (string-trim (with-temp-buffer (insert-file-contents errors)
                                                       (buffer-string)))))
          (with-current-buffer out
            (goto-char (point-min))
            (json-parse-buffer :object-type 'plist :array-type 'list :false-object nil)))
      (kill-buffer out)
      (delete-file errors))))

(defun snakeoil-draw--file (model)
  "The name of MODEL for messages."
  (or (buffer-file-name model) (buffer-name model)))

;;;; The picture

(defun snakeoil-draw--color (name)
  "The fill of the box of the inner part NAME."
  (or (and snakeoil-draw-part-color-function
           (funcall snakeoil-draw-part-color-function name))
      "#f4f4f4"))

(defun snakeoil-draw--boxes (svg data)
  "Draw the boxes of DATA into SVG."
  (dolist (box (plist-get data :boxes))
    (let ((x (plist-get box :x)) (y (plist-get box :y)) (width (plist-get box :width)))
      (svg-rectangle svg x y width (plist-get box :height) :rx 4
                     :fill (snakeoil-draw--color (plist-get box :name))
                     :stroke "#444444" :stroke-width 1)
      (svg-text svg (plist-get box :label) :x (+ x (/ width 2)) :y (+ y 16)
                :text-anchor "middle" :font-size 12 :font-weight "bold"
                :font-family "sans-serif" :fill "#222222"))))

(defun snakeoil-draw--ports (svg data)
  "Draw the ports of DATA, with their names inside the boxes, into SVG."
  (dolist (port (plist-get data :ports))
    (let* ((x (plist-get port :x)) (y (plist-get port :y))
           (east (equal (plist-get port :side) "EAST"))
           (chosen (equal (plist-get port :id) snakeoil-draw--selected)))
      (svg-rectangle svg x y (plist-get port :width) (plist-get port :height)
                     :fill (cond (chosen "#ff8c00") (east "#2e6fbf") (t "#ffffff"))
                     :stroke "#2e6fbf" :stroke-width (if chosen 2 1))
      (svg-text svg (plist-get port :name)
                :x (if east (- x 4) (+ x (plist-get port :width) 4)) :y (+ y 7)
                :text-anchor (if east "end" "start") :font-size 11
                :font-family "sans-serif" :fill "#333333"))))

(defun snakeoil-draw--lines (svg data)
  "Draw the connections of DATA into SVG."
  (dolist (line (plist-get data :lines))
    (let ((points (mapcar (lambda (p) (cons (car p) (cadr p))) (plist-get line :points))))
      (svg-polyline svg points :fill "none" :stroke "#555555" :stroke-width 1.5))))

(defun snakeoil-draw--names (svg data)
  "Write the names of the connections of DATA into SVG, in the middle of each line."
  (dolist (line (plist-get data :lines))
    (let* ((points (plist-get line :points))
           (piece (/ (1- (length points)) 2))
           (a (nth piece points)) (b (nth (1+ piece) points)))
      (svg-text svg (plist-get line :name)
                :x (/ (+ (car a) (car b)) 2) :y (- (/ (+ (cadr a) (cadr b)) 2) 4)
                :text-anchor "middle" :font-size 10 :font-family "sans-serif"
                :fill "#666666"))))

(defun snakeoil-draw--area (x0 y0 x1 y1 id help)
  "A clickable area from X0, Y0 to X1, Y1 named ID, with the tooltip HELP."
  (list (cons 'rect (cons (cons (round x0) (round y0)) (cons (round x1) (round y1))))
        id (list 'help-echo help 'pointer 'hand)))

(defun snakeoil-draw--port-areas (data)
  "The clickable areas of the ports of DATA."
  (mapcar (lambda (port)
            (let ((x (plist-get port :x)) (y (plist-get port :y)))
              (snakeoil-draw--area (- x 3) (- y 3) (+ x (plist-get port :width) 3)
                                   (+ y (plist-get port :height) 3)
                                   (intern (concat "port:" (plist-get port :id)))
                                   (format "%s: %s" (plist-get port :id)
                                           (plist-get port :type)))))
          (plist-get data :ports)))

(defun snakeoil-draw--line-areas (line)
  "The clickable areas along the connection LINE, one for each straight piece."
  (let ((points (plist-get line :points))
        (id (intern (concat "line:" (plist-get line :name))))
        (help (format "%s: line %d" (plist-get line :name) (plist-get line :line)))
        areas)
    (while (cdr points)
      (let ((a (car points)) (b (cadr points)))
        (push (snakeoil-draw--area (- (min (car a) (car b)) 4) (- (min (cadr a) (cadr b)) 4)
                                   (+ (max (car a) (car b)) 4) (+ (max (cadr a) (cadr b)) 4)
                                   id help)
              areas))
      (setq points (cdr points)))
    areas))

(defun snakeoil-draw--map (data)
  "The clickable areas of the ports and connections of DATA; ports come first."
  (append (snakeoil-draw--port-areas data)
          (seq-mapcat #'snakeoil-draw--line-areas (plist-get data :lines))))

(defun snakeoil-draw--image (data)
  "The picture of DATA."
  (let* ((width (ceiling (plist-get data :width)))
         (height (ceiling (plist-get data :height)))
         (svg (svg-create width height)))
    (svg-rectangle svg 0 0 width height :fill "#ffffff")
    (snakeoil-draw--lines svg data)
    (snakeoil-draw--boxes svg data)
    (snakeoil-draw--ports svg data)
    (snakeoil-draw--names svg data)
    ;; The map is set afterwards: given to `svg-image', Emacs measures the image for it, which
    ;; needs a frame of a window system, and at the scale 1 nothing has to be measured.
    (let ((image (svg-image svg :scale 1)))
      (setf (image-property image :map) (snakeoil-draw--map data))
      image)))

(defun snakeoil-draw--keys (data)
  "A keymap with a command for each clickable area of DATA."
  (let ((map (make-sparse-keymap)))
    (set-keymap-parent map snakeoil-draw-mode-map)
    (dolist (area (snakeoil-draw--map data))
      (let ((id (cadr area)))
        (define-key map (vector id 'mouse-1)
                    (lambda () (interactive) (snakeoil-draw-click id)))))
    map))

(defun snakeoil-draw--show ()
  "Draw the part again from the text of its model."
  (let* ((model snakeoil-draw--model)
         (data (snakeoil-draw--run model "draw" (snakeoil-draw--file model)
                                   "--line" (number-to-string snakeoil-draw--line)))
         (inhibit-read-only t))
    (setq snakeoil-draw--data data)
    (erase-buffer)
    (insert-image (snakeoil-draw--image data) "[picture]")
    (insert (format "\n\n%s in %s: click two ports to connect them, a line to see it.\n"
                    (plist-get data :part)
                    (file-name-nondirectory (snakeoil-draw--file model))))
    (dolist (problem (plist-get data :problems))
      (insert "\n" problem))
    (use-local-map (snakeoil-draw--keys data))
    (goto-char (point-min))))

;;;; Clicking

(defun snakeoil-draw--add (model found)
  "Add the line of FOUND, a proposal of the program, to MODEL."
  (with-current-buffer model
    (save-excursion
      (save-restriction
        (widen)
        (goto-char (point-min))
        (forward-line (plist-get found :after))
        (insert (plist-get found :text) "\n")))))

(defun snakeoil-draw--connect (first second)
  "Connect the ports FIRST and SECOND after a yes; return the reason if not."
  (let* ((found (snakeoil-draw--run snakeoil-draw--model "check"
                                    (snakeoil-draw--file snakeoil-draw--model) first second
                                    "--line" (number-to-string snakeoil-draw--line)))
         (text (string-trim (plist-get found :text)))
         (reason (if (plist-get found :ok)
                     (run-hook-with-args-until-success 'snakeoil-draw-connect-functions
                                                       first second)
                   (plist-get found :reason))))
    (cond (reason (message "Not connected: %s" reason) reason)
          ((not (y-or-n-p (format "Add `%s'? " text))) "not wanted")
          (t (snakeoil-draw--add snakeoil-draw--model found)
             (message "Added to the model, not saved: %s" text)
             nil))))

(defun snakeoil-draw--jump (name)
  "Show the line of the connection NAME in the model."
  (let ((line (seq-find (lambda (l) (equal (plist-get l :name) name))
                        (plist-get snakeoil-draw--data :lines))))
    (pop-to-buffer snakeoil-draw--model)
    (goto-char (point-min))
    (forward-line (1- (plist-get line :line)))
    (back-to-indentation)))

(defun snakeoil-draw-click (id)
  "Act on a click on the area ID: a port, such as `port:Window.books', or a line.
The second port clicked is connected with the first; returns the reason
if they are not connected."
  (let* ((name (symbol-name id))
         (port (substring name (1+ (string-search ":" name)))))
    (cond
     ((string-prefix-p "line:" name)
      (snakeoil-draw--jump port)
      nil)
     ((not snakeoil-draw--selected)
      (setq snakeoil-draw--selected port)
      (snakeoil-draw--show)
      (message "%s chosen; now click the port to connect it with" port)
      nil)
     (t
      (let ((first snakeoil-draw--selected))
        (setq snakeoil-draw--selected nil)
        (prog1 (unless (equal first port) (snakeoil-draw--connect first port))
          (snakeoil-draw--show)))))))

(defun snakeoil-draw-connect (first second)
  "Connect the ports FIRST and SECOND, chosen by name."
  (interactive
   (let ((ports (mapcar (lambda (p) (plist-get p :id)) (plist-get snakeoil-draw--data :ports))))
     (list (completing-read "Connect: " ports nil t)
           (completing-read "With: " ports nil t))))
  (prog1 (snakeoil-draw--connect first second)
    (snakeoil-draw--show)))

(defun snakeoil-draw-again ()
  "Draw the part again, from the text of its model as it is now."
  (interactive)
  (snakeoil-draw--show))

(defvar snakeoil-draw-mode-map
  (let ((map (make-sparse-keymap)))
    (define-key map (kbd "g") #'snakeoil-draw-again)
    (define-key map (kbd "c") #'snakeoil-draw-connect)
    map)
  "Keys of the picture.")

(define-derived-mode snakeoil-draw-mode special-mode "SnakeOIL draw"
  "A part of a model as a picture; click two ports to connect them."
  (setq truncate-lines t))

;;;###autoload
(defun snakeoil-draw ()
  "Draw the part at point with its inner parts, ports and connections.
Returns the buffer of the picture."
  (interactive)
  (let ((model (current-buffer))
        (line (line-number-at-pos)))
    (with-current-buffer (get-buffer-create (format "*draw: %s*" (buffer-name model)))
      (snakeoil-draw-mode)
      (setq snakeoil-draw--model model
            snakeoil-draw--line line
            snakeoil-draw--selected nil)
      (snakeoil-draw--show)
      (display-buffer (current-buffer))
      (current-buffer))))

(provide 'snakeoil-draw)
;;; snakeoil-draw.el ends here
