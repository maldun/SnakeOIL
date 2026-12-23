(declare-const a Real)(declare-const s Real)(declare-const t Real)(declare-const m Int)(assert (and (> a 0) (> t 0) (>= m 0) (> s 0) (>= (* s s) a)))(assert (< a 0))(check-sat)
