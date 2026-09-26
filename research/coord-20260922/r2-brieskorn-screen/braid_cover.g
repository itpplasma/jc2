# Method B (GAP): H_1 of the link of the m-fold cover of (C^2,0) branched along y^a = x^b,
# from the Zariski-van Kampen group of the braid (s_1...s_{a-1})^b (Artin action),
# for EVERY transitive action on m points with meridian x_1 -> m-cycle (cyclic and non-cyclic).
# Link H_1 = point stabilizer modulo the lifts g^-1 x_1^m g (x_1 acts as an m-cycle).
ArtinImages := function(F, a, b)
  local gens, imgs, i, j, k, sig, new;
  gens := GeneratorsOfGroup(F); imgs := ShallowCopy(gens);
  for k in [1..b] do for i in [1..a-1] do
    # apply sigma_i to the current images: x_i -> x_i x_{i+1} x_i^-1, x_{i+1} -> x_i
    new := List(imgs, w -> MappedWord(w, gens,
        List([1..a], j -> gens[j]^0 * (
          function(j) if j = i then return gens[i]*gens[i+1]*gens[i]^-1;
                      elif j = i+1 then return gens[i]; else return gens[j]; fi; end)(j))));
    imgs := new;
  od; od;
  return imgs;
end;
KnotGroup := function(a, b)
  local F, imgs;
  F := FreeGroup(a); imgs := ArtinImages(F, a, b);
  return F / List([1..a], i -> F.(i)^-1 * imgs[i]);
end;
LinkH1 := function(G, hom, m)
  local H, iso, Hp, lifts, Q;
  H := PreImage(hom, Stabilizer(Image(hom), 1));
  iso := IsomorphismFpGroup(H); Hp := Range(iso);
  lifts := Filtered(List(RightTransversal(G, H), g -> g^-1*G.1^m*g), w -> w in H);
  Q := FreeGroupOfFpGroup(Hp) / Concatenation(RelatorsOfFpGroup(Hp),
         List(lifts, w -> UnderlyingElement(Image(iso, w))));
  return AbelianInvariants(Q);
end;
CyclicH1 := function(a, b, m)
  local G, c, hom;
  G := KnotGroup(a, b); c := CycleFromList([1..m]);
  hom := GroupHomomorphismByImages(G, SymmetricGroup(m), GeneratorsOfGroup(G),
           List([1..a], i -> c));
  return LinkH1(G, hom, m);
end;
# all transitive actions (up to conjugacy) with x_1 an m-cycle, via LowIndexSubgroups
AllActions := function(a, b, m)
  local G, res, L, U, hom, img, perm;
  G := KnotGroup(a, b); res := [];
  L := Filtered(LowIndexSubgroupsFpGroup(G, m), U -> Index(G, U) = m);
  for U in L do
    hom := FactorCosetAction(G, U);
    perm := Image(hom, G.1);
    if CycleLengths(perm, [1..m]) = [m] then
      img := Image(hom);
      Add(res, [IsCyclic(img), Size(img), LinkH1(G, hom, m)]);
    fi;
  od;
  return res;
end;
