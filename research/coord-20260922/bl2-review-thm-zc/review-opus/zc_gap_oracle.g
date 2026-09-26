SizeScreen([250, 24]);
# Opus fresh-review oracle for Theorem ZC (GAP; independent of the sympy path).
# (K) s.4: no finite-index subgroup of a singular-branch knot group is infinite cyclic.
#     Branch y^p=x^q, gcd(p,q)=1, p,q>=2 has link the torus knot T(p,q), group <x,y|x^p=y^q>.
#     Test every subgroup of index <= N: AbelianInvariants(H) <> [0] => H not iso Z.
KnotTest := function(p, q, N)
  local F, G, L, H, cand, notZ, K, n3;
  F := FreeGroup("x", "y");
  G := F / [F.1^p * F.2^(-q)];
  L := LowIndexSubgroupsFpGroup(G, N);
  cand := 0; notZ := 0;
  for H in L do
    if AbelianInvariants(H) = [0] then
      cand := cand + 1;
      # Z has exactly 5 subgroups of index <= 5; more => H not infinite cyclic
      K := Image(IsomorphismFpGroup(H));
      n3 := Length(LowIndexSubgroupsFpGroup(K, 5));
      if n3 > 5 then notZ := notZ + 1; fi;
      Print("   index ", Index(G, H), ": H1=Z, #subgroups of index<=5 = ", n3, "\n");
    fi;
  od;
  Print("[knot] T(", p, ",", q, "): ", Length(L), " subgroups of index <= ", N,
        "; H1=Z candidates ", cand, ", of which shown non-cyclic ", notZ, "\n");
end;
KnotTest(2, 3, 6); KnotTest(2, 5, 5); KnotTest(3, 4, 4);
# smooth-branch control: unknot group Z has index-n subgroup nZ (cyclic) -> the step correctly allows it
F := FreeGroup("x"); G := F / [];
Print("[knot] unknot: index-3 subgroups abelian invariants ",
      List(LowIndexSubgroupsFpGroup(G, 3), AbelianInvariants), "\n");
# (S6) the s.6 control: index-2 (mod-2 linking) subgroup of the trefoil group
F := FreeGroup("x", "y"); G := F / [F.1^2 * F.2^(-3)];
H := First(LowIndexSubgroupsFpGroup(G, 2), h -> Index(G, h) = 2);
Print("[s6] trefoil index-2 subgroup: abelian invariants ", AbelianInvariants(H), "\n");
# (C) plumbing group of a chain -b_1,...,-b_r with a curvette on component j (meridian e).
# Relations: adjacent meridians commute; at vertex i: (product of neighbour meridians) = a_i^{b_i}.
ChainGroup := function(bs, j)
  local r, F, a, e, rels, i, nb;
  r := Length(bs);
  F := FreeGroup(r + 1); a := GeneratorsOfGroup(F); e := a[r + 1];
  rels := [];
  for i in [1 .. r - 1] do Add(rels, Comm(a[i], a[i + 1])); od;
  Add(rels, Comm(a[j], e));
  for i in [1 .. r] do
    nb := One(F);
    if i > 1 then nb := nb * a[i - 1]; fi;
    if i < r then nb := nb * a[i + 1]; fi;
    if i = j then nb := nb * e; fi;
    Add(rels, nb * a[i]^(-bs[i]));
  od;
  return F / rels;
end;
Reset(GlobalMersenneTwister, 20260923);
for t in [1 .. 6] do
  r := Random([1 .. 5]); bs := List([1 .. r], i -> Random([2 .. 5]));
  G := ChainGroup(bs, r); P := SimplifiedFpGroup(G);
  Print("[chain-end] b=", bs, ": simplified gens=", Length(GeneratorsOfGroup(P)),
        " rels=", Length(RelatorsOfFpGroup(P)),
        " abinv=", AbelianInvariants(G),
        " Index(G,<a_1>) by coset enumeration=", Index(G, Subgroup(G, [G.1])), "\n");
od;
# interior curvette control (not an endpoint): expected non-cyclic
for bs in [[2, 2, 2], [2, 3, 2], [3, 2, 3]] do
  G := ChainGroup(bs, 2);
  Print("[chain-mid] b=", bs, " curvette on middle: abinv=", AbelianInvariants(G),
        " index-2 subgroups=", Length(Filtered(LowIndexSubgroupsFpGroup(G, 2), h -> Index(G, h) = 2)), "\n");
od;
QUIT;
