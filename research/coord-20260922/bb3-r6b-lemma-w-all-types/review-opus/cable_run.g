# usage: gap -q -c 'S:=5; AS:=[...]; MUS:=[6]; ECYC:=3;' cable_run.g
Read("artin_oracle.g");
D2 := BraidData(2, [1,1,1,1,1]);
Print("T(2,5) calib: Lam*x1^10 central in all deg<=6 reps: ",
  ForAll(Concatenation(List([2..6], m -> Reps(D2, m))),
    gi -> ForAll(gi, g -> g*EvalP(D2, D2.Lam*D2.x[1]^10, gi) = EvalP(D2, D2.Lam*D2.x[1]^10, gi)*g)), "\n");
for a in AS do
  word := Concatenation(Concatenation(List([1..S], i -> [2,1,3,2])), List([1..AbsInt(a-2*S)], i -> SignInt(a-2*S)));
  D := BraidData(4, word);
  g := S - 1 + (a-1)/2;
  for mu in MUS do
    ks := [];
    for gi in Reps(D, mu) do
      m1 := EvalP(D, D.x[1], gi);
      if CycleLengths(m1, [1..mu]) <> Concatenation([ECYC], List([1..mu-ECYC], i->1)) and
         SortedList(CycleLengths(m1, [1..mu])) <> SortedList(Concatenation([ECYC], List([1..mu-ECYC], i->1))) then continue; fi;
      M := MovedPoints(m1); lam := EvalP(D, D.Lam, gi);
      if m1*lam <> lam*m1 then Print("NONCOMMUTING\n"); fi;
      k := First([0..ECYC-1], k -> ForAll(M, p -> p^lam = p^(m1^k)));
      Add(ks, k);
    od;
    Print("C2", S, "_", a, " g=", g, " c=", D.c, " mu=", mu, " e=", ECYC, " classes=", Length(ks),
      " k(Lam)=", Collected(ks), " (k+2a) mod e=", Collected(List(ks, k -> (k+2*a) mod ECYC)),
      " Lambda1(k=-2g) pass=", Number(ks, k -> (k + 2*g) mod ECYC = 0), "\n");
  od;
od;
QUIT;
