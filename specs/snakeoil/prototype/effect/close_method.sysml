package close_method {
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
        action close {
            first start;
            then action needs { assert constraint { current != null } }
            then assign current.status := Status::CLOSED;
            then assign current := null;
            then done;
        }
        action count {
            in attribute limit : Integer;
            first start;
            then if rounds < limit {
                assign rounds := rounds + (1);
            } else {
                assign rounds := 0;
            }
            then done;
        }
    }
}
