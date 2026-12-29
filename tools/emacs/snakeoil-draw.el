;;; snakeoil-draw.el --- Draw a part and connect its ports by clicking -*- lexical-binding: t; -*-

;; SPDX-License-Identifier: MPL-2.0

;;; Commentary:

;; `snakeoil-draw' (C-c C-d in a model) shows the innermost part at point that has inner parts
;; as a picture: each inner part a box, its ports on the edges (what goes out on the right, what
;; comes in on the left), each connection a line with arrowheads where the flow goes.  With an
;; active region only the inner parts marked by it are drawn.  The picture is made from the text
;; of the buffer each time, by tools/snakeoil_diagram.py, and laid out by ELK in Node
;; (REQ-EMC-017 to 028).
;;
;; Click a port and then another: the mode checks that they fit, proposes
;; `NAME = connect(A.p, B.q)' and adds it to the class of the part after a yes.  Click a
;; connection to see its line in the model or to remove it after a yes.  Nothing is saved.  Click
;; the name of a box to draw its inside.  C- with the wheel, + and - zoom about the mouse or the
;; middle, 0 goes back to the first size; the wheel, S- with the wheel and the arrows scroll.
;; Keys: u goes up, g draws again, c connects by name, q closes.  A derived mode may refuse a connection (`snakeoil-draw-connect-functions') or its
;; removal (`snakeoil-draw-remove-functions') and color the boxes
;; (`snakeoil-draw-part-color-function').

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

(defvar snakeoil-draw-remove-functions nil
  "Functions that may refuse to remove a connection.
Each is called with the name of the connection and returns nil, or the
reason why it must not be removed.")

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
(defvar-local snakeoil-draw--region nil "The first and last line of the marked region, once.")
(defvar-local snakeoil-draw--only nil "The names of the inner parts drawn, or nil for all.")
(defvar-local snakeoil-draw--data nil "What the program said about the part, as a plist.")
(defvar-local snakeoil-draw--selected nil "The port clicked first, such as \"Window.books\".")
(defvar-local snakeoil-draw--scale 1 "The size of the picture, 1 as laid out.")
(defvar-local snakeoil-draw--view '(0 . 0)
  "Where the piece of the picture in view begins.
\(LEFT . TOP) in pixels at the scale of the picture.")

(defcustom snakeoil-draw-smallest 150
  "The fewest pixels the longer side of the picture keeps when zoomed out."
  :type 'integer :group 'snakeoil)

(defcustom snakeoil-draw-largest 4
  "The largest scale of the picture."
  :type 'number :group 'snakeoil)

(defcustom snakeoil-draw-zoom-step 1.25
  "The factor of one step of zooming."
  :type 'number :group 'snakeoil)

(defcustom snakeoil-draw-scroll-step 60
  "The pixels of one step of scrolling."
  :type 'integer :group 'snakeoil)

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
            (json-parse-buffer :object-type 'plist :array-type 'list
                               :false-object nil :null-object nil)))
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

(defun snakeoil-draw--arrowhead (svg tip before)
  "Draw into SVG an arrowhead at TIP that points away from BEFORE; both are (X Y)."
  (let* ((dx (- (car tip) (car before))) (dy (- (cadr tip) (cadr before)))
         (length (max (sqrt (+ (* dx dx) (* dy dy))) 1e-9))
         (ux (/ dx length)) (uy (/ dy length))
         (bx (- (car tip) (* 9 ux))) (by (- (cadr tip) (* 9 uy))))
    (svg-polygon svg (list (cons (car tip) (cadr tip))
                           (cons (- bx (* 4 uy)) (+ by (* 4 ux)))
                           (cons (+ bx (* 4 uy)) (- by (* 4 ux))))
                 :fill "#555555")))

(defun snakeoil-draw--lines (svg data)
  "Draw the connections of DATA, with their arrowheads, into SVG."
  (dolist (line (plist-get data :lines))
    (let ((points (plist-get line :points)))
      (svg-polyline svg (mapcar (lambda (p) (cons (car p) (cadr p))) points)
                    :fill "none" :stroke "#555555" :stroke-width 1.5)
      (when (member "end" (plist-get line :heads))
        (let ((back (reverse points))) (snakeoil-draw--arrowhead svg (car back) (cadr back))))
      (when (member "start" (plist-get line :heads))
        (snakeoil-draw--arrowhead svg (car points) (cadr points))))))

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

(defun snakeoil-draw--box-areas (data)
  "The clickable areas of the names of the boxes of DATA."
  (mapcar (lambda (box)
            (let ((x (plist-get box :x)) (y (plist-get box :y)) (name (plist-get box :name)))
              (snakeoil-draw--area x y (+ x (plist-get box :width)) (+ y 24)
                                   (intern (concat "box:" name))
                                   (if (plist-get box :opens)
                                       (format "%s: click to draw its inside" name)
                                     (format "%s has no inner parts" name)))))
          (plist-get data :boxes)))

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
  "The clickable areas of the ports, boxes and connections of DATA.
Ports come first."
  (append (snakeoil-draw--port-areas data)
          (snakeoil-draw--box-areas data)
          (seq-mapcat #'snakeoil-draw--line-areas (plist-get data :lines))))

(defun snakeoil-draw--scaled (area scale left top)
  "The clickable AREA multiplied by SCALE, seen from LEFT, TOP of the view."
  (pcase-let ((`((rect . ((,x0 . ,y0) . (,x1 . ,y1))) ,id ,properties) area))
    (list (cons 'rect (cons (cons (- (round (* scale x0)) left) (- (round (* scale y0)) top))
                            (cons (- (round (* scale x1)) left) (- (round (* scale y1)) top))))
          id properties)))

(defun snakeoil-draw--image (data)
  "The piece of the picture of DATA in view, at the scale of the buffer.
Only that piece is drawn, so that the window never has to scroll: Emacs
would scroll a wide line back to show the cursor."
  (let* ((width (ceiling (plist-get data :width)))
         (height (ceiling (plist-get data :height)))
         (scale snakeoil-draw--scale)
         (shown (snakeoil-draw--shown))
         (left (car snakeoil-draw--view)) (top (cdr snakeoil-draw--view))
         ;; Drawn at the size it is shown, so that Emacs need not scale it.
         (svg (svg-create (car shown) (cdr shown)
                          :viewBox (format "%s %s %s %s"
                                           (/ left (float scale)) (/ top (float scale))
                                           (/ (car shown) (float scale))
                                           (/ (cdr shown) (float scale))))))
    (svg-rectangle svg 0 0 width height :fill "#ffffff")
    (snakeoil-draw--lines svg data)
    (snakeoil-draw--boxes svg data)
    (snakeoil-draw--ports svg data)
    (snakeoil-draw--names svg data)
    ;; The map is set afterwards: given to `svg-image', Emacs measures the image for it, which
    ;; needs a frame of a window system, and at the scale 1 nothing has to be measured.
    (let ((image (svg-image svg :scale 1)))
      (setf (image-property image :map)
            (mapcar (lambda (area) (snakeoil-draw--scaled area scale left top))
                    (snakeoil-draw--map data)))
      image)))

(defun snakeoil-draw--keys (data)
  "A keymap with a command for each clickable area of DATA."
  (let ((map (make-sparse-keymap)))
    (set-keymap-parent map snakeoil-draw-mode-map)
    (dolist (area (snakeoil-draw--map data))
      (let ((id (cadr area)))
        (define-key map (vector id 'mouse-1)
                    (lambda (event)
                      (interactive "e")
                      ;; Run in the picture that was clicked: a click runs its command in the
                      ;; buffer of the selected window, which may be the model.
                      (with-current-buffer (snakeoil-draw--event-buffer event)
                        (snakeoil-draw-click id))))))
    map))

(defun snakeoil-draw--show ()
  "Draw the part again from the text of its model."
  (let* ((model snakeoil-draw--model)
         (data (apply #'snakeoil-draw--run model "draw" (snakeoil-draw--file model)
                      "--line" (number-to-string snakeoil-draw--line)
                      (append
                       (and snakeoil-draw--region
                            (list "--from" (number-to-string (car snakeoil-draw--region))
                                  "--to" (number-to-string (cdr snakeoil-draw--region))))
                       (and snakeoil-draw--only
                            (list "--only" (string-join snakeoil-draw--only ","))))))
         (inhibit-read-only t))
    ;; From now on the part is named by its own line, and the marked parts by their names.
    (setq snakeoil-draw--data data
          snakeoil-draw--line (plist-get data :line)
          snakeoil-draw--only (plist-get data :only)
          snakeoil-draw--region nil)
    (snakeoil-draw--render)))

(defun snakeoil-draw--render ()
  "Show what the program said last, at the scale of the buffer."
  (let ((data snakeoil-draw--data)
        (model snakeoil-draw--model)
        (inhibit-read-only t))
    (erase-buffer)
    (insert-image (snakeoil-draw--image data) "[picture]")
    (insert (format "\n\n%s%s in %s: click two ports to connect them, a line to see or remove it,
a name to open its box; u goes up.\n"
                    (plist-get data :part)
                    (if snakeoil-draw--only
                        (format " (only %s)" (string-join snakeoil-draw--only ", "))
                      "")
                    (file-name-nondirectory (snakeoil-draw--file model))))
    (dolist (problem (plist-get data :problems))
      (insert "\n" problem))
    (use-local-map (snakeoil-draw--keys data))
    (goto-char (point-min))))

;;;; Zooming and scrolling

(defun snakeoil-draw--event-buffer (event)
  "The buffer of the window that EVENT happened in, else the current one."
  (let ((window (and (consp event) (posn-window (event-start event)))))
    (if (windowp window) (window-buffer window) (current-buffer))))

(defun snakeoil-draw--window-size ()
  "The pixels the picture may take in its window, as (WIDTH . HEIGHT), or nil."
  (let ((window (get-buffer-window (current-buffer))))
    (when (and window (display-graphic-p (window-frame window)))
      (cons (window-body-width window t)
            (max 50 (- (window-body-height window t) (* 3 (frame-char-height
                                                         (window-frame window)))))))))

(defun snakeoil-draw--whole ()
  "The size of the whole picture at its scale, as (WIDTH . HEIGHT)."
  (cons (ceiling (* snakeoil-draw--scale (plist-get snakeoil-draw--data :width)))
        (ceiling (* snakeoil-draw--scale (plist-get snakeoil-draw--data :height)))))

(defun snakeoil-draw--shown ()
  "The size of the piece in view, as (WIDTH . HEIGHT)."
  (let ((whole (snakeoil-draw--whole))
        (room (snakeoil-draw--window-size)))
    (if room
        (cons (min (car whole) (car room)) (min (cdr whole) (cdr room)))
      whole)))

(defun snakeoil-draw--move-view (left top)
  "Let the view begin at LEFT, TOP, kept inside the picture."
  (let ((whole (snakeoil-draw--whole))
        (shown (snakeoil-draw--shown)))
    (setq snakeoil-draw--view
          (cons (max 0 (min (round left) (- (car whole) (car shown))))
                (max 0 (min (round top) (- (cdr whole) (cdr shown))))))))

(defun snakeoil-draw--anchored (x y window-x window-y ratio)
  "Where the window begins, in pixels, so that X, Y of the picture stays put.
X and Y are seen at WINDOW-X, WINDOW-Y of the window, and the picture
grows by RATIO.  Returns (LEFT . TOP), never below 0."
  (cons (max 0 (round (- (* ratio x) window-x)))
        (max 0 (round (- (* ratio y) window-y)))))

(defun snakeoil-draw--limited (scale)
  "SCALE kept between the smallest size of the picture and `snakeoil-draw-largest'."
  (let ((longest (max (plist-get snakeoil-draw--data :width)
                      (plist-get snakeoil-draw--data :height) 1)))
    (min snakeoil-draw-largest (max scale (/ (float snakeoil-draw-smallest) longest)))))

(defun snakeoil-draw-zoom (factor &optional event)
  "Zoom the picture by FACTOR about the point under the mouse of EVENT.
Without a mouse event it zooms about the middle of the view."
  (with-current-buffer (snakeoil-draw--event-buffer event)
    (let* ((old snakeoil-draw--scale)
           (new (snakeoil-draw--limited (* old factor)))
           (shown (snakeoil-draw--shown))
           (seen (or (and event (posn-object-x-y (event-start event)))
                     (cons (/ (car shown) 2) (/ (cdr shown) 2))))
           (anchor (snakeoil-draw--anchored
                    (+ (car snakeoil-draw--view) (car seen))
                    (+ (cdr snakeoil-draw--view) (cdr seen))
                    (car seen) (cdr seen) (/ new (float old)))))
      (setq snakeoil-draw--scale new)
      (snakeoil-draw--move-view (car anchor) (cdr anchor))
      (snakeoil-draw--render)
      new)))

(defun snakeoil-draw-zoom-in (&optional event)
  "Make the picture larger, about the mouse of EVENT or the middle."
  (interactive (list (and (mouse-event-p last-input-event) last-input-event)))
  (snakeoil-draw-zoom snakeoil-draw-zoom-step event))

(defun snakeoil-draw-zoom-out (&optional event)
  "Make the picture smaller, about the mouse of EVENT or the middle."
  (interactive (list (and (mouse-event-p last-input-event) last-input-event)))
  (snakeoil-draw-zoom (/ 1.0 snakeoil-draw-zoom-step) event))

(defun snakeoil-draw-zoom-reset ()
  "Show the picture at the size it was laid out."
  (interactive)
  (snakeoil-draw-zoom (/ 1.0 snakeoil-draw--scale)))

(defun snakeoil-draw-scroll (left down &optional event)
  "Move the view of the picture LEFT and DOWN pixels, in the picture of EVENT."
  (with-current-buffer (snakeoil-draw--event-buffer event)
    (snakeoil-draw--move-view (+ (car snakeoil-draw--view) left)
                              (+ (cdr snakeoil-draw--view) down))
    (snakeoil-draw--render)))

(defmacro snakeoil-draw--scroller (name left down doc)
  "Define the command NAME that scrolls LEFT and DOWN steps; DOC says where."
  `(defun ,name (&optional event)
     ,doc
     (interactive (list (and (mouse-event-p last-input-event) last-input-event)))
     (snakeoil-draw-scroll (* ,left snakeoil-draw-scroll-step)
                           (* ,down snakeoil-draw-scroll-step) event)))

(snakeoil-draw--scroller snakeoil-draw-scroll-up 0 -1 "Show what is above.")
(snakeoil-draw--scroller snakeoil-draw-scroll-down 0 1 "Show what is below.")
(snakeoil-draw--scroller snakeoil-draw-scroll-left -1 0 "Show what is to the left.")
(snakeoil-draw--scroller snakeoil-draw-scroll-right 1 0 "Show what is to the right.")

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

(defun snakeoil-draw--remove (name)
  "Remove the connection NAME from the model after a yes; return the reason if not."
  (let* ((found (snakeoil-draw--run snakeoil-draw--model "remove"
                                    (snakeoil-draw--file snakeoil-draw--model) name
                                    "--line" (number-to-string snakeoil-draw--line)))
         (reason (if (plist-get found :ok)
                     (run-hook-with-args-until-success 'snakeoil-draw-remove-functions name)
                   (plist-get found :reason))))
    (cond (reason (message "Not removed: %s" reason) reason)
          ((not (y-or-n-p (format "Remove `%s'? " (plist-get found :text)))) "not wanted")
          (t (with-current-buffer snakeoil-draw--model
               (save-excursion
                 (save-restriction
                   (widen)
                   (goto-char (point-min))
                   (forward-line (1- (plist-get found :first)))
                   (delete-region (point) (progn (forward-line (1+ (- (plist-get found :last)
                                                                      (plist-get found :first))))
                                                 (point))))))
             (snakeoil-draw--show)
             (message "Removed from the model, not saved: %s" name)
             nil))))

(defun snakeoil-draw--line-clicked (name)
  "Ask what to do with the connection NAME: jump to it or remove it."
  (pcase (read-char-choice (format "%s: j jump to its line, r remove it, q nothing: " name)
                           '(?j ?r ?q))
    (?j (snakeoil-draw--jump name) nil)
    (?r (snakeoil-draw--remove name))))

(defun snakeoil-draw--redraw-at (line)
  "Draw the part at LINE of the model, with all its inner parts."
  (setq snakeoil-draw--line line
        snakeoil-draw--only nil
        snakeoil-draw--selected nil)
  (snakeoil-draw--show))

(defun snakeoil-draw--open (name)
  "Draw the inside of the box NAME; return the reason if it has none."
  (let ((line (plist-get (seq-find (lambda (b) (equal (plist-get b :name) name))
                                   (plist-get snakeoil-draw--data :boxes))
                         :opens)))
    (if (not line)
        (let ((reason (format "%s has no inner parts" name))) (message "%s" reason) reason)
      (snakeoil-draw--redraw-at line)
      nil)))

(defun snakeoil-draw-up ()
  "Draw the part around the drawn one; return the reason if there is none."
  (interactive)
  (let ((line (plist-get snakeoil-draw--data :parent)))
    (if (not line)
        (let ((reason (format "%s is the outermost part with inner parts"
                              (plist-get snakeoil-draw--data :part))))
          (message "%s" reason)
          reason)
      (snakeoil-draw--redraw-at line)
      nil)))

(defun snakeoil-draw-click (id)
  "Act on a click on the area ID: a port, such as `port:Window.books',
a box or a line.
The second port clicked is connected with the first; returns the reason
if they are not connected, or if a line is not removed or a box not opened."
  (let* ((name (symbol-name id))
         (port (substring name (1+ (string-search ":" name)))))
    (cond
     ((string-prefix-p "line:" name)
      (snakeoil-draw--line-clicked port))
     ((string-prefix-p "box:" name)
      (snakeoil-draw--open port))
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
    (define-key map (kbd "u") #'snakeoil-draw-up)
    (define-key map (kbd "+") #'snakeoil-draw-zoom-in)
    (define-key map (kbd "=") #'snakeoil-draw-zoom-in)
    (define-key map (kbd "-") #'snakeoil-draw-zoom-out)
    (define-key map (kbd "0") #'snakeoil-draw-zoom-reset)
    (dolist (binding '(("C-<wheel-up>" . snakeoil-draw-zoom-in)
                       ("C-<wheel-down>" . snakeoil-draw-zoom-out)
                       ("<wheel-up>" . snakeoil-draw-scroll-up)
                       ("<wheel-down>" . snakeoil-draw-scroll-down)
                       ("S-<wheel-up>" . snakeoil-draw-scroll-left)
                       ("S-<wheel-down>" . snakeoil-draw-scroll-right)
                       ("<wheel-left>" . snakeoil-draw-scroll-left)
                       ("<wheel-right>" . snakeoil-draw-scroll-right)
                       ("<up>" . snakeoil-draw-scroll-up)
                       ("<down>" . snakeoil-draw-scroll-down)
                       ("<left>" . snakeoil-draw-scroll-left)
                       ("<right>" . snakeoil-draw-scroll-right)))
      (define-key map (kbd (car binding)) (cdr binding)))
    map)
  "Keys of the picture.")

(define-derived-mode snakeoil-draw-mode special-mode "SnakeOIL draw"
  "A part of a model as a picture; click two ports to connect them."
  (setq truncate-lines t)
  ;; The piece in view follows the size of the window.
  (add-hook 'window-size-change-functions #'snakeoil-draw--resized nil t))

(defun snakeoil-draw--resized (window)
  "Draw the piece in view again for the new size of WINDOW."
  (with-current-buffer (window-buffer window)
    (when snakeoil-draw--data
      (snakeoil-draw--move-view (car snakeoil-draw--view) (cdr snakeoil-draw--view))
      (snakeoil-draw--render))))

;;;###autoload
(defun snakeoil-draw--marked ()
  "The first and last line of the active region, or nil."
  (when (use-region-p)
    (let ((end (region-end)))
      (prog1 (cons (line-number-at-pos (region-beginning))
                   (line-number-at-pos (if (and (> end (region-beginning))
                                                (save-excursion (goto-char end) (bolp)))
                                           (1- end)
                                         end)))
        (deactivate-mark)))))

(defun snakeoil-draw ()
  "Draw the innermost part at point that has inner parts.
Its inner parts are drawn with their ports and connections.
With an active region, draw only the inner parts marked by it.
Returns the buffer of the picture."
  (interactive)
  (let ((model (current-buffer))
        (line (line-number-at-pos))
        (region (snakeoil-draw--marked)))
    (with-current-buffer (get-buffer-create (format "*draw: %s*" (buffer-name model)))
      (snakeoil-draw-mode)
      (setq snakeoil-draw--model model
            snakeoil-draw--line line
            snakeoil-draw--region region
            snakeoil-draw--only nil
            snakeoil-draw--selected nil)
      (snakeoil-draw--show)
      (display-buffer (current-buffer))
      (current-buffer))))

(provide 'snakeoil-draw)
;;; snakeoil-draw.el ends here
