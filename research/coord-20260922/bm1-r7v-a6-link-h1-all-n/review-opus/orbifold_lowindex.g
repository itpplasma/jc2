# Reviewer oracle (different code path from fox_xy_pari.py and from the bl3 engines):
# no enumeration of S_4 pairs. Take the ORBIFOLD group P = pi_1(S^3 - T(2,n)) / <<mu^3>>,
# find ALL index-4 subgroups by LowIndexSubgroupsFpGroup (coset enumeration), keep those whose
# coset action has image A_4 with mu a 3-cycle, fill the single mu-fixed coset by g mu g^-1,
# and compute pi_1(M_n) = H / <<g mu g^-1>> (Reidemeister-Schreier), its abelian invariants,
# and for small n its order and cyclicity (lens-space check, stronger than H_1).
Run := function(n, pres, full)
  local F, a, b, x, y, k, P, mu, L, H, hom, im, fix, g, iso, Q, FQ, w, Q2, out, i, w1, w2;
  k := (n-1)/2;
  if pres = "ab" then
    F := FreeGroup("a","b"); a := F.1; b := F.2;
    P := F/[ (a*b)^k*a*((b*(a*b)^k))^-1, a^3 ]; mu := P.1;
  else
    F := FreeGroup("x","y"); x := F.1; y := F.2;
    P := F/[ x^2*y^-n, (y^-k*x)^3 ]; mu := P.2^-k*P.1;
  fi;
  L := Filtered(LowIndexSubgroupsFpGroup(P, 4), H -> Index(P, H) = 4);
  out := [];
  for H in L do
    hom := FactorCosetAction(P, H); im := Image(hom);
    if Size(im) = 12 and IsTransitive(im, [1..4]) and Order(Image(hom, mu)) = 3 then
      fix := Filtered([1..4], p -> p^Image(hom, mu) = p);
      g := PreImagesRepresentative(hom, RepresentativeAction(im, 1, fix[1]));
      iso := IsomorphismFpGroup(H); Q := Range(iso); FQ := FreeGroupOfFpGroup(Q);
      w := UnderlyingElement(Image(iso, g*mu*g^-1));
      Q2 := FQ / Concatenation(RelatorsOfFpGroup(Q), [w]);
      if full then
        Add(out, [AbelianInvariants(Q2), Size(Q2), IsCyclic(Q2)]);
      else
        Add(out, [AbelianInvariants(Q2)]);
      fi;
    else
      Add(out, ["other", Size(im)]);
    fi;
  od;
  return out;
end;
