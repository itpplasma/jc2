F := FreeGroup(2);; g := GeneratorsOfGroup(F);;
rels := [];;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..2]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..2]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[1]^-1*g[2]*g[1], g[1]], g{[3..2]})));;
Append(rels, List([1..2], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..2]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..2]})));;
Append(rels, List([1..2], k -> g[k]^-1*img[k]));;
G := F/rels;; lab := [1, 1];;
PROFN:=5;;
# reviewer analysis of bm.py output: expects G, lab (component labels) defined
Prof := function(G, N) return List([1..N], n -> Number(LowIndexSubgroupsFpGroup(G, n), H -> Index(G,H)=n)); end;
iso := IsomorphismSimplifiedFpGroup(G);; H := Range(iso);;
Print("abinv ", AbelianInvariants(G), "\n");
Print("simplified gens ", Length(GeneratorsOfGroup(H)), " rels ", RelatorsOfFpGroup(H), "\n");
Print("images of g_k ", List(GeneratorsOfGroup(G), u -> Image(iso, u)), "\n");
Print("profile ", Prof(H, PROFN), "\n");
# C1 meridian = first generator with label 1; test centrality in finite quotients up to index PROFN
m := Image(iso, GeneratorsOfGroup(G)[Position(lab, 1)]);;
wit := fail;;
for n in [2..PROFN] do for K in LowIndexSubgroupsFpGroup(H, n) do
  if wit = fail and Index(H, K) = n then
    hom := FactorCosetAction(H, K);;
    if ForAny(GeneratorsOfGroup(H), u -> Comm(Image(hom, m), Image(hom, u)) <> ()) then wit := n; fi;
  fi; od; od;
Print("C1 meridian non-central witness index: ", wit, "\n");
QUIT;
