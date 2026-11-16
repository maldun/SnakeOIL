// Architecture of SnakeOIL (written by people; the mirror files hold the requirement definitions).
// Slice 1 is complete (N-5, N-6); the translator parts are placed, their behavior follows with slice 2.
package SnakeOILArchitecture {
    private import ScalarValues::*;

    package Items {
        item def ModelSource { doc /* a model file of the language */ }
        item def StructureModel { doc /* parts, attributes, ports, unit types (IF-002) */ }
        item def RequirementModel { doc /* requirements with formal part and prose (IF-006) */ }
        item def BehaviorModel { doc /* state machines, guards (IF-007) */ }
        item def SysMLText { doc /* SysML v2 textual notation (IF-003) */ }
        item def ProblemRecord { doc /* file, line, name, kind (IF-004) */ attribute kind : String; }
        item def CheckReport { doc /* verdict and pilot messages (IF-005) */ attribute accepted : Boolean; }
    }
    private import Items::*;

    port def StructurePort { out item structure : StructureModel; }
    port def RequirementPort { out item requirements : RequirementModel; }
    port def BehaviorPort { out item behavior : BehaviorModel; }
    port def TextPort { out item text : SysMLText; }
    port def ProblemPort { out item problem : ProblemRecord; }

    part def LanguageLib { doc /* names a model may import (IF-001) */ }
    part def StructureReader; part def RequirementReader; part def BehaviorReader;
    part def Reader {
        out port structureOut : StructurePort;
        out port requirementOut : RequirementPort;
        out port behaviorOut : BehaviorPort;
        out port problemOut : ProblemPort;
        part structureReader : StructureReader;
        part requirementReader : RequirementReader;
        part behaviorReader : BehaviorReader;
    }
    part def StructureWriter; part def RequirementWriter; part def BehaviorWriter;
    part def Writer {
        in port structureIn : ~StructurePort;
        in port requirementIn : ~RequirementPort;
        in port behaviorIn : ~BehaviorPort;
        out port textOut : TextPort;
        out port problemOut : ProblemPort;
        part structureWriter : StructureWriter;
        part requirementWriter : RequirementWriter;
        part behaviorWriter : BehaviorWriter;
    }
    part def Diagnostics { in port problemIn : ~ProblemPort; }
    part def ReferenceCheck {
        doc /* runs the OMG pilot implementation (N-5) */
        in port textIn : ~TextPort;
    }
    part def DevEnvironment { doc /* container and venv recipes, ./dev (N-6) */ }

    part def Translator {
        part languageLib : LanguageLib;
        part reader : Reader;
        part writer : Writer;
        part diagnostics : Diagnostics;
        part referenceCheck : ReferenceCheck;
        part devEnvironment : DevEnvironment;

        // information flows between the parts (the contracts are IF-001 .. IF-008)
        flow of StructureModel from reader.structureOut.structure to writer.structureIn.structure;
        flow of RequirementModel from reader.requirementOut.requirements to writer.requirementIn.requirements;
        flow of BehaviorModel from reader.behaviorOut.behavior to writer.behaviorIn.behavior;
        flow of ProblemRecord from reader.problemOut.problem to diagnostics.problemIn.problem;
        flow of ProblemRecord from writer.problemOut.problem to diagnostics.problemIn.problem;
        flow of SysMLText from writer.textOut.text to referenceCheck.textIn.text;
    }

    part system : Translator;

    // ---------------------------------------------------------------
    // What realizes which requirement (written links)
    // ---------------------------------------------------------------
    requirement reqSyn001 : Spec_snakeoil::requirements::ReqSyn001;
    satisfy reqSyn001 by system.reader;
    requirement reqSyn002 : Spec_snakeoil::requirements::ReqSyn002;
    satisfy reqSyn002 by system.reader;
    requirement reqSyn003 : Spec_snakeoil::requirements::ReqSyn003;
    satisfy reqSyn003 by system.reader.structureReader;
    requirement reqSyn004 : Spec_snakeoil::requirements::ReqSyn004;
    satisfy reqSyn004 by system.reader.requirementReader;
    requirement reqSyn005 : Spec_snakeoil::requirements::ReqSyn005;
    satisfy reqSyn005 by system.reader.requirementReader;
    requirement reqSyn006 : Spec_snakeoil::requirements::ReqSyn006;
    satisfy reqSyn006 by system.reader.behaviorReader;
    requirement reqSyn007 : Spec_snakeoil::requirements::ReqSyn007;
    satisfy reqSyn007 by system.reader.structureReader;
    requirement reqSyn008 : Spec_snakeoil::requirements::ReqSyn008;
    satisfy reqSyn008 by system.reader.requirementReader;
    requirement reqSyn009 : Spec_snakeoil::requirements::ReqSyn009;
    satisfy reqSyn009 by system.reader.structureReader;
    requirement reqSyn010 : Spec_snakeoil::requirements::ReqSyn010;
    satisfy reqSyn010 by system.reader.structureReader;
    requirement reqSyn011 : Spec_snakeoil::requirements::ReqSyn011;
    satisfy reqSyn011 by system.reader.requirementReader;
    requirement reqStr001 : Spec_snakeoil::requirements::ReqStr001;
    satisfy reqStr001 by system.writer.structureWriter;
    requirement reqStr002 : Spec_snakeoil::requirements::ReqStr002;
    satisfy reqStr002 by system.writer.structureWriter;
    requirement reqStr003 : Spec_snakeoil::requirements::ReqStr003;
    satisfy reqStr003 by system.writer.structureWriter;
    requirement reqStr004 : Spec_snakeoil::requirements::ReqStr004;
    satisfy reqStr004 by system.writer.structureWriter;
    requirement reqStr005 : Spec_snakeoil::requirements::ReqStr005;
    satisfy reqStr005 by system.writer.structureWriter;
    requirement reqStr006 : Spec_snakeoil::requirements::ReqStr006;
    satisfy reqStr006 by system.writer.structureWriter;
    requirement reqStr007 : Spec_snakeoil::requirements::ReqStr007;
    satisfy reqStr007 by system.writer.structureWriter;
    requirement reqStr008 : Spec_snakeoil::requirements::ReqStr008;
    satisfy reqStr008 by system.writer.structureWriter;
    requirement reqStr009 : Spec_snakeoil::requirements::ReqStr009;
    satisfy reqStr009 by system.writer.structureWriter;
    requirement reqStr010 : Spec_snakeoil::requirements::ReqStr010;
    satisfy reqStr010 by system.writer.structureWriter;
    requirement reqRqt001 : Spec_snakeoil::requirements::ReqRqt001;
    satisfy reqRqt001 by system.writer.requirementWriter;
    requirement reqRqt002 : Spec_snakeoil::requirements::ReqRqt002;
    satisfy reqRqt002 by system.writer.requirementWriter;
    requirement reqRqt003 : Spec_snakeoil::requirements::ReqRqt003;
    satisfy reqRqt003 by system.writer.requirementWriter;
    requirement reqRqt004 : Spec_snakeoil::requirements::ReqRqt004;
    satisfy reqRqt004 by system.writer.requirementWriter;
    requirement reqRqt005 : Spec_snakeoil::requirements::ReqRqt005;
    satisfy reqRqt005 by system.writer.requirementWriter;
    requirement reqBeh001 : Spec_snakeoil::requirements::ReqBeh001;
    satisfy reqBeh001 by system.writer.behaviorWriter;
    requirement reqBeh002 : Spec_snakeoil::requirements::ReqBeh002;
    satisfy reqBeh002 by system.writer.behaviorWriter;
    requirement reqBeh003 : Spec_snakeoil::requirements::ReqBeh003;
    satisfy reqBeh003 by system.writer.behaviorWriter;
    requirement reqBeh004 : Spec_snakeoil::requirements::ReqBeh004;
    satisfy reqBeh004 by system.writer.behaviorWriter;
    requirement reqBeh005 : Spec_snakeoil::requirements::ReqBeh005;
    satisfy reqBeh005 by system.writer.behaviorWriter;
    requirement reqBeh006 : Spec_snakeoil::requirements::ReqBeh006;
    satisfy reqBeh006 by system.writer.behaviorWriter;
    requirement reqDgn001 : Spec_snakeoil::requirements::ReqDgn001;
    satisfy reqDgn001 by system.diagnostics;
    requirement reqDgn002 : Spec_snakeoil::requirements::ReqDgn002;
    satisfy reqDgn002 by system.diagnostics;
    requirement reqDgn003 : Spec_snakeoil::requirements::ReqDgn003;
    satisfy reqDgn003 by system.diagnostics;
    requirement reqDgn004 : Spec_snakeoil::requirements::ReqDgn004;
    satisfy reqDgn004 by system.diagnostics;
    requirement reqDgn005 : Spec_snakeoil::requirements::ReqDgn005;
    satisfy reqDgn005 by system.diagnostics;
    requirement reqRep001 : Spec_snakeoil::requirements::ReqRep001;
    satisfy reqRep001 by system.writer;
    requirement reqRep002 : Spec_snakeoil::requirements::ReqRep002;
    satisfy reqRep002 by system;
    requirement reqRep003 : Spec_snakeoil::requirements::ReqRep003;
    satisfy reqRep003 by system.devEnvironment;
    requirement reqRep004 : Spec_snakeoil::requirements::ReqRep004;
    satisfy reqRep004 by system.devEnvironment;
    requirement reqRef001 : Spec_snakeoil::requirements::ReqRef001;
    satisfy reqRef001 by system.referenceCheck;
    requirement reqRef002 : Spec_snakeoil::requirements::ReqRef002;
    satisfy reqRef002 by system.referenceCheck;
    requirement reqRef003 : Spec_snakeoil::requirements::ReqRef003;
    satisfy reqRef003 by system.referenceCheck;
    requirement reqRef004 : Spec_snakeoil::requirements::ReqRef004;
    satisfy reqRef004 by system.referenceCheck;
    requirement reqRef005 : Spec_snakeoil::requirements::ReqRef005;
    satisfy reqRef005 by system.referenceCheck;
    requirement reqRef006 : Spec_snakeoil::requirements::ReqRef006;
    satisfy reqRef006 by system.referenceCheck;
    requirement reqChk001Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk001;
    satisfy reqChk001Node by system.referenceCheck;
    requirement reqChk002Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk002;
    satisfy reqChk002Node by system.referenceCheck;
    requirement reqChk003Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk003;
    satisfy reqChk003Node by system.referenceCheck;
    requirement reqChk004Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk004;
    satisfy reqChk004Node by system.referenceCheck;
    requirement reqChk005Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk005;
    satisfy reqChk005Node by system.referenceCheck;
    requirement reqChk006Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk006;
    satisfy reqChk006Node by system.referenceCheck;
    requirement reqChk007Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk007;
    satisfy reqChk007Node by system.referenceCheck;
    requirement reqChk008Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk008;
    satisfy reqChk008Node by system.referenceCheck;
    requirement reqChk009Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk009;
    satisfy reqChk009Node by system.referenceCheck;
    requirement reqChk010Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk010;
    satisfy reqChk010Node by system.referenceCheck;
    requirement reqChk011Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk011;
    satisfy reqChk011Node by system.referenceCheck;
    requirement reqEnv001Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv001;
    satisfy reqEnv001Node by system.devEnvironment;
    requirement reqEnv002Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv002;
    satisfy reqEnv002Node by system.devEnvironment;
    requirement reqEnv003Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv003;
    satisfy reqEnv003Node by system.devEnvironment;
    requirement reqEnv004Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv004;
    satisfy reqEnv004Node by system.devEnvironment;
    requirement reqEnv005Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv005;
    satisfy reqEnv005Node by system.devEnvironment;
    requirement reqEnv006Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv006;
    satisfy reqEnv006Node by system.devEnvironment;
    requirement reqEnv007Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv007;
    satisfy reqEnv007Node by system.devEnvironment;
    requirement reqEnv008Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv008;
    satisfy reqEnv008Node by system.devEnvironment;
}
