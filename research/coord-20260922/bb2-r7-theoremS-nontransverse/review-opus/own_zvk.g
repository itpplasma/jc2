# Reviewer ZvK: relations beta(g)=g for every lasso braid; run with BOTH action orders (left/right)
# to guard against a convention error; compare to closed forms.
Read("own_words.g");
mk := function(words, n, rev)
  local F, g, s, rels, w, imgs, a, i, h;
  F := FreeGroup(n); g := GeneratorsOfGroup(F);
  s := function(i, e) local im; im := ShallowCopy(g);
    if e > 0 then im[i] := g[i]*g[i+1]*g[i]^-1; im[i+1] := g[i];
    else im[i] := g[i+1]; im[i+1] := g[i+1]^-1*g[i]*g[i+1]; fi;
    return GroupHomomorphismByImages(F, F, g, im); end;
  rels := [];
  for w in words do
    h := IdentityMapping(F);
    for a in w do if rev then h := s(AbsInt(a), SignInt(a))*h; else h := h*s(AbsInt(a), SignInt(a)); fi; od;
    for i in [1..n] do Add(rels, Image(h, g[i])*g[i]^-1); od;
  od;
  return F/Filtered(rels, r -> not IsOne(r));
end;
cnt := function(H, N) local L; L := LowIndexSubgroupsFpGroup(H, N);
  return List([1..N], i -> Number(L, K -> Index(H, K) = i)); end;
F2 := FreeGroup(2);; f := GeneratorsOfGroup(F2);;
TAC := F2/[(f[1]*f[2])^2*(f[2]*f[1])^-2];;
SEI := F2/[Comm(f[1]^2, f[2])];;
F3 := FreeGroup(3);; p := GeneratorsOfGroup(F3);;
T23Z := F3/[p[1]^2*p[2]^-3, Comm(p[1],p[3]), Comm(p[2],p[3])];;
D8 := DihedralGroup(IsPermGroup, 8);; S3C2 := DirectProduct(SymmetricGroup(3), CyclicGroup(IsPermGroup, 2));;
for rev in [false, true] do
  T := mk(tacw, 3, rev);; K := mk(cuspw, 4, rev);;
  Print("rev=", rev, " tac H1 ", AbelianInvariants(T), " li6 ", cnt(T, 6), " D8epis ", Length(GQuotients(T, D8)), "\n");
  Print("rev=", rev, " cusp H1 ", AbelianInvariants(K), " li6 ", cnt(K, 6), " S3xC2epis ", Length(GQuotients(K, S3C2)), "\n");
od;
Print("closed <a,b|(ab)^2=(ba)^2> li6 ", cnt(TAC, 6), " D8epis ", Length(GQuotients(TAC, D8)), "\n");
Print("Seifert <c,d|[c^2,d]> li6 ", cnt(SEI, 6), "  T(2,3)xZ li6 ", cnt(T23Z, 6), "\n");
Print("Z^2 D8 epis ", Length(GQuotients(F2/[Comm(f[1],f[2])], D8)), "\n");
QUIT;
