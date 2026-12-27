package top {
    private import ScalarValues::*;
    private import left::E;
    private import left::Mid;
    private import left::Root;
    private import right::B;

    part def X :> B {
        part eng : E redefines eng;
    }

    part def Y {
        part m : Mid;
    }
}
