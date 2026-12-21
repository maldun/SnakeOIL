package LampActions {
    doc /* A person switches a lamp that lights a wall, with the actions behind it: an original example.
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

        action press {
            out request : Request;
        }
        action radiate {
            in request;
            out glow : Glow;
        }
        action receive {
            in glow : Glow;
        }

        succession flow requestFlow from press.request to radiate.request;
        succession flow glowFlow from radiate.glow to receive.glow;
    }

    action illuminate : Illuminate;

    part def Room {
        doc /* The person, the lamp and the wall. */

        part person {
            port requestPort : RequestPort;
            perform illuminate.press {
                out request = requestPort.request;
            }
        }
        part lamp {
            port requestPort : ~RequestPort;
            port glowPort : GlowPort;
            perform illuminate.radiate {
                in request = requestPort.request;
                out glow = glowPort.glow;
            }
        }
        part wall {
            port glowPort : ~GlowPort;
            perform illuminate.receive {
                in glow = glowPort.glow;
            }
        }

        interface personToLamp connect person.requestPort to lamp.requestPort {
            perform illuminate.requestFlow;
        }
        interface lampToWall connect lamp.glowPort to wall.glowPort {
            perform illuminate.glowFlow;
        }
    }
}
