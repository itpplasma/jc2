# Reviewer ZvK in GAP: braid letters act on F_4 as automorphisms (right action), relations g_i = g_i^beta.
Read("own_braids.g");;
F := FreeGroup(4);; g := GeneratorsOfGroup(F);;
sig := function(i, e) local imgs; imgs := ShallowCopy(g);
  if e = 1 then imgs[i] := g[i]*g[i+1]*g[i]^-1; imgs[i+1] := g[i];
  else imgs[i] := g[i+1]; imgs[i+1] := g[i+1]^-1*g[i]*g[i+1]; fi;
  return GroupHomomorphismByImages(F, F, g, imgs); end;;
act := function(w) local h, a; h := IdentityMapping(F);
  for a in w do h := h * sig(AbsInt(a), SignInt(a)); od; return h; end;;
rels := [];;
for w in words do h := act(w); for i in [1..4] do Add(rels, Image(h, g[i]) * g[i]^-1); od; od;
G := F / Filtered(rels, r -> not IsOne(r));;
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
Print("H1 ", AbelianInvariants(G), "\n");
Print("simplified: ", Length(GeneratorsOfGroup(S)), " gens, rels ", RelatorsOfFpGroup(S), "\n");
Print("meridian images ", List(GeneratorsOfGroup(G), x -> Image(iso, x)), " comp ", comp, "\n");
P := FreeGroup(4);; p := GeneratorsOfGroup(P);;
PG := P / [Comm(p[1],p[3]), Comm(p[1],p[4]), Comm(p[2],p[3]), Comm(p[2],p[4]),
  p[1]*p[2]*p[1]*(p[2]*p[1]*p[2])^-1, (p[3]*p[4])^2*p[3]*((p[4]*p[3])^2*p[4])^-1];;
cnt := function(H, N) local L; L := LowIndexSubgroupsFpGroup(H, N);
  return List([1..N], i -> Number(L, K -> Index(H, K) = i)); end;;
Print("low index 1..6  G ", cnt(S, 6), "  T23xT25 ", cnt(PG, 6), "\n");
# homomorphism counts to S5 and PSL(2,7)? use GQuotients-free count via low index already; also S5 epis
Print("epis to S5: G ", Length(GQuotients(S, SymmetricGroup(5))), " prod ", Length(GQuotients(PG, SymmetricGroup(5))), "\n");
QUIT;
