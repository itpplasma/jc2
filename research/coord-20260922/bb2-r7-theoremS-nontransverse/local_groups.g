# Artin/ZvK for a closed braid over one loop: G = F_n / < g_i^beta g_i^-1 >.
zvk := function(file, n)
  local F, g, sig, act, rels, w, h, i;
  Read(file);
  F := FreeGroup(n);; g := GeneratorsOfGroup(F);;
  sig := function(i, e) local imgs; imgs := ShallowCopy(g);
    if e = 1 then imgs[i] := g[i]*g[i+1]*g[i]^-1; imgs[i+1] := g[i];
    else imgs[i] := g[i+1]; imgs[i+1] := g[i+1]^-1*g[i]*g[i+1]; fi;
    return GroupHomomorphismByImages(F, F, g, imgs); end;;
  act := function(w) local h, a; h := IdentityMapping(F);
    for a in w do h := h * sig(AbsInt(a), SignInt(a)); od; return h; end;;
  rels := [];
  for w in words do h := act(w); for i in [1..n] do Add(rels, Image(h, g[i]) * g[i]^-1); od; od;
  return F / Filtered(rels, r -> not IsOne(r));
end;;
cnt := function(H, N) local L; L := LowIndexSubgroupsFpGroup(H, N);
  return List([1..N], i -> Number(L, K -> Index(H, K) = i)); end;;
# tacnode (two smooth branches, contact 2): compare with Z x Z
T := zvk("tac_braid.g", 2);; gT := GeneratorsOfGroup(T);;
Print("tacnode rels ", RelatorsOfFpGroup(T), "\n");
D8 := DihedralGroup(IsPermGroup, 8);; 
Print("tacnode: epis onto D8 ", Length(GQuotients(T, D8)), "  (Z^2 has 0)\n");
# i=2 cusp germ x(y^2-x^3): strands labelled C,C,L,C in position order
K := zvk("cusp_braid.g", 4);; S := Range(IsomorphismSimplifiedFpGroup(K));;
Print("cusp-line germ: H1 ", AbelianInvariants(K), " simplified rels ", RelatorsOfFpGroup(S), "\n");
P := FreeGroup(3);; p := GeneratorsOfGroup(P);;
PG := P / [p[1]^2*p[2]^-3, Comm(p[1],p[3]), Comm(p[2],p[3])];;   # T(2,3) x Z
Print("low index 1..5 germ ", cnt(S, 5), "  T(2,3)xZ ", cnt(PG, 5), "\n");
Print("centre-rank test: germ epis to S3xC2 ", Length(GQuotients(S, DirectProduct(SymmetricGroup(3), CyclicGroup(IsPermGroup,2)))),
      "  T23xZ ", Length(GQuotients(PG, DirectProduct(SymmetricGroup(3), CyclicGroup(IsPermGroup,2)))), "\n");
QUIT;
