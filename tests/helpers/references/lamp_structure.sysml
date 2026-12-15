package LampStructure {
    doc /* A person switches a lamp that lights a wall: an original example model of SnakeOIL.
         *
         * It uses the same structure constructs as the structure half of the OMG Flashlight
         * example (attribute definitions, port definitions, typed and conjugated ports, nested
         * part usages and an interface), so that the committed checks can stand in for it.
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

    part def Room {
        doc /* The person, the lamp and the wall. */

        part person {
            port requestPort : RequestPort;
        }
        part lamp {
            port requestPort : ~RequestPort;
            port glowPort : GlowPort;
        }
        part wall {
            port glowPort : ~GlowPort;
        }

        interface personToLamp connect person.requestPort to lamp.requestPort;
    }
}
