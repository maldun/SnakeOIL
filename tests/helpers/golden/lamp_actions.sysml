package lamp_actions {
    doc /*
     * A person switches a lamp that lights a wall, with the actions behind it: an original example.
     *
     * It uses the same action constructs as the Flashlight example of OMG (an action with
     * three nested actions, typed and untyped parameters, two succession flows, an action
     * usage at the top level, performs with a binding in parts and a perform in an
     * interface), so that the committed checks can stand in for it.
     */
    private import ScalarValues::*;

    attribute def Request {
        doc /* A request to switch the lamp on or off. */
    }

    attribute def Glow {
        doc /* The light of the lamp. */
    }

    port def RequestPort {
        doc /* Sends a request. */
        out request : Request;
    }

    port def GlowPort {
        doc /* Sends light. */
        out glow : Glow;
    }

    action def Illuminate {
        doc /* Switch on, shine, and light the wall. */
        action Press {
            out request : Request;
        }
        action Radiate {
            in request;
            out glow : Glow;
        }
        action Receive {
            in glow : Glow;
        }
        succession flow request_flow from Press.request to Radiate.request;
        succession flow glow_flow from Radiate.glow to Receive.glow;
    }
    action illuminate : Illuminate;

    part def Room {
        doc /* The person, the lamp and the wall. */
        part Person {
            port request_port : RequestPort;
            perform illuminate.Press {
                out request = request_port.request;
            }
        }
        part Lamp {
            port request_port : ~RequestPort;
            port glow_port : GlowPort;
            perform illuminate.Radiate {
                in request = request_port.request;
                out glow = glow_port.glow;
            }
        }
        part Wall {
            port glow_port : ~GlowPort;
            perform illuminate.Receive {
                in glow = glow_port.glow;
            }
        }
        interface person_to_lamp connect Person.request_port to Lamp.request_port {
            perform illuminate.request_flow;
        }
        interface lamp_to_wall connect Lamp.glow_port to Wall.glow_port {
            perform illuminate.glow_flow;
        }
    }
}
