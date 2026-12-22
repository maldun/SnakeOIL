package close_machine {
    private import ScalarValues::*;
    enum def Status {
        enum OPEN;
        enum CLOSED;
    }
    part def Task {
        attribute title : String;
        attribute status : Status := Status::OPEN;
    }
    part def Pomodoro {
        ref part current : Task[0..1];
        attribute rounds : Integer := 0;
    }
    state def Session {
        action def close {
            inout ref part p : Pomodoro;
            first start;
            then action needs { assert constraint { p.current != null } }
            then assign p.current.status := Status::CLOSED;
            then assign p.current := null;
            then done;
        }
    }
}
