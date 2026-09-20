# Exact retained-set tests for covers of B_k (k >= 4): Gamma = C(sigma_1) = <s1, s3..s(k-1), s2 s1^2 s2>; R = union of Gamma-orbits on Fix(s1).
# exact C3: b1(H) = #orbits in R; T2 (closed form of note 19 section 6) with d = |R| and local counts on R; C4 abelianization with lifts at R.
SizeScreen([4000,24]);; Read(Concatenation("G_", name, ".g"));; k := Length(GeneratorsOfGroup(G)) + 1;; nu := (k-2)*(k-3)/2;; beta := 2*nu + k - 2;;
subs := LowIndexSubgroupsFpGroup(G, mumax);; nfix := 0;; nsurv := 0;;
for H in subs do mu := Index(G, H); if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H); g := List(GeneratorsOfGroup(G), x -> Image(act, x)); s1 := g[1];
  fix := Filtered([1..mu], s -> s^s1 = s); if Length(fix) = 0 then continue; fi; nfix := nfix + 1;
  Gam := Group(Concatenation([s1, g[2]*s1^2*g[2]], g{[3..k-1]})); orbs := Orbits(Gam, fix); b1 := Number(AbelianInvariants(H), x -> x = 0);
  fx := function(gens, S) return Number(S, s -> ForAll(gens, h -> s^h = s)); end;
  iso := IsomorphismFpGroup(H); Hfp := Range(iso); Fh := FreeGroupOfFpGroup(Hfp); nsub := Minimum(2^Length(orbs) - 1, 64); found := false;
  for mask in [1..nsub] do
    sel := Filtered([1..Length(orbs)], i -> QuoInt(mask, 2^(i-1)) mod 2 = 1); R := Concatenation(List(sel, i -> orbs[i])); if Length(R) = 0 then continue; fi;
    c3 := (b1 = Length(sel)); d := Length(R);
    t2 := (mu*nu = 1 + d*(beta-1) - (k-2)*fx([g[1], g[2]], R) - nu*fx([g[1], g[3]], R));
    lifts := List(R, i -> PreImagesRepresentative(act, RepresentativeAction(Image(act), 1, i))); lifts := List(lifts, x -> x*G.1*x^-1);
    Q := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l)))); c4 := Length(AbelianInvariants(Q)) = 0;
    if c3 and t2 and c4 then found := true; Print(name, " SURVIVOR mu=", mu, " |R|=", d, "\n"); fi;
    if c3 and c4 then Print(name, " mu=", mu, " |R|=", d, " passes exact C3 and C4(ab), T2:", t2, "\n"); fi;
  od; if found then nsurv := nsurv + 1; fi;
od; Print(name, " index<=", mumax, ": ", nfix, " covers; with an R passing exact C3 + T2 + C4(ab): ", nsurv, "\n");
