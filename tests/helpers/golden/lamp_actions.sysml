package LampActions {
    private import ScalarValues::*;

    attribute def Request;

    attribute def Glow;

    port def RequestPort {
        out request : Request;
    }

    port def GlowPort {
        out glow : Glow;
    }

    action def Illuminate {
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
