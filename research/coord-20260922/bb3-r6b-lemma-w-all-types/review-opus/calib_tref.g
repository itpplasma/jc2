Read("artin_oracle.g");
D := BraidData(2, [1,1,1]);
Print("trefoil c=", D.c, " pi=", D.pi, "\n");
for eps in [1,-1] do
  ok := 0; bad := 0;
  for mu in [2..7] do
    for gi in Reps(D, mu) do
      h := EvalP(D, D.Lam^eps * D.x[1]^6, gi);
      if ForAll(gi, g -> g*h = h*g) then ok := ok+1; else bad := bad+1; fi;
    od;
  od;
  Print("eps=", eps, " central in ", ok, " reps, noncentral in ", bad, "\n");
od;
# also check Lam commutes with x1 in all reps (peripheral sanity)
QUIT;
