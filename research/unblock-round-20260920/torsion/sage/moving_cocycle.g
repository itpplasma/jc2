# For B_k = G (from G_<name>.g) and every subgroup class H of index <= mumax: is the "moving-step" cochain a cocycle?
# f(s, i) = 1 if sheet s is moved by rho(sigma_i), else 0. Braid cell at s for adjacent i, j:
#   A = f(s,i) + f(s^si, j) + f(s^(si sj), i)   vs   B = f(s,j) + f(s^sj, i) + f(s^(sj si), j)
SizeScreen([4000, 24]);;
Read(Concatenation("G_", name, ".g"));;
k := Length(GeneratorsOfGroup(G)) + 1;;
subs := LowIndexSubgroupsFpGroup(G, mumax);;
nbad := 0;; ntot := 0;; nhalf := 0;;
for H in subs do
  mu := Index(G, H); if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H);; P := List(GeneratorsOfGroup(G), g -> Image(act, g));;
  if ForAll(P, p -> ForAll([1..mu], s -> s^p <> s)) then continue; fi;   # no half twist in any conjugate: irrelevant
  nhalf := nhalf + 1;
  mv := function(s, i) if s^P[i] = s then return 0; else return 1; fi; end;;
  bad := 0;;
  for i in [1..k-2] do j := i + 1;
    for s in [1..mu] do
      A := mv(s, i) + mv(s^P[i], j) + mv(s^(P[i]*P[j]), i);
      B := mv(s, j) + mv(s^P[j], i) + mv(s^(P[j]*P[i]), j);
      if A <> B then bad := bad + 1; fi;
    od;
  od;
  ntot := ntot + 1;
  if bad > 0 then nbad := nbad + 1; Print(name, " mu=", mu, " cyc(s1)=", CycleStructurePerm(P[1]), " braid cells violating the moving-step cocycle: ", bad, "\n"); fi;
od;
Print(name, ": ", ntot, " subgroup classes with a fixed point; cocycle fails for ", nbad, "\n");
QUIT;
