# usage: gap -q -c 'S:=5; AS:=[..]; MU:=6; ECYC:=3;' cable_fast.g
# Direct enumeration: x1 -> fixed ECYC-cycle, x2..x4 -> conjugates; relations x_j = beta(x_j) (Artin rep);
# transitive; classes up to the centralizer of rho(x1) in S_MU. Different code path from calib.py/enum_reps.py.
Read("artin_oracle.g");
for a in AS do
  word := Concatenation(Concatenation(List([1..S], i -> [2,1,3,2])), List([1..AbsInt(a-2*S)], i -> SignInt(a-2*S)));
  D := BraidData(4, word); g := S - 1 + (a-1)/2;
  rels := List(RelatorsOfFpGroup(D.G), r -> r);
  Sym := SymmetricGroup(MU);
  m1 := CycleFromList([1..ECYC]);
  cls := Filtered(AsList(ConjugacyClass(Sym, m1)), x -> true);
  C := Centralizer(Sym, m1); seen := []; ks := [];
  for t in Cartesian(cls, cls, cls) do
    gi := [m1, t[1], t[2], t[3]];
    if not ForAll(rels, r -> MappedWord(r, D.x, gi) = ()) then continue; fi;
    if not IsTransitive(Group(gi), [1..MU]) then continue; fi;
    key := Minimum(List(AsList(C), c -> List(gi, y -> y^c)));
    if key in seen then continue; fi; Add(seen, key);
    lam := MappedWord(D.Lam, D.x, gi);
    if m1*lam <> lam*m1 then Print("NONCOMMUTING\n"); fi;
    Add(ks, First([0..ECYC-1], k -> ForAll([1..ECYC], p -> p^lam = p^(m1^k))));
  od;
  Print("C2", S, "_", a, " g=", g, " mu=", MU, " e=", ECYC, " classes=", Length(ks),
    " k(Lam)=", Collected(ks), " (k+2a) mod e=", Collected(List(ks, k -> (k+2*a) mod ECYC)),
    " Lambda1(k=-2g) pass=", Number(ks, k -> (k + 2*g) mod ECYC = 0), "\n");
od;
QUIT;
