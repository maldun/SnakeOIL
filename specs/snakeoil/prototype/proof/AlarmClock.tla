---- MODULE AlarmClock ----
EXTENDS Integers
VARIABLES state, elapsed, run_time, clock, alarm, last_start_time

Times == (-2)..12  \* the times that are tried
vars == <<state, elapsed, run_time, clock, alarm, last_start_time>>

Init ==
  /\ state = "Idle"
  /\ elapsed = 0
  /\ run_time = 10
  /\ clock = "CLOSED"
  /\ alarm = "CLOSED"
  /\ last_start_time = 0

Do_start(time) ==
  /\ state = "Idle"
  /\ (time > 0)
  /\ state' = "CountDown"
  /\ elapsed' = 0
  /\ run_time' = time
  /\ clock' = "OPEN"
  /\ alarm' = alarm
  /\ last_start_time' = time

Do_sound ==
  /\ (state = "CountDown" /\ elapsed >= run_time)
  /\ state' = "Alarm"
  /\ elapsed' = 0
  /\ run_time' = run_time
  /\ clock' = "CLOSED"
  /\ alarm' = "OPEN"
  /\ last_start_time' = last_start_time

Do_close ==
  /\ state = "Alarm"
  /\ state' = "Idle"
  /\ elapsed' = 0
  /\ run_time' = run_time
  /\ clock' = clock
  /\ alarm' = "CLOSED"
  /\ last_start_time' = last_start_time

Tick ==
  /\ (state = "CountDown" => elapsed + 1 <= run_time)
  /\ elapsed' = IF (state = "CountDown") \/ elapsed < 14 THEN elapsed + 1 ELSE elapsed
  /\ UNCHANGED <<state, run_time, clock, alarm, last_start_time>>

Next ==
  \/ (\E time \in Times : Do_start(time))
  \/ (Do_sound)
  \/ (Do_close)
  \/ Tick

Spec == Init /\ [][Next]_vars /\ WF_vars(Tick) /\ WF_vars(Do_sound)

Rule_REQ_AC_001 == ((state = "Idle") => ((clock = "CLOSED") /\ (alarm = "CLOSED")))
Rule_REQ_AC_002 == ((state = "CountDown") => ((clock = "OPEN") /\ (alarm = "CLOSED")))
Rule_REQ_AC_003 == ((state = "Alarm") => ((clock = "CLOSED") /\ (alarm = "OPEN")))
Rule_REQ_AC_004 == ((state = "CountDown") => (run_time = last_start_time))
Rule_REQ_AC_005 == ((state = "CountDown") => (elapsed <= run_time))
Rule_REQ_AC_006 == ((state = "CountDown" /\ elapsed >= run_time)) => (elapsed = last_start_time)
Rule_REQ_AC_007 == ((state = "CountDown")) ~> ((state = "Alarm"))
Rule_assert_1_of_close == (state = "Alarm") => (clock = "CLOSED")
Rule_reach_Idle == state # "Idle"
Rule_reach_CountDown == state # "CountDown"
Rule_reach_Alarm == state # "Alarm"

====
