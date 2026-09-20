SizeScreen([4000, 24]);;
# For B_k (name = "B4".."B7"): every subgroup class H of index <= mumax in which the meridian m = sigma_1 has a fixed point.
# Records: mu, cycle type of rho(m), the strand-permutation image pi(H) <= S_k (transitive? all of S_k?),
# H^ab, and the half-twist test: N = normal closure in H of the conjugates of m lying in H; is H/N trivial?
Read(Concatenation("G_", name, ".g"));;
k := Length(GeneratorsOfGroup(G)) + 1;;
Sk := SymmetricGroup(k);;
pi := GroupHomomorphismByImages(G, Sk, GeneratorsOfGroup(G), List([1..k-1], i -> (i, i+1)));;
m := G.1;;
subs := LowIndexSubgroupsFpGroup(G, mumax);;
CycType := function(perm, n) local c; c := List(Cycles(perm, [1..n]), Length); Sort(c); return c; end;;
nS := 0;; nsurv := 0;;
for H in subs do
  mu := Index(G, H);
  if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H);; pm := Image(act, m);;
  fix := Filtered([1..mu], i -> i^pm = i);;
  if Length(fix) = 0 then continue; fi;
  piH := Image(pi, H);;
  isSk := (Size(piH) = Factorial(k));;
  lifts := [];;
  for i in fix do t := PreImagesRepresentative(act, RepresentativeAction(Image(act), 1, i));; Add(lifts, t * m * t^-1); od;
  iso := IsomorphismFpGroup(H);; Hfp := Range(iso);; Fh := FreeGroupOfFpGroup(Hfp);;
  Q := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));;
  abq := AbelianInvariants(Q);;
  c4 := "FAIL(ab)";;
  if Length(abq) = 0 then
    tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(Q), RelatorsOfFpGroup(Q), [] : max := 200000, silent := true);;
    if tab = fail then c4 := "UNDECIDED"; elif Length(tab[1]) = 1 then c4 := "PASS"; else c4 := Concatenation("FAIL(|H/N|=", String(Length(tab[1])), ")"); fi;
  fi;
  if isSk then nS := nS + 1; fi;
  if c4 = "PASS" then nsurv := nsurv + 1; fi;
  Print(name, " mu=", mu, " b1XH=", Number(abq, x -> x = 0), " cyc=", CycType(pm, mu), " #fix=", Length(fix), " |pi(H)|=", Size(piH), " transitive=", IsTransitive(piH, [1..k]), " pi(H)=S_k:", isSk, " H^ab=", AbelianInvariants(H), " H/N^ab=", abq, " halftwist-normal-generation: ", c4, "\n");
od;
Print(name, ": subgroups with a half twist: pi(H)=S_k in ", nS, " cases; half-twist normal generation PASS in ", nsurv, " cases\n");
QUIT;
