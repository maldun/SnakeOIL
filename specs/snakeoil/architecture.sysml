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

    // slice 2: language library, diagnostics, reader and writer
    requirement reqLib001Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib001;
    satisfy reqLib001Node by system.languageLib;
    requirement reqLib002Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib002;
    satisfy reqLib002Node by system.languageLib;
    requirement reqLib003Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib003;
    satisfy reqLib003Node by system.languageLib;
    requirement reqLib004Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib004;
    satisfy reqLib004Node by system.languageLib;
    requirement reqLib005Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib005;
    satisfy reqLib005Node by system.languageLib;
    requirement reqLib006Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib006;
    satisfy reqLib006Node by system.languageLib;
    requirement reqLib007Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib007;
    satisfy reqLib007Node by system.languageLib;
    requirement reqLib008Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib008;
    satisfy reqLib008Node by system.languageLib;
    requirement reqDia001Node : Spec_snakeoil_nodes_N_4_diagnostics::requirements::ReqDia001;
    satisfy reqDia001Node by system.diagnostics;
    requirement reqDia002Node : Spec_snakeoil_nodes_N_4_diagnostics::requirements::ReqDia002;
    satisfy reqDia002Node by system.diagnostics;
    requirement reqDia003Node : Spec_snakeoil_nodes_N_4_diagnostics::requirements::ReqDia003;
    satisfy reqDia003Node by system.diagnostics;
    requirement reqDia004Node : Spec_snakeoil_nodes_N_4_diagnostics::requirements::ReqDia004;
    satisfy reqDia004Node by system.diagnostics;
    requirement reqDia005Node : Spec_snakeoil_nodes_N_4_diagnostics::requirements::ReqDia005;
    satisfy reqDia005Node by system.diagnostics;
    requirement reqDia006Node : Spec_snakeoil_nodes_N_4_diagnostics::requirements::ReqDia006;
    satisfy reqDia006Node by system.diagnostics;
    requirement reqDia007Node : Spec_snakeoil_nodes_N_4_diagnostics::requirements::ReqDia007;
    satisfy reqDia007Node by system.diagnostics;
    requirement reqRdr001Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr001;
    satisfy reqRdr001Node by system.reader;
    requirement reqRdr002Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr002;
    satisfy reqRdr002Node by system.reader;
    requirement reqRdr003Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr003;
    satisfy reqRdr003Node by system.reader;
    requirement reqRdr004Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr004;
    satisfy reqRdr004Node by system.reader;
    requirement reqRdr005Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr005;
    satisfy reqRdr005Node by system.reader;
    requirement reqRdr006Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr006;
    satisfy reqRdr006Node by system.reader;
    requirement reqWrt001Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt001;
    satisfy reqWrt001Node by system.writer;
    requirement reqWrt002Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt002;
    satisfy reqWrt002Node by system.writer;
    requirement reqWrt003Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt003;
    satisfy reqWrt003Node by system.writer;
    requirement reqSrd001Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd001;
    satisfy reqSrd001Node by system.reader.structureReader;
    requirement reqSrd002Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd002;
    satisfy reqSrd002Node by system.reader.structureReader;
    requirement reqSrd003Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd003;
    satisfy reqSrd003Node by system.reader.structureReader;
    requirement reqSrd004Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd004;
    satisfy reqSrd004Node by system.reader.structureReader;
    requirement reqSrd005Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd005;
    satisfy reqSrd005Node by system.reader.structureReader;
    requirement reqSrd006Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd006;
    satisfy reqSrd006Node by system.reader.structureReader;
    requirement reqSrd007Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd007;
    satisfy reqSrd007Node by system.reader.structureReader;
    requirement reqSrd008Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd008;
    satisfy reqSrd008Node by system.reader.structureReader;
    requirement reqSrd009Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd009;
    satisfy reqSrd009Node by system.reader.structureReader;
    requirement reqSrd010Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd010;
    satisfy reqSrd010Node by system.reader.structureReader;
    requirement reqSrd011Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd011;
    satisfy reqSrd011Node by system.reader.structureReader;
    requirement reqSrd012Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd012;
    satisfy reqSrd012Node by system.reader.structureReader;
    requirement reqSwr001Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr001;
    satisfy reqSwr001Node by system.writer.structureWriter;
    requirement reqSwr002Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr002;
    satisfy reqSwr002Node by system.writer.structureWriter;
    requirement reqSwr003Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr003;
    satisfy reqSwr003Node by system.writer.structureWriter;
    requirement reqSwr004Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr004;
    satisfy reqSwr004Node by system.writer.structureWriter;
    requirement reqSwr005Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr005;
    satisfy reqSwr005Node by system.writer.structureWriter;
    requirement reqSwr006Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr006;
    satisfy reqSwr006Node by system.writer.structureWriter;
    requirement reqSwr007Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr007;
    satisfy reqSwr007Node by system.writer.structureWriter;
    requirement reqSwr008Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr008;
    satisfy reqSwr008Node by system.writer.structureWriter;
    requirement reqSwr009Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr009;
    satisfy reqSwr009Node by system.writer.structureWriter;
    requirement reqSwr010Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr010;
    satisfy reqSwr010Node by system.writer.structureWriter;
    requirement reqSwr011Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr011;
    satisfy reqSwr011Node by system.writer.structureWriter;
    requirement reqSwr012Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr012;
    satisfy reqSwr012Node by system.writer.structureWriter;
    requirement reqTrn001 : Spec_snakeoil::requirements::ReqTrn001;
    satisfy reqTrn001 by system;
    requirement reqTrn002 : Spec_snakeoil::requirements::ReqTrn002;
    satisfy reqTrn002 by system;
    requirement reqTrn003 : Spec_snakeoil::requirements::ReqTrn003;
    satisfy reqTrn003 by system;

    // interface requirements (IF-002 provided by the reader, IF-004 by the diagnostics)
    requirement if002 : Spec_snakeoil_nodes_N_2_reader::requirements::If002;
    satisfy if002 by system.reader;
    requirement if004 : Spec_snakeoil_nodes_N_4_diagnostics::requirements::If004;
    satisfy if004 by system.diagnostics;

    // amendment A-03 (names): quoting, camel case, collisions, finite defaults
    requirement reqSwr013Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr013;
    satisfy reqSwr013Node by system.writer.structureWriter;
    requirement reqSwr014Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr014;
    satisfy reqSwr014Node by system.writer.structureWriter;
    requirement reqSwr015Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr015;
    satisfy reqSwr015Node by system.writer.structureWriter;
    requirement reqSrd013Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd013;
    satisfy reqSrd013Node by system.reader.structureReader;

    // slice 3: requirements translation
    requirement reqLib009Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib009;
    satisfy reqLib009Node by system.languageLib;
    requirement reqLib010Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib010;
    satisfy reqLib010Node by system.languageLib;
    requirement reqLib011Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib011;
    satisfy reqLib011Node by system.languageLib;
    requirement reqLib012Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib012;
    satisfy reqLib012Node by system.languageLib;
    requirement reqRdr007Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr007;
    satisfy reqRdr007Node by system.reader;
    requirement reqRdr008Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr008;
    satisfy reqRdr008Node by system.reader;
    requirement reqRdr009Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr009;
    satisfy reqRdr009Node by system.reader;
    requirement reqRdr010Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr010;
    satisfy reqRdr010Node by system.reader;
    requirement if006Node : Spec_snakeoil_nodes_N_2_reader::requirements::If006;
    satisfy if006Node by system.reader;
    requirement reqWrt004Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt004;
    satisfy reqWrt004Node by system.writer;
    requirement reqWrt005Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt005;
    satisfy reqWrt005Node by system.writer;
    requirement reqRqr001Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr001;
    satisfy reqRqr001Node by system.reader.requirementReader;
    requirement reqRqr002Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr002;
    satisfy reqRqr002Node by system.reader.requirementReader;
    requirement reqRqr003Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr003;
    satisfy reqRqr003Node by system.reader.requirementReader;
    requirement reqRqr004Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr004;
    satisfy reqRqr004Node by system.reader.requirementReader;
    requirement reqRqr005Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr005;
    satisfy reqRqr005Node by system.reader.requirementReader;
    requirement reqRqr006Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr006;
    satisfy reqRqr006Node by system.reader.requirementReader;
    requirement reqRqr007Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr007;
    satisfy reqRqr007Node by system.reader.requirementReader;
    requirement reqRqr008Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr008;
    satisfy reqRqr008Node by system.reader.requirementReader;
    requirement reqRqr009Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr009;
    satisfy reqRqr009Node by system.reader.requirementReader;
    requirement reqRqr010Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr010;
    satisfy reqRqr010Node by system.reader.requirementReader;
    requirement reqRqr011Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr011;
    satisfy reqRqr011Node by system.reader.requirementReader;
    requirement reqRqr012Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr012;
    satisfy reqRqr012Node by system.reader.requirementReader;
    requirement reqRqr013Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr013;
    satisfy reqRqr013Node by system.reader.requirementReader;
    requirement reqRqr014Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr014;
    satisfy reqRqr014Node by system.reader.requirementReader;
    requirement reqRqr015Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr015;
    satisfy reqRqr015Node by system.reader.requirementReader;
    requirement reqRqr016Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr016;
    satisfy reqRqr016Node by system.reader.requirementReader;
    requirement reqRqr017Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr017;
    satisfy reqRqr017Node by system.reader.requirementReader;
    requirement reqRqr018Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr018;
    satisfy reqRqr018Node by system.reader.requirementReader;
    requirement reqRqr019Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr019;
    satisfy reqRqr019Node by system.reader.requirementReader;
    requirement reqRqr020Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr020;
    satisfy reqRqr020Node by system.reader.requirementReader;
    requirement reqRqr021Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr021;
    satisfy reqRqr021Node by system.reader.requirementReader;
    requirement reqRqr022Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr022;
    satisfy reqRqr022Node by system.reader.requirementReader;
    requirement reqRqr023Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr023;
    satisfy reqRqr023Node by system.reader.requirementReader;
    requirement reqRqr024Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr024;
    satisfy reqRqr024Node by system.reader.requirementReader;
    requirement reqRqr025Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr025;
    satisfy reqRqr025Node by system.reader.requirementReader;
    requirement reqRqr026Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr026;
    satisfy reqRqr026Node by system.reader.requirementReader;
    requirement reqRqr027Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr027;
    satisfy reqRqr027Node by system.reader.requirementReader;
    requirement reqRqr028Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr028;
    satisfy reqRqr028Node by system.reader.requirementReader;
    requirement reqRqr029Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr029;
    satisfy reqRqr029Node by system.reader.requirementReader;
    requirement reqRqw001Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw001;
    satisfy reqRqw001Node by system.writer.requirementWriter;
    requirement reqRqw002Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw002;
    satisfy reqRqw002Node by system.writer.requirementWriter;
    requirement reqRqw003Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw003;
    satisfy reqRqw003Node by system.writer.requirementWriter;
    requirement reqRqw004Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw004;
    satisfy reqRqw004Node by system.writer.requirementWriter;
    requirement reqRqw005Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw005;
    satisfy reqRqw005Node by system.writer.requirementWriter;
    requirement reqRqw006Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw006;
    satisfy reqRqw006Node by system.writer.requirementWriter;
    requirement reqRqw007Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw007;
    satisfy reqRqw007Node by system.writer.requirementWriter;
    requirement reqRqw008Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw008;
    satisfy reqRqw008Node by system.writer.requirementWriter;
    requirement reqRqw009Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw009;
    satisfy reqRqw009Node by system.writer.requirementWriter;
    requirement reqRqw010Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw010;
    satisfy reqRqw010Node by system.writer.requirementWriter;
    requirement reqRqw011Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw011;
    satisfy reqRqw011Node by system.writer.requirementWriter;
    requirement reqRqw012Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw012;
    satisfy reqRqw012Node by system.writer.requirementWriter;
    requirement reqRqw013Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw013;
    satisfy reqRqw013Node by system.writer.requirementWriter;
    requirement reqRqw014Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw014;
    satisfy reqRqw014Node by system.writer.requirementWriter;
    requirement reqRqw015Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_2_requirement_writer::requirements::ReqRqw015;
    satisfy reqRqw015Node by system.writer.requirementWriter;
}
