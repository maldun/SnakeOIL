# Concept

## Motivation

- Make sysml v2 more accesible for Python programmers to make a dialect that compiles into sysml 2
- stay as close to Python as possible (best case full backwards compability)
- Enables Python IDEs and PEP8 code quality checking
- A language to directly write 
    - architecture
    - requirements (functional 5 non-functional)
    - behavior of the system
- Transformation should be bi-directional (Python (like) <-> Sysml V2)
- A model should be as well described that an agent directly implements the program 
- Enable as much self verification of the model as possible
    - Requirement consistency (e.g. Z3)
    - Statemachines/Behavior (TLA+, TLC)
    - Out of scope yet: Compile the interface into Rust and use formal theorem provers like verus to confirm correctness of the underlying program

## How should it work 
- A .pyoil is written
- Compiled into sysml2
- formally checked (as far as possible)
- The model is then given to a coding agent. 
    
## Verification

- Use OMGs public examples to check the compiler and the syntax correctness
- 3 Demo examples:
    - The snake video game
    - The compiler itself
    - a graphical app to sketch syml2
- The code of the examples is written by Anthropic Claude code in 3 different languages (proof that the methodology works)
    - Python
    - C
    - Rust
- the Resulting products should fulfill the same specification (Show that the specification is complete)
    
