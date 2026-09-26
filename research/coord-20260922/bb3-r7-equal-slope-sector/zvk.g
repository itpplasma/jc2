# ZvK from braid words (both action conventions), then the product test for C u D_w.
# Reads W, LAB, NSTR from the file named in WORDS (set by the caller).
Read(WORDS);
mk := function(words, n, rev)
  local F, g, s, rels, w, a, i, h;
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
  return [F, Filtered(rels, r -> not IsOne(r))];
end;
test := function(G, N)
  local gens, iC, iD, L, K, hom, P, bad, tot, NC, ND;
  gens := GeneratorsOfGroup(G);
  iC := Filtered([1..NSTR], i -> LAB[i] = "C"); iD := Filtered([1..NSTR], i -> LAB[i] = "D");
  L := LowIndexSubgroupsFpGroup(G, N); bad := 0; tot := 0;
  for K in L do
    if Index(G, K) > 1 then
      hom := FactorCosetAction(G, K); P := Image(hom); tot := tot + 1;
      NC := NormalClosure(P, Subgroup(P, List(iC, i -> Image(hom, gens[i]))));
      ND := NormalClosure(P, Subgroup(P, List(iD, i -> Image(hom, gens[i]))));
      if not IsTrivial(CommutatorSubgroup(NC, ND)) then bad := bad + 1; fi;
    fi;
  od;
  return [tot, bad, List([1..N], i -> Number(L, K -> Index(G, K) = i))];
end;
for rev in REVS do
  FR := mk(W, NSTR, rev); fg := GeneratorsOfGroup(FR[1]); G := FR[1]/FR[2];
  iC := Filtered([1..NSTR], i -> LAB[i] = "C"); iD := Filtered([1..NSTR], i -> LAB[i] = "D");
  GC := FR[1]/Concatenation(FR[2], List(iD, i -> fg[i]));
  GD := FR[1]/Concatenation(FR[2], List(iC, i -> fg[i]));
  Print("RES rev=", rev, " H1(G)=", AbelianInvariants(G), " H1(GC)=", AbelianInvariants(GC),
        " H1(GD)=", AbelianInvariants(GD), "\n");
  Print("RES [tested,noncomm,li]=", test(G, NIDX), "\n");
  Print("RES GC low-index ", List([1..NIDX], i -> Number(LowIndexSubgroupsFpGroup(GC, NIDX), K -> Index(GC, K) = i)),
        "  GD low-index ", List([1..NIDX], i -> Number(LowIndexSubgroupsFpGroup(GD, NIDX), K -> Index(GD, K) = i)), "\n");
od;
QUIT;
