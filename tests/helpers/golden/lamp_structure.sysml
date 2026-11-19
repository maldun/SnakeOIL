package LampStructure {
    private import ScalarValues::*;

    attribute def Request;

    attribute def Glow;

    port def RequestPort {
        out request : Request;
    }

    port def GlowPort {
        out glow : Glow;
    }

    part def Room {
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
