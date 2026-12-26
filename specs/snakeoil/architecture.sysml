// Architecture of SnakeOIL: the part tree is the node tree of decomposition.yaml (rule 7 of the
// decomposition skill). N-0 is the system; N-1 to N-6 are its parts; N-2 and N-3 hold their children.
// Every interface IF-nnn is one port def <'IF-nnn.port'>: the provider has the port, each consumer the
// conjugate, and a connection in the closest common parent links them. A boundary interface of an
// inner node is a port of that node, bound to the port of the child that realizes it.
// The package SnakeOILOverall at the end is the overall architecture of the top-level spec (section 4.3);
// Plan refines it into the node tree.
// Checked by decomp_check.py (M1 to M7); node, code and module map: decomposition.yaml, A-23, F-15.
package SnakeOILArchitecture {
    private import ScalarValues::*;

    package Items {
        item def ModelVocabulary { doc /* the names a model may import: Part, Port, Requirement, ... (IF-001) */ }
        item def ModelSource { doc /* a model file of the language */ }
        item def StructureModel { doc /* parts, attributes, ports, unit types, bindings and bound values (IF-002) */ }
        item def RequirementModel { doc /* requirements with formal part and prose (IF-006) */ }
        item def BehaviorModel { doc /* state machines, guards (IF-007) */ }
        item def SysMLText { doc /* SysML v2 textual notation (IF-003) */ }
        item def ProblemRecord { doc /* file, line, name, kind (IF-004) */ attribute kind : String; }
        item def CheckReport { doc /* verdict and pilot messages (IF-005) */ attribute accepted : Boolean; }
        item def Fragment { doc /* text of one member of the document, written into the sink (IF-008) */ }
    }
    private import Items::*;

    // The ports are written from the side of the provider; a consumer has the conjugate.
    port def <'IF-001.port'> ModelVocabularyPort { out item vocabulary : ModelVocabulary; }
    port def <'IF-002.port'> StructureModelPort { out item structure : StructureModel; }
    port def <'IF-003.port'> SysMLTextPort { out item text : SysMLText; }
    port def <'IF-004.port'> ProblemRecordPort { in item problem : ProblemRecord; }
    port def <'IF-005.port'> CheckReportPort { out item report : CheckReport; }
    port def <'IF-006.port'> RequirementModelPort { out item requirements : RequirementModel; }
    port def <'IF-007.port'> BehaviorModelPort { out item behavior : BehaviorModel; }
    port def <'IF-008.port'> FragmentSinkPort { in item fragment : Fragment; }

    // N-1: code: vocabulary.py, lib/
    // names a model may import (IF-001)
    part def LanguageLibrary {
        port modelVocabulary : ModelVocabularyPort;
    }

    // N-2.1, N-2.2, N-2.3: reader/structure.py, source.py, actions.py, packages.py, derivations.py,
    // connections.py (bind, bound values, member ends; G-CONNECT.VALUE, variant B, maldun 2026-12-25);
    // reader/requirements.py; reader/states.py
    part def StructureReader {
        port vocabularyIn : ~ModelVocabularyPort;
        port problemOut : ~ProblemRecordPort;
        port structureOut : StructureModelPort;
    }
    part def RequirementReader {
        port vocabularyIn : ~ModelVocabularyPort;
        port problemOut : ~ProblemRecordPort;
        port requirementOut : RequirementModelPort;
    }
    part def BehaviorReader {
        port vocabularyIn : ~ModelVocabularyPort;
        port problemOut : ~ProblemRecordPort;
        port behaviorOut : BehaviorModelPort;
    }
    // N-2: the boundary ports are bound to the ports of the children that realize them.
    part def Reader {
        port vocabularyIn : ~ModelVocabularyPort;
        port problemOut : ~ProblemRecordPort;
        port structureOut : StructureModelPort;
        port requirementOut : RequirementModelPort;
        port behaviorOut : BehaviorModelPort;
        part structureReader : StructureReader;
        part requirementReader : RequirementReader;
        part behaviorReader : BehaviorReader;
        bind vocabularyIn = structureReader.vocabularyIn;
        bind vocabularyIn = requirementReader.vocabularyIn;
        bind vocabularyIn = behaviorReader.vocabularyIn;
        bind problemOut = structureReader.problemOut;
        bind problemOut = requirementReader.problemOut;
        bind problemOut = behaviorReader.problemOut;
        bind structureOut = structureReader.structureOut;
        bind requirementOut = requirementReader.requirementOut;
        bind behaviorOut = behaviorReader.behaviorOut;
    }

    // N-3.1, N-3.2, N-3.3: writer/structure.py, actions.py, packages.py, derivations.py, names.py, keywords.py,
    // hiding.py, library_features.py; writer/requirements.py; writer/states.py
    part def StructureWriter {
        port structureIn : ~StructureModelPort;
        port problemOut : ~ProblemRecordPort;
        port textOut : SysMLTextPort;
        port fragmentSink : FragmentSinkPort;
    }
    part def RequirementWriter {
        port requirementIn : ~RequirementModelPort;
        port problemOut : ~ProblemRecordPort;
        port fragmentOut : ~FragmentSinkPort;
    }
    part def BehaviorWriter {
        port behaviorIn : ~BehaviorModelPort;
        port problemOut : ~ProblemRecordPort;
        port fragmentOut : ~FragmentSinkPort;
    }
    // N-3: the boundary ports are bound to the ports of the children that realize them (IF-008 stays inside).
    part def Writer {
        port structureIn : ~StructureModelPort;
        port requirementIn : ~RequirementModelPort;
        port behaviorIn : ~BehaviorModelPort;
        port problemOut : ~ProblemRecordPort;
        port textOut : SysMLTextPort;
        part structureWriter : StructureWriter;
        part requirementWriter : RequirementWriter;
        part behaviorWriter : BehaviorWriter;
        bind structureIn = structureWriter.structureIn;
        bind requirementIn = requirementWriter.requirementIn;
        bind behaviorIn = behaviorWriter.behaviorIn;
        bind problemOut = structureWriter.problemOut;
        bind problemOut = requirementWriter.problemOut;
        bind problemOut = behaviorWriter.problemOut;
        bind textOut = structureWriter.textOut;
        connect structureWriter.fragmentSink to requirementWriter.fragmentOut;
        connect structureWriter.fragmentSink to behaviorWriter.fragmentOut;
    }

    // N-4: diagnostics.py
    part def Diagnostics {
        port problemIn : ProblemRecordPort;
    }
    // N-5: refcheck/ (runs the OMG pilot implementation)
    part def ReferenceCheck {
        port textIn : ~SysMLTextPort;
        port reportOut : CheckReportPort;
    }
    // N-6: container and venv recipes, ./dev
    part def DevEnvironment { doc /* container and venv recipes, ./dev (N-6) */ }

    // N-0: the system; translate.py joins reader and writer. The connections sit here, in the closest
    // common parent of the two nodes; IF-001 (author) and IF-003 (agent), IF-005 (author) also leave the system.
    part def SnakeOILSystem {
        part languageLibrary : LanguageLibrary;
        part reader : Reader;
        part writer : Writer;
        part diagnostics : Diagnostics;
        part referenceCheck : ReferenceCheck;
        part devEnvironment : DevEnvironment;

        connect languageLibrary.modelVocabulary to reader.vocabularyIn;
        connect reader.structureOut to writer.structureIn;
        connect reader.requirementOut to writer.requirementIn;
        connect reader.behaviorOut to writer.behaviorIn;
        connect writer.textOut to referenceCheck.textIn;
        connect diagnostics.problemIn to reader.problemOut;
        connect diagnostics.problemIn to writer.problemOut;
    }

    part system : SnakeOILSystem;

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
    requirement reqDgn006 : Spec_snakeoil::requirements::ReqDgn006;
    satisfy reqDgn006 by system.diagnostics;
    requirement reqDgn007 : Spec_snakeoil::requirements::ReqDgn007;
    satisfy reqDgn007 by system.diagnostics;
    requirement reqRep001 : Spec_snakeoil::requirements::ReqRep001;
    satisfy reqRep001 by system.writer;
    requirement reqRep002 : Spec_snakeoil::requirements::ReqRep002;
    satisfy reqRep002 by system;
    requirement reqRep003 : Spec_snakeoil::requirements::ReqRep003;
    satisfy reqRep003 by system.devEnvironment;
    requirement reqRep004 : Spec_snakeoil::requirements::ReqRep004;
    satisfy reqRep004 by system.devEnvironment;
    requirement reqRep005 : Spec_snakeoil::requirements::ReqRep005;
    satisfy reqRep005 by system;
    requirement reqRep006 : Spec_snakeoil::requirements::ReqRep006;
    satisfy reqRep006 by system;
    requirement reqRep007 : Spec_snakeoil::requirements::ReqRep007;
    satisfy reqRep007 by system;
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
    requirement reqChk012Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk012;
    satisfy reqChk012Node by system.referenceCheck;
    requirement reqChk013Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk013;
    satisfy reqChk013Node by system.referenceCheck;
    requirement reqChk014Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk014;
    satisfy reqChk014Node by system.referenceCheck;
    requirement reqChk015Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk015;
    satisfy reqChk015Node by system.referenceCheck;
    requirement reqChk017Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk017;
    satisfy reqChk017Node by system.referenceCheck;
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
    requirement reqEnv009Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv009;
    satisfy reqEnv009Node by system.devEnvironment;
    requirement reqEnv010Node : Spec_snakeoil_nodes_N_6_dev_environment::requirements::ReqEnv010;
    satisfy reqEnv010Node by system.devEnvironment;

    // slice 2: language library, diagnostics, reader and writer
    requirement reqLib001Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib001;
    satisfy reqLib001Node by system.languageLibrary;
    requirement reqLib002Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib002;
    satisfy reqLib002Node by system.languageLibrary;
    requirement reqLib003Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib003;
    satisfy reqLib003Node by system.languageLibrary;
    requirement reqLib004Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib004;
    satisfy reqLib004Node by system.languageLibrary;
    requirement reqLib005Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib005;
    satisfy reqLib005Node by system.languageLibrary;
    requirement reqLib006Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib006;
    satisfy reqLib006Node by system.languageLibrary;
    requirement reqLib007Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib007;
    satisfy reqLib007Node by system.languageLibrary;
    requirement reqLib008Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib008;
    satisfy reqLib008Node by system.languageLibrary;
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
    requirement reqTrn004 : Spec_snakeoil::requirements::ReqTrn004;
    satisfy reqTrn004 by system;
    requirement reqTrn005 : Spec_snakeoil::requirements::ReqTrn005;
    satisfy reqTrn005 by system;
    requirement reqTrn006 : Spec_snakeoil::requirements::ReqTrn006;
    satisfy reqTrn006 by system;
    requirement reqTrn007 : Spec_snakeoil::requirements::ReqTrn007;
    satisfy reqTrn007 by system;
    requirement reqTrn008 : Spec_snakeoil::requirements::ReqTrn008;
    satisfy reqTrn008 by system;

    // interface requirements IF-001, 003, 005, 007, 008 (A-23)
    requirement if001 : Spec_snakeoil_nodes_N_1_language_lib::requirements::If001;
    satisfy if001 by system.languageLibrary;
    requirement if003 : Spec_snakeoil_nodes_N_3_writer::requirements::If003;
    satisfy if003 by system.writer;
    requirement if005 : Spec_snakeoil_nodes_N_5_reference_check::requirements::If005;
    satisfy if005 by system.referenceCheck;
    requirement if007 : Spec_snakeoil_nodes_N_2_reader::requirements::If007;
    satisfy if007 by system.reader;
    requirement if008 : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::If008;
    satisfy if008 by system.writer.structureWriter;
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
    requirement reqSyn012 : Spec_snakeoil::requirements::ReqSyn012;
    satisfy reqSyn012 by system.reader.structureReader;
    requirement reqSyn013 : Spec_snakeoil::requirements::ReqSyn013;
    satisfy reqSyn013 by system.reader.structureReader;
    requirement reqSyn014 : Spec_snakeoil::requirements::ReqSyn014;
    satisfy reqSyn014 by system.reader.structureReader;
    requirement reqSyn015 : Spec_snakeoil::requirements::ReqSyn015;
    satisfy reqSyn015 by system.reader.structureReader;
    requirement reqSyn016 : Spec_snakeoil::requirements::ReqSyn016;
    satisfy reqSyn016 by system.reader.structureReader;
    requirement reqSyn017 : Spec_snakeoil::requirements::ReqSyn017;
    satisfy reqSyn017 by system.reader.structureReader;
    requirement reqSyn018 : Spec_snakeoil::requirements::ReqSyn018;
    satisfy reqSyn018 by system.reader.structureReader;
    requirement reqSyn019 : Spec_snakeoil::requirements::ReqSyn019;
    satisfy reqSyn019 by system.reader.structureReader;
    requirement reqSyn020 : Spec_snakeoil::requirements::ReqSyn020;
    satisfy reqSyn020 by system.reader.structureReader;
    requirement reqSyn021 : Spec_snakeoil::requirements::ReqSyn021;
    satisfy reqSyn021 by system.reader.structureReader;
    requirement reqSyn022 : Spec_snakeoil::requirements::ReqSyn022;
    satisfy reqSyn022 by system.reader.structureReader;
    requirement reqStr011 : Spec_snakeoil::requirements::ReqStr011;
    satisfy reqStr011 by system.writer.structureWriter;
    requirement reqStr012 : Spec_snakeoil::requirements::ReqStr012;
    satisfy reqStr012 by system.writer.structureWriter;
    requirement reqStr013 : Spec_snakeoil::requirements::ReqStr013;
    satisfy reqStr013 by system.writer.structureWriter;
    requirement reqStr014 : Spec_snakeoil::requirements::ReqStr014;
    satisfy reqStr014 by system.writer.structureWriter;
    requirement reqStr015 : Spec_snakeoil::requirements::ReqStr015;
    satisfy reqStr015 by system.writer.structureWriter;
    requirement reqStr016 : Spec_snakeoil::requirements::ReqStr016;
    satisfy reqStr016 by system.writer.structureWriter;
    requirement reqStr017 : Spec_snakeoil::requirements::ReqStr017;
    satisfy reqStr017 by system.writer.structureWriter;
    requirement reqStr018 : Spec_snakeoil::requirements::ReqStr018;
    satisfy reqStr018 by system.writer.structureWriter;
    requirement reqStr019 : Spec_snakeoil::requirements::ReqStr019;
    satisfy reqStr019 by system.writer.structureWriter;
    requirement reqStr020 : Spec_snakeoil::requirements::ReqStr020;
    satisfy reqStr020 by system.writer.structureWriter;
    requirement reqLib013Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib013;
    satisfy reqLib013Node by system.languageLibrary;
    requirement reqLib014Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib014;
    satisfy reqLib014Node by system.languageLibrary;
    requirement reqLib015Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib015;
    satisfy reqLib015Node by system.languageLibrary;
    requirement reqLib016Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib016;
    satisfy reqLib016Node by system.languageLibrary;
    requirement reqLib017Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib017;
    satisfy reqLib017Node by system.languageLibrary;
    requirement reqLib018Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib018;
    satisfy reqLib018Node by system.languageLibrary;
    requirement reqLib019Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib019;
    satisfy reqLib019Node by system.languageLibrary;
    requirement reqLib020Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib020;
    satisfy reqLib020Node by system.languageLibrary;
    requirement reqLib021Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib021;
    satisfy reqLib021Node by system.languageLibrary;
    requirement reqSrd014Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd014;
    satisfy reqSrd014Node by system.reader.structureReader;
    requirement reqSrd015Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd015;
    satisfy reqSrd015Node by system.reader.structureReader;
    requirement reqSrd016Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd016;
    satisfy reqSrd016Node by system.reader.structureReader;
    requirement reqSrd017Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd017;
    satisfy reqSrd017Node by system.reader.structureReader;
    requirement reqSrd018Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd018;
    satisfy reqSrd018Node by system.reader.structureReader;
    requirement reqSrd019Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd019;
    satisfy reqSrd019Node by system.reader.structureReader;
    requirement reqSrd020Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd020;
    satisfy reqSrd020Node by system.reader.structureReader;
    requirement reqSrd021Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd021;
    satisfy reqSrd021Node by system.reader.structureReader;
    requirement reqSrd022Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd022;
    satisfy reqSrd022Node by system.reader.structureReader;
    requirement reqSrd023Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd023;
    satisfy reqSrd023Node by system.reader.structureReader;
    requirement reqSrd024Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd024;
    satisfy reqSrd024Node by system.reader.structureReader;
    requirement reqSrd025Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd025;
    satisfy reqSrd025Node by system.reader.structureReader;
    requirement reqSrd026Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd026;
    satisfy reqSrd026Node by system.reader.structureReader;
    requirement reqSrd027Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd027;
    satisfy reqSrd027Node by system.reader.structureReader;
    requirement reqSrd028Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd028;
    satisfy reqSrd028Node by system.reader.structureReader;
    requirement reqSrd029Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd029;
    satisfy reqSrd029Node by system.reader.structureReader;
    requirement reqSrd030Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd030;
    satisfy reqSrd030Node by system.reader.structureReader;
    requirement reqSrd031Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd031;
    satisfy reqSrd031Node by system.reader.structureReader;
    requirement reqSrd032Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd032;
    satisfy reqSrd032Node by system.reader.structureReader;
    requirement reqSrd033Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd033;
    satisfy reqSrd033Node by system.reader.structureReader;
    requirement reqSrd034Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd034;
    satisfy reqSrd034Node by system.reader.structureReader;
    requirement reqSrd035Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd035;
    satisfy reqSrd035Node by system.reader.structureReader;
    requirement reqSrd036Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd036;
    satisfy reqSrd036Node by system.reader.structureReader;
    requirement reqSrd037Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd037;
    satisfy reqSrd037Node by system.reader.structureReader;
    requirement reqSrd038Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd038;
    satisfy reqSrd038Node by system.reader.structureReader;
    requirement reqSrd039Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd039;
    satisfy reqSrd039Node by system.reader.structureReader;
    requirement reqSrd040Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd040;
    satisfy reqSrd040Node by system.reader.structureReader;
    requirement reqSrd041Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd041;
    satisfy reqSrd041Node by system.reader.structureReader;
    requirement reqSwr016Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr016;
    satisfy reqSwr016Node by system.writer.structureWriter;
    requirement reqSwr017Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr017;
    satisfy reqSwr017Node by system.writer.structureWriter;
    requirement reqSwr018Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr018;
    satisfy reqSwr018Node by system.writer.structureWriter;
    requirement reqSwr019Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr019;
    satisfy reqSwr019Node by system.writer.structureWriter;
    requirement reqSwr020Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr020;
    satisfy reqSwr020Node by system.writer.structureWriter;
    requirement reqSwr021Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr021;
    satisfy reqSwr021Node by system.writer.structureWriter;
    requirement reqSwr022Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr022;
    satisfy reqSwr022Node by system.writer.structureWriter;
    requirement reqSwr023Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr023;
    satisfy reqSwr023Node by system.writer.structureWriter;
    requirement reqSwr024Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr024;
    satisfy reqSwr024Node by system.writer.structureWriter;
    requirement reqSwr025Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr025;
    satisfy reqSwr025Node by system.writer.structureWriter;
    requirement reqSwr026Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr026;
    satisfy reqSwr026Node by system.writer.structureWriter;
    requirement reqSwr027Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr027;
    satisfy reqSwr027Node by system.writer.structureWriter;
    requirement reqSwr028Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr028;
    satisfy reqSwr028Node by system.writer.structureWriter;
    requirement reqSwr029Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr029;
    satisfy reqSwr029Node by system.writer.structureWriter;
    requirement reqRdr011Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr011;
    satisfy reqRdr011Node by system.reader;
    requirement reqRdr012Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr012;
    satisfy reqRdr012Node by system.reader;
    requirement reqWrt006Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt006;
    satisfy reqWrt006Node by system.writer;
    requirement reqWrt007Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt007;
    satisfy reqWrt007Node by system.writer;

    // slice 6: state machines (Snake)
    requirement reqLib022Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib022;
    satisfy reqLib022Node by system.languageLibrary;
    requirement reqLib023Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib023;
    satisfy reqLib023Node by system.languageLibrary;
    requirement reqLib024Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib024;
    satisfy reqLib024Node by system.languageLibrary;
    requirement reqRdr013Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr013;
    satisfy reqRdr013Node by system.reader;
    requirement reqWrt008Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt008;
    satisfy reqWrt008Node by system.writer;
    requirement reqSrd047Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd047;
    satisfy reqSrd047Node by system.reader.behaviorReader;
    requirement reqSrd048Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd048;
    satisfy reqSrd048Node by system.reader.behaviorReader;
    requirement reqSrd049Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd049;
    satisfy reqSrd049Node by system.reader.behaviorReader;
    requirement reqSrd050Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd050;
    satisfy reqSrd050Node by system.reader.behaviorReader;
    requirement reqSrd051Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd051;
    satisfy reqSrd051Node by system.reader.behaviorReader;
    requirement reqSrd052Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd052;
    satisfy reqSrd052Node by system.reader.behaviorReader;
    requirement reqSrd053Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd053;
    satisfy reqSrd053Node by system.reader.behaviorReader;
    requirement reqSrd054Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd054;
    satisfy reqSrd054Node by system.reader.behaviorReader;
    requirement reqSrd055Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd055;
    satisfy reqSrd055Node by system.reader.behaviorReader;
    requirement reqSrd056Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd056;
    satisfy reqSrd056Node by system.reader.behaviorReader;
    requirement reqSwr030Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_3_behavior_writer::requirements::ReqSwr030;
    satisfy reqSwr030Node by system.writer.behaviorWriter;
    requirement reqSwr031Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_3_behavior_writer::requirements::ReqSwr031;
    satisfy reqSwr031Node by system.writer.behaviorWriter;
    requirement reqSwr032Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_3_behavior_writer::requirements::ReqSwr032;
    satisfy reqSwr032Node by system.writer.behaviorWriter;
    requirement reqSwr033Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_3_behavior_writer::requirements::ReqSwr033;
    satisfy reqSwr033Node by system.writer.behaviorWriter;
    requirement reqSwr034Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_3_behavior_writer::requirements::ReqSwr034;
    satisfy reqSwr034Node by system.writer.behaviorWriter;
    requirement reqSwr035Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_3_behavior_writer::requirements::ReqSwr035;
    satisfy reqSwr035Node by system.writer.behaviorWriter;
    requirement reqSrd057Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd057;
    satisfy reqSrd057Node by system.reader.behaviorReader;
    requirement reqSrd058Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd058;
    satisfy reqSrd058Node by system.reader.behaviorReader;
    requirement reqSrd112Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd112;
    satisfy reqSrd112Node by system.reader.behaviorReader;
    requirement reqSrd113Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd113;
    satisfy reqSrd113Node by system.reader.behaviorReader;
    requirement reqSrd114Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd114;
    satisfy reqSrd114Node by system.reader.behaviorReader;
    requirement reqSrd115Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd115;
    satisfy reqSrd115Node by system.reader.behaviorReader;
    requirement reqSrd116Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd116;
    satisfy reqSrd116Node by system.reader.behaviorReader;
    requirement reqSrd117Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd117;
    satisfy reqSrd117Node by system.reader.behaviorReader;
    requirement reqSrd122Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd122;
    satisfy reqSrd122Node by system.reader.behaviorReader;
    requirement reqSrd123Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd123;
    satisfy reqSrd123Node by system.reader.behaviorReader;
    requirement reqSrd124Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd124;
    satisfy reqSrd124Node by system.reader.behaviorReader;
    requirement reqSrd125Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd125;
    satisfy reqSrd125Node by system.reader.behaviorReader;
    requirement reqSrd118Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_3_behavior_reader::requirements::ReqSrd118;
    satisfy reqSrd118Node by system.reader.behaviorReader;
    requirement reqSwr036Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_3_behavior_writer::requirements::ReqSwr036;
    satisfy reqSwr036Node by system.writer.behaviorWriter;

    // slice 7: corpus structure forms (REQ-SYN-023..029, REQ-STR-021..027, REQ-REF-007, node level)
    requirement reqSyn023 : Spec_snakeoil::requirements::ReqSyn023;
    satisfy reqSyn023 by system.reader.structureReader;
    requirement reqSyn024 : Spec_snakeoil::requirements::ReqSyn024;
    satisfy reqSyn024 by system.reader.structureReader;
    requirement reqSyn025 : Spec_snakeoil::requirements::ReqSyn025;
    satisfy reqSyn025 by system.reader.structureReader;
    requirement reqSyn026 : Spec_snakeoil::requirements::ReqSyn026;
    satisfy reqSyn026 by system.reader.structureReader;
    requirement reqSyn027 : Spec_snakeoil::requirements::ReqSyn027;
    satisfy reqSyn027 by system.reader.structureReader;
    requirement reqSyn028 : Spec_snakeoil::requirements::ReqSyn028;
    satisfy reqSyn028 by system.reader.structureReader;
    requirement reqSyn029 : Spec_snakeoil::requirements::ReqSyn029;
    satisfy reqSyn029 by system.reader.structureReader;
    requirement reqStr021 : Spec_snakeoil::requirements::ReqStr021;
    satisfy reqStr021 by system.writer.structureWriter;
    requirement reqStr022 : Spec_snakeoil::requirements::ReqStr022;
    satisfy reqStr022 by system.writer.structureWriter;
    requirement reqStr023 : Spec_snakeoil::requirements::ReqStr023;
    satisfy reqStr023 by system.writer.structureWriter;
    requirement reqStr024 : Spec_snakeoil::requirements::ReqStr024;
    satisfy reqStr024 by system.writer.structureWriter;
    requirement reqStr025 : Spec_snakeoil::requirements::ReqStr025;
    satisfy reqStr025 by system.writer.structureWriter;
    requirement reqStr026 : Spec_snakeoil::requirements::ReqStr026;
    satisfy reqStr026 by system.writer.structureWriter;
    requirement reqStr027 : Spec_snakeoil::requirements::ReqStr027;
    satisfy reqStr027 by system.writer.structureWriter;
    requirement reqRef007 : Spec_snakeoil::requirements::ReqRef007;
    satisfy reqRef007 by system.referenceCheck;
    requirement reqLib025Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib025;
    satisfy reqLib025Node by system.languageLibrary;
    requirement reqLib026Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib026;
    satisfy reqLib026Node by system.languageLibrary;
    requirement reqLib027Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib027;
    satisfy reqLib027Node by system.languageLibrary;
    requirement reqLib028Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib028;
    satisfy reqLib028Node by system.languageLibrary;
    requirement reqLib029Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib029;
    satisfy reqLib029Node by system.languageLibrary;
    requirement reqRdr014Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr014;
    satisfy reqRdr014Node by system.reader;
    requirement reqWrt009Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt009;
    satisfy reqWrt009Node by system.writer;
    requirement reqSrd059Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd059;
    satisfy reqSrd059Node by system.reader.structureReader;
    requirement reqSrd060Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd060;
    satisfy reqSrd060Node by system.reader.structureReader;
    requirement reqSrd061Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd061;
    satisfy reqSrd061Node by system.reader.structureReader;
    requirement reqSrd062Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd062;
    satisfy reqSrd062Node by system.reader.structureReader;
    requirement reqSrd063Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd063;
    satisfy reqSrd063Node by system.reader.structureReader;
    requirement reqSrd064Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd064;
    satisfy reqSrd064Node by system.reader.structureReader;
    requirement reqSrd065Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd065;
    satisfy reqSrd065Node by system.reader.structureReader;
    requirement reqSrd066Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd066;
    satisfy reqSrd066Node by system.reader.structureReader;
    requirement reqSrd067Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd067;
    satisfy reqSrd067Node by system.reader.structureReader;
    requirement reqSrd068Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd068;
    satisfy reqSrd068Node by system.reader.structureReader;
    requirement reqSrd069Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd069;
    satisfy reqSrd069Node by system.reader.structureReader;
    requirement reqSrd070Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd070;
    satisfy reqSrd070Node by system.reader.structureReader;
    requirement reqSwr037Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr037;
    satisfy reqSwr037Node by system.writer.structureWriter;
    requirement reqSwr038Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr038;
    satisfy reqSwr038Node by system.writer.structureWriter;
    requirement reqSwr039Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr039;
    satisfy reqSwr039Node by system.writer.structureWriter;
    requirement reqSwr040Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr040;
    satisfy reqSwr040Node by system.writer.structureWriter;
    requirement reqSwr041Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr041;
    satisfy reqSwr041Node by system.writer.structureWriter;
    requirement reqSwr042Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr042;
    satisfy reqSwr042Node by system.writer.structureWriter;
    requirement reqSwr043Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr043;
    satisfy reqSwr043Node by system.writer.structureWriter;

    // slice 8: corpus package forms (REQ-SYN-030..037, REQ-STR-028..034, REQ-REF-008, node level)
    requirement reqSyn030 : Spec_snakeoil::requirements::ReqSyn030;
    satisfy reqSyn030 by system.reader.structureReader;
    requirement reqSyn031 : Spec_snakeoil::requirements::ReqSyn031;
    satisfy reqSyn031 by system.reader.structureReader;
    requirement reqSyn032 : Spec_snakeoil::requirements::ReqSyn032;
    satisfy reqSyn032 by system.reader.structureReader;
    requirement reqSyn033 : Spec_snakeoil::requirements::ReqSyn033;
    satisfy reqSyn033 by system.reader.structureReader;
    requirement reqSyn034 : Spec_snakeoil::requirements::ReqSyn034;
    satisfy reqSyn034 by system.reader.structureReader;
    requirement reqSyn035 : Spec_snakeoil::requirements::ReqSyn035;
    satisfy reqSyn035 by system.reader.structureReader;
    requirement reqSyn036 : Spec_snakeoil::requirements::ReqSyn036;
    satisfy reqSyn036 by system.reader.structureReader;
    requirement reqSyn037 : Spec_snakeoil::requirements::ReqSyn037;
    satisfy reqSyn037 by system.reader.structureReader;
    requirement reqStr028 : Spec_snakeoil::requirements::ReqStr028;
    satisfy reqStr028 by system.writer.structureWriter;
    requirement reqStr029 : Spec_snakeoil::requirements::ReqStr029;
    satisfy reqStr029 by system.writer.structureWriter;
    requirement reqStr030 : Spec_snakeoil::requirements::ReqStr030;
    satisfy reqStr030 by system.writer.structureWriter;
    requirement reqStr031 : Spec_snakeoil::requirements::ReqStr031;
    satisfy reqStr031 by system.writer.structureWriter;
    requirement reqStr032 : Spec_snakeoil::requirements::ReqStr032;
    satisfy reqStr032 by system.writer.structureWriter;
    requirement reqStr033 : Spec_snakeoil::requirements::ReqStr033;
    satisfy reqStr033 by system.writer.structureWriter;
    requirement reqStr034 : Spec_snakeoil::requirements::ReqStr034;
    satisfy reqStr034 by system.writer.structureWriter;
    requirement reqRef008 : Spec_snakeoil::requirements::ReqRef008;
    satisfy reqRef008 by system.referenceCheck;
    requirement reqLib030Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib030;
    satisfy reqLib030Node by system.languageLibrary;
    requirement reqLib031Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib031;
    satisfy reqLib031Node by system.languageLibrary;
    requirement reqLib032Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib032;
    satisfy reqLib032Node by system.languageLibrary;
    requirement reqLib033Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib033;
    satisfy reqLib033Node by system.languageLibrary;
    requirement reqRdr015Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr015;
    satisfy reqRdr015Node by system.reader;
    requirement reqWrt010Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt010;
    satisfy reqWrt010Node by system.writer;
    requirement reqSrd071Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd071;
    satisfy reqSrd071Node by system.reader.structureReader;
    requirement reqSrd072Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd072;
    satisfy reqSrd072Node by system.reader.structureReader;
    requirement reqSrd073Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd073;
    satisfy reqSrd073Node by system.reader.structureReader;
    requirement reqSrd074Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd074;
    satisfy reqSrd074Node by system.reader.structureReader;
    requirement reqSrd075Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd075;
    satisfy reqSrd075Node by system.reader.structureReader;
    requirement reqSrd076Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd076;
    satisfy reqSrd076Node by system.reader.structureReader;
    requirement reqSrd077Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd077;
    satisfy reqSrd077Node by system.reader.structureReader;
    requirement reqSrd078Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd078;
    satisfy reqSrd078Node by system.reader.structureReader;
    requirement reqSrd079Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd079;
    satisfy reqSrd079Node by system.reader.structureReader;
    requirement reqSrd080Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd080;
    satisfy reqSrd080Node by system.reader.structureReader;
    requirement reqSrd081Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd081;
    satisfy reqSrd081Node by system.reader.structureReader;
    requirement reqSrd082Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd082;
    satisfy reqSrd082Node by system.reader.structureReader;
    requirement reqSrd083Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd083;
    satisfy reqSrd083Node by system.reader.structureReader;
    requirement reqSrd084Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd084;
    satisfy reqSrd084Node by system.reader.structureReader;
    requirement reqSrd085Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd085;
    satisfy reqSrd085Node by system.reader.structureReader;
    requirement reqSrd086Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd086;
    satisfy reqSrd086Node by system.reader.structureReader;
    requirement reqSrd087Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd087;
    satisfy reqSrd087Node by system.reader.structureReader;
    requirement reqSrd088Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd088;
    satisfy reqSrd088Node by system.reader.structureReader;
    requirement reqSrd089Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd089;
    satisfy reqSrd089Node by system.reader.structureReader;
    requirement reqSrd090Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd090;
    satisfy reqSrd090Node by system.reader.structureReader;
    requirement reqSrd091Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd091;
    satisfy reqSrd091Node by system.reader.structureReader;
    requirement reqSrd092Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd092;
    satisfy reqSrd092Node by system.reader.structureReader;
    requirement reqSrd093Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd093;
    satisfy reqSrd093Node by system.reader.structureReader;
    requirement reqSrd094Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd094;
    satisfy reqSrd094Node by system.reader.structureReader;
    requirement reqSwr044Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr044;
    satisfy reqSwr044Node by system.writer.structureWriter;
    requirement reqSwr045Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr045;
    satisfy reqSwr045Node by system.writer.structureWriter;
    requirement reqSwr046Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr046;
    satisfy reqSwr046Node by system.writer.structureWriter;
    requirement reqSwr047Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr047;
    satisfy reqSwr047Node by system.writer.structureWriter;
    requirement reqSwr048Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr048;
    satisfy reqSwr048Node by system.writer.structureWriter;
    requirement reqSwr049Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr049;
    satisfy reqSwr049Node by system.writer.structureWriter;
    requirement reqSwr050Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr050;
    satisfy reqSwr050Node by system.writer.structureWriter;
    requirement reqSwr051Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr051;
    satisfy reqSwr051Node by system.writer.structureWriter;
    requirement reqSwr052Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr052;
    satisfy reqSwr052Node by system.writer.structureWriter;
    requirement reqSwr053Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr053;
    satisfy reqSwr053Node by system.writer.structureWriter;
    requirement reqSwr054Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr054;
    satisfy reqSwr054Node by system.writer.structureWriter;
    requirement reqSyn038 : Spec_snakeoil::requirements::ReqSyn038;
    satisfy reqSyn038 by system.reader.structureReader;
    requirement reqSyn039 : Spec_snakeoil::requirements::ReqSyn039;
    satisfy reqSyn039 by system.reader.structureReader;
    requirement reqSyn040 : Spec_snakeoil::requirements::ReqSyn040;
    satisfy reqSyn040 by system.reader.structureReader;
    requirement reqSyn041 : Spec_snakeoil::requirements::ReqSyn041;
    satisfy reqSyn041 by system.reader.structureReader;
    requirement reqSyn042 : Spec_snakeoil::requirements::ReqSyn042;
    satisfy reqSyn042 by system.reader.structureReader;
    requirement reqStr035 : Spec_snakeoil::requirements::ReqStr035;
    satisfy reqStr035 by system.writer.structureWriter;
    requirement reqStr036 : Spec_snakeoil::requirements::ReqStr036;
    satisfy reqStr036 by system.writer.structureWriter;
    requirement reqStr037 : Spec_snakeoil::requirements::ReqStr037;
    satisfy reqStr037 by system.writer.structureWriter;
    requirement reqStr038 : Spec_snakeoil::requirements::ReqStr038;
    satisfy reqStr038 by system.writer.structureWriter;
    requirement reqStr039 : Spec_snakeoil::requirements::ReqStr039;
    satisfy reqStr039 by system.writer.structureWriter;
    requirement reqStr040 : Spec_snakeoil::requirements::ReqStr040;
    satisfy reqStr040 by system.writer.structureWriter;
    requirement reqStr041 : Spec_snakeoil::requirements::ReqStr041;
    satisfy reqStr041 by system.writer.structureWriter;
    requirement reqStr042 : Spec_snakeoil::requirements::ReqStr042;
    satisfy reqStr042 by system.writer.structureWriter;
    requirement reqStr043 : Spec_snakeoil::requirements::ReqStr043;
    satisfy reqStr043 by system.writer.structureWriter;
    requirement reqRef009 : Spec_snakeoil::requirements::ReqRef009;
    satisfy reqRef009 by system.referenceCheck;
    requirement reqRef010 : Spec_snakeoil::requirements::ReqRef010;
    satisfy reqRef010 by system.referenceCheck;
    requirement reqRef011 : Spec_snakeoil::requirements::ReqRef011;
    satisfy reqRef011 by system.referenceCheck;
    requirement reqRef012 : Spec_snakeoil::requirements::ReqRef012;
    satisfy reqRef012 by system.referenceCheck;
    requirement reqRef013 : Spec_snakeoil::requirements::ReqRef013;
    satisfy reqRef013 by system.referenceCheck;
    requirement reqRef014 : Spec_snakeoil::requirements::ReqRef014;
    satisfy reqRef014 by system.referenceCheck;
    requirement reqRef015 : Spec_snakeoil::requirements::ReqRef015;
    satisfy reqRef015 by system.referenceCheck;
    requirement reqRef016 : Spec_snakeoil::requirements::ReqRef016;
    satisfy reqRef016 by system.referenceCheck;
    requirement reqLib034Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib034;
    satisfy reqLib034Node by system.languageLibrary;
    requirement reqLib035Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib035;
    satisfy reqLib035Node by system.languageLibrary;
    requirement reqRdr016Node : Spec_snakeoil_nodes_N_2_reader::requirements::ReqRdr016;
    satisfy reqRdr016Node by system.reader;
    requirement reqWrt011Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt011;
    satisfy reqWrt011Node by system.writer;
    requirement reqWrt012Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt012;
    satisfy reqWrt012Node by system.writer;
    requirement reqWrt013Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt013;
    satisfy reqWrt013Node by system.writer;
    requirement reqWrt014Node : Spec_snakeoil_nodes_N_3_writer::requirements::ReqWrt014;
    satisfy reqWrt014Node by system.writer;
    requirement reqSrd095Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd095;
    satisfy reqSrd095Node by system.reader.structureReader;
    requirement reqSrd096Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd096;
    satisfy reqSrd096Node by system.reader.structureReader;
    requirement reqSrd097Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd097;
    satisfy reqSrd097Node by system.reader.structureReader;
    requirement reqSrd098Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd098;
    satisfy reqSrd098Node by system.reader.structureReader;
    requirement reqSrd099Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd099;
    satisfy reqSrd099Node by system.reader.structureReader;
    requirement reqSrd100Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd100;
    satisfy reqSrd100Node by system.reader.structureReader;
    requirement reqSrd101Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd101;
    satisfy reqSrd101Node by system.reader.structureReader;
    requirement reqSrd102Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd102;
    satisfy reqSrd102Node by system.reader.structureReader;
    requirement reqSrd103Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd103;
    satisfy reqSrd103Node by system.reader.structureReader;
    requirement reqSrd104Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd104;
    satisfy reqSrd104Node by system.reader.structureReader;
    requirement reqSrd105Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd105;
    satisfy reqSrd105Node by system.reader.structureReader;
    requirement reqSrd106Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd106;
    satisfy reqSrd106Node by system.reader.structureReader;
    requirement reqSrd126Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd126;
    satisfy reqSrd126Node by system.reader.structureReader;
    requirement reqSrd127Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd127;
    satisfy reqSrd127Node by system.reader.structureReader;
    requirement reqSrd107Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd107;
    satisfy reqSrd107Node by system.reader.structureReader;
    requirement reqSrd108Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd108;
    satisfy reqSrd108Node by system.reader.structureReader;
    requirement reqSrd109Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd109;
    satisfy reqSrd109Node by system.reader.structureReader;
    requirement reqSrd110Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd110;
    satisfy reqSrd110Node by system.reader.structureReader;
    requirement reqSrd111Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd111;
    satisfy reqSrd111Node by system.reader.structureReader;
    requirement reqSrd119Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd119;
    satisfy reqSrd119Node by system.reader.structureReader;
    requirement reqSrd120Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd120;
    satisfy reqSrd120Node by system.reader.structureReader;
    requirement reqSrd121Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd121;
    satisfy reqSrd121Node by system.reader.structureReader;
    requirement reqSwr055Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr055;
    satisfy reqSwr055Node by system.writer.structureWriter;
    requirement reqSwr056Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr056;
    satisfy reqSwr056Node by system.writer.structureWriter;
    requirement reqSwr057Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr057;
    satisfy reqSwr057Node by system.writer.structureWriter;
    requirement reqSwr058Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr058;
    satisfy reqSwr058Node by system.writer.structureWriter;
    requirement reqSwr059Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr059;
    satisfy reqSwr059Node by system.writer.structureWriter;
    requirement reqSwr060Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr060;
    satisfy reqSwr060Node by system.writer.structureWriter;
    requirement reqSwr061Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr061;
    satisfy reqSwr061Node by system.writer.structureWriter;
    requirement reqSwr062Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr062;
    satisfy reqSwr062Node by system.writer.structureWriter;
    requirement reqSwr063Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr063;
    satisfy reqSwr063Node by system.writer.structureWriter;
    requirement reqSwr064Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr064;
    satisfy reqSwr064Node by system.writer.structureWriter;
    requirement reqSwr065Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr065;
    satisfy reqSwr065Node by system.writer.structureWriter;
    requirement reqSwr066Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr066;
    satisfy reqSwr066Node by system.writer.structureWriter;
    requirement reqSwr067Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr067;
    satisfy reqSwr067Node by system.writer.structureWriter;
    // G-CONNECT.VALUE (Plan, 2026-12-25)
    requirement reqSyn065 : Spec_snakeoil::requirements::ReqSyn065;
    satisfy reqSyn065 by system.reader.structureReader;
    requirement reqSyn066 : Spec_snakeoil::requirements::ReqSyn066;
    satisfy reqSyn066 by system.reader.structureReader;
    requirement reqSyn067 : Spec_snakeoil::requirements::ReqSyn067;
    satisfy reqSyn067 by system.reader.structureReader;
    requirement reqSyn068 : Spec_snakeoil::requirements::ReqSyn068;
    satisfy reqSyn068 by system.reader.structureReader;
    requirement reqSyn069 : Spec_snakeoil::requirements::ReqSyn069;
    satisfy reqSyn069 by system.reader.structureReader;
    requirement reqSyn070 : Spec_snakeoil::requirements::ReqSyn070;
    satisfy reqSyn070 by system.reader.structureReader;
    requirement reqSyn071 : Spec_snakeoil::requirements::ReqSyn071;
    satisfy reqSyn071 by system.reader.structureReader;
    requirement reqSyn072 : Spec_snakeoil::requirements::ReqSyn072;
    satisfy reqSyn072 by system.reader.structureReader;
    requirement reqSyn073 : Spec_snakeoil::requirements::ReqSyn073;
    satisfy reqSyn073 by system.languageLibrary;
    requirement reqSyn074 : Spec_snakeoil::requirements::ReqSyn074;
    satisfy reqSyn074 by system.languageLibrary;
    requirement reqStr044 : Spec_snakeoil::requirements::ReqStr044;
    satisfy reqStr044 by system.writer.structureWriter;
    requirement reqStr045 : Spec_snakeoil::requirements::ReqStr045;
    satisfy reqStr045 by system.writer.structureWriter;
    requirement reqStr046 : Spec_snakeoil::requirements::ReqStr046;
    satisfy reqStr046 by system.writer.structureWriter;
    requirement reqDgn031 : Spec_snakeoil::requirements::ReqDgn031;
    satisfy reqDgn031 by system.reader.structureReader;
    requirement reqDgn032 : Spec_snakeoil::requirements::ReqDgn032;
    satisfy reqDgn032 by system.reader.structureReader;
    requirement reqDgn033 : Spec_snakeoil::requirements::ReqDgn033;
    satisfy reqDgn033 by system.reader.structureReader;
    requirement reqDgn034 : Spec_snakeoil::requirements::ReqDgn034;
    satisfy reqDgn034 by system.reader.structureReader;
    requirement reqDgn035 : Spec_snakeoil::requirements::ReqDgn035;
    satisfy reqDgn035 by system.reader.structureReader;
    requirement reqDgn036 : Spec_snakeoil::requirements::ReqDgn036;
    satisfy reqDgn036 by system.reader.structureReader;
    requirement reqDgn037 : Spec_snakeoil::requirements::ReqDgn037;
    satisfy reqDgn037 by system.reader.structureReader;
    requirement reqDgn038 : Spec_snakeoil::requirements::ReqDgn038;
    satisfy reqDgn038 by system.reader.structureReader;
    requirement reqDgn039 : Spec_snakeoil::requirements::ReqDgn039;
    satisfy reqDgn039 by system.reader.structureReader;
    requirement reqDgn040 : Spec_snakeoil::requirements::ReqDgn040;
    satisfy reqDgn040 by system.reader.structureReader;
    requirement reqDgn042 : Spec_snakeoil::requirements::ReqDgn042;
    satisfy reqDgn042 by system.reader.structureReader;
    requirement reqDgn043 : Spec_snakeoil::requirements::ReqDgn043;
    satisfy reqDgn043 by system.reader.structureReader;
    requirement reqDgn044 : Spec_snakeoil::requirements::ReqDgn044;
    satisfy reqDgn044 by system.reader.structureReader;
    requirement reqLib041Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib041;
    satisfy reqLib041Node by system.languageLibrary;
    requirement reqLib042Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib042;
    satisfy reqLib042Node by system.languageLibrary;
    requirement reqSrd131Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd131;
    satisfy reqSrd131Node by system.reader.structureReader;
    requirement reqSrd132Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd132;
    satisfy reqSrd132Node by system.reader.structureReader;
    requirement reqSrd133Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd133;
    satisfy reqSrd133Node by system.reader.structureReader;
    requirement reqSrd134Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_1_structure_reader::requirements::ReqSrd134;
    satisfy reqSrd134Node by system.reader.structureReader;
    requirement reqSwr068Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr068;
    satisfy reqSwr068Node by system.writer.structureWriter;
    requirement reqSwr069Node : Spec_snakeoil_nodes_N_3_writer_nodes_N_3_1_structure_writer::requirements::ReqSwr069;
    satisfy reqSwr069Node by system.writer.structureWriter;

    // slice 3: requirements translation
    requirement reqLib009Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib009;
    satisfy reqLib009Node by system.languageLibrary;
    requirement reqLib010Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib010;
    satisfy reqLib010Node by system.languageLibrary;
    requirement reqLib011Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib011;
    satisfy reqLib011Node by system.languageLibrary;
    requirement reqLib012Node : Spec_snakeoil_nodes_N_1_language_lib::requirements::ReqLib012;
    satisfy reqLib012Node by system.languageLibrary;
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
    requirement reqRqr030Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr030;
    satisfy reqRqr030Node by system.reader.requirementReader;
    requirement reqRqr031Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr031;
    satisfy reqRqr031Node by system.reader.requirementReader;
    requirement reqRqr032Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr032;
    satisfy reqRqr032Node by system.reader.requirementReader;
    requirement reqRqr033Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr033;
    satisfy reqRqr033Node by system.reader.requirementReader;
    requirement reqRqr034Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr034;
    satisfy reqRqr034Node by system.reader.requirementReader;
    requirement reqRqr035Node : Spec_snakeoil_nodes_N_2_reader_nodes_N_2_2_requirement_reader::requirements::ReqRqr035;
    satisfy reqRqr035Node by system.reader.requirementReader;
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

// Overall architecture, technology free: approved by maldun on 2026-12-22,
// Model checking on 2026-12-24 (top-level-spec.md, 4.3).
package SnakeOILOverall {
    item def Model { doc /* what the author writes; may use Python */ }
    item def DataFile { doc /* data of the project a model is built from */ }
    item def PlainModel { doc /* a model with nothing left to run */ }
    item def ModelSet { doc /* the files of a model that belong together, in order, and what each offers */ }
    item def Words { doc /* the names a model is written with */ }
    item def Result { doc /* the SysML model */ }
    item def Problem { doc /* place in the model and what is wrong */ }
    item def Verdict { doc /* accepted or not, and why */ }
    item def UnderstoodModel { doc /* what the Core has understood of a model */ }
    item def Evidence { doc /* a proof for claims of a model; foreign code */ }
    item def Finding { doc /* one claim: holds or not, and what the answer rests on */ }
    item def Judgement { doc /* the answer of a prover for one claim */ }

    part def Vocabulary { out item words : Words; }
    part def Overlay {
        in item words : Words;
        in item sources : ModelSet;
        in item data : DataFile;
        in item refused : Problem;
        out item draft : PlainModel;
        out item plain : PlainModel;
        out item problems : Problem;
    }
    part def ModelFinding {
        in item files : Model;
        in item plainFiles : PlainModel;
        out item sources : ModelSet;
        out item plainSet : ModelSet;
        out item problems : Problem;
    }
    part def Core {
        in item words : Words;
        in item models : ModelSet;
        in item draft : PlainModel;
        out item understood : UnderstoodModel;
        out item result : Result;
        out item problems : Problem;
    }
    part def Messages {
        in item fromOverlay : Problem;
        in item fromFinding : Problem;
        in item fromCore : Problem;
        in item fromChecking : Problem;
        out item shown : Problem;
    }
    part def ReferenceCheck {
        in item result : Result;
        out item verdict : Verdict;
    }

    part def ModelChecking {
        in item model : UnderstoodModel;
        in item evidence : Evidence;
        in item judgement : Judgement;
        out item toJudge : Evidence;
        out item findings : Finding;
        out item problems : Problem;
    }
    part def Prover { in item toJudge : Evidence; out item judgement : Judgement; }

    part def SnakeOIL {
        part vocabulary : Vocabulary;
        part overlay : Overlay;
        part finding : ModelFinding;
        part core : Core;
        part messages : Messages;
        part referenceCheck : ReferenceCheck;
        part checking : ModelChecking;
        flow of UnderstoodModel from core.understood to checking.model;
        flow of Problem from checking.problems to messages.fromChecking;

        flow of Words from vocabulary.words to overlay.words;
        flow of Words from vocabulary.words to core.words;
        flow of ModelSet from finding.sources to overlay.sources;
        flow of PlainModel from overlay.draft to core.draft;
        flow of Problem from core.problems to overlay.refused;
        flow of PlainModel from overlay.plain to finding.plainFiles;
        flow of ModelSet from finding.plainSet to core.models;
        flow of Result from core.result to referenceCheck.result;
        flow of Problem from overlay.problems to messages.fromOverlay;
        flow of Problem from finding.problems to messages.fromFinding;
        flow of Problem from core.problems to messages.fromCore;
    }

    part def Author { out item evidence : Evidence; in item findings : Finding; out item model : Model; out item data : DataFile; in item problems : Problem; }
    part def CodingAgent { in item result : Result; }
    part context {
        part author : Author;
        part system : SnakeOIL;
        part codingAgent : CodingAgent;
        part prover : Prover;
        flow of Evidence from author.evidence to system.checking.evidence;
        flow of Evidence from system.checking.toJudge to prover.toJudge;
        flow of Judgement from prover.judgement to system.checking.judgement;
        flow of Finding from system.checking.findings to author.findings;
        flow of Model from author.model to system.finding.files;
        flow of DataFile from author.data to system.overlay.data;
        flow of Problem from system.messages.shown to author.problems;
        flow of Result from system.core.result to codingAgent.result;
    }
}
