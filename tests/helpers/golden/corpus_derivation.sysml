package corpus_derivation {
    doc /*
     * Requirement derivation: an original example model of SnakeOIL (the forms of the OMG RequirementDerivationExample).
     *
     * A requirement on a vehicle is derived into two requirements on its parts, and each is satisfied.
     */
    private import ScalarValues::*;
    private import RequirementDerivation::*;

    part def Vehicle {
    }

    part def Brakes {
    }

    part def Controller {
    }

    requirement def StopInTime {
        doc /* The vehicle stops within the allowed distance. */
    }

    requirement def BrakeForce;

    requirement def BrakeResponse;

    #derivation connection def StopDerivation {
        end #original stop : StopInTime;
        end #derive force : BrakeForce;
        end #derive response : BrakeResponse;
    }

    part vehicle : Vehicle {
        part brakes : Brakes;
        part controller : Controller;
    }

    part SafetyCase {
        doc /* The satisfaction of the requirements. */
        ref :>> vehicle;
        satisfy requirement stop_in_time : StopInTime by vehicle;
        satisfy requirement brake_force : BrakeForce by vehicle.brakes;
        satisfy requirement brake_response : BrakeResponse by vehicle.controller;
        #derivation connection : StopDerivation {
            end stop ::> stop_in_time;
            end force ::> brake_force;
            end response ::> brake_response;
        }
    }
}
