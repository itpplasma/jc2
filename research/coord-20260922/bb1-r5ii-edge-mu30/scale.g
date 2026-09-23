n := 30;; e := 15;;
G := SymmetricGroup(n);;
g1 := PermList( Concatenation( [2..e], [1], [e+1..n] ) );; # one e-cycle, rest fixed
Print("cycle type check: ", CycleStructurePerm(g1), "\n");
cent := Centralizer(G, g1);;
csz := Size(ConjugacyClass(G, g1));;
Print("|class| = ", csz, "\n");
Print("|Centralizer(g1)| = ", Size(cent), "\n");
Print("lower bound on # orbit reps (class/|Cent|) = ", QuoInt(csz, Size(cent)), " remainder ", RemInt(csz,Size(cent)), "\n");
# compare mu=10 numbers for context
n2:=10;; e2:=5;;
g1b := PermList( Concatenation( [2..e2],[1],[e2+1..n2]) );;
Print("mu=10 |class| = ", Size(ConjugacyClass(SymmetricGroup(n2), g1b)), " |cent| = ", Size(Centralizer(SymmetricGroup(n2),g1b)), "\n");
QUIT;
