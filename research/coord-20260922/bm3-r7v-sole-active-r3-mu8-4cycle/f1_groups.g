# F1/F2/AF on the 8 braid-orbit representatives from hurwitz_b.py (GAP).
Read("hurwitz_reps.g");
for r in reps do
  G := Group(r[4]); H := Stabilizer(G, 1);
  nc := NormalClosure(G, H);
  Print("orbit size ", r[1], " prod ", r[2], " pairs ", r[3], " |G|=", Size(G),
        " prim=", IsPrimitive(G, [1..8]), " F1(NC(Stab)=G)=", Size(nc) = Size(G),
        " nilpotent=", IsNilpotentGroup(G), " inA8=", IsSubset(AlternatingGroup(8), G), "\n");
od;
# independent raw count: transitive triples (a,g2,g3) of 4-cycles, a=(1,2,3,4)
C4 := AsList(ConjugacyClass(SymmetricGroup(8), (1,2,3,4)));;
cnt := 0;;
for g2 in C4 do for g3 in C4 do
  if IsTransitive(Group((1,2,3,4), g2, g3), [1..8]) then cnt := cnt + 1; fi;
od; od;
Print("transitive triples with g1=(1,2,3,4): ", cnt, "\n");
QUIT;
