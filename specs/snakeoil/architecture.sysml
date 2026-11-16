// Context view of SnakeOIL: one system part, actors, external systems, flows. No internals.
package SnakeOILContext {
    item def ModelSource;        // a model written in the Python-like language
    item def SysMLText;          // the translated model in SysML v2 textual notation
    item def CheckReport;        // findings of syntax and formal checks
    item def Diagnostics;        // messages about problems in the source

    part def Author;             // a Python programmer or a coding agent writing models
    part def CodingAgent;        // consumes the translated model to implement a program
    part def ReferenceValidator; // external: accepts or rejects SysML v2 text

    part def SnakeOILSystem {
        port source : ModelSource;
    }

    part context {
        part author : Author;
        part system : SnakeOILSystem;
        part agent : CodingAgent;
        part validator : ReferenceValidator;

        flow of ModelSource from author to system;
        flow of Diagnostics from system to author;
        flow of SysMLText from system to agent;
        flow of SysMLText from system to validator;
        flow of CheckReport from validator to system;
    }

    requirement def FR1 { doc /* Python-like source accepted by standard Python tooling */ }
    requirement def FR2 { doc /* Source translates to SysML v2 textual notation */ }
    requirement def FR3 { doc /* Requirements carry a formal part, prose marked unverifiable */ }
    satisfy requirement FR1 by context.system;
    satisfy requirement FR2 by context.system;
    satisfy requirement FR3 by context.system;
}
