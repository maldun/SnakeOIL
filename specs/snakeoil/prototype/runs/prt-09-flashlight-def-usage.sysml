package Flashlight {
    private import ScalarValues::*;

    attribute def OnOffCmd;

    attribute def Light;

    port def OnOffCmdPort {
        out onOffCmd : OnOffCmd;
    }

    port def LightPort {
        out light : Light;
    }

    action def IlluminateRegion {
        action sendOnOffCmd {
            out onOffCmd : OnOffCmd;
        }
        action produceDirectedLight {
            in onOffCmd;
            out light : Light;
        }
        action reflectLight {
            in light : Light;
        }
        succession flow onOffCmdFlow from sendOnOffCmd.onOffCmd to produceDirectedLight.onOffCmd;
        succession flow lightFlow from produceDirectedLight.light to reflectLight.light;
    }
    action illuminateRegion : IlluminateRegion;

    part def Context {
        part user {
            port onOffCmdPort : OnOffCmdPort;
            perform illuminateRegion.sendOnOffCmd {
                out onOffCmd = onOffCmdPort.onOffCmd;
            }
        }
        part flashlight {
            port onOffCmdPort : ~OnOffCmdPort;
            port lightPort : LightPort;
            perform illuminateRegion.produceDirectedLight {
                in onOffCmd = onOffCmdPort.onOffCmd;
                out light = lightPort.light;
            }
        }
        part reflectingSource {
            port lightPort : ~LightPort;
            perform illuminateRegion.reflectLight {
                in light = lightPort.light;
            }
        }
        interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort {
            perform illuminateRegion.onOffCmdFlow;
        }
    }
}
