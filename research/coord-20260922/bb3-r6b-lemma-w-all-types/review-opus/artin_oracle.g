# Independent oracle (reviewer): Artin representation of closed braids + LowIndexSubgroupsFpGroup.
# Different code path from SI-bridge-B wirtinger_cable.py/enum_reps.py and from the author's calib.py.
# Knot group of closure(beta) = < x_1..x_n | x_j = beta(x_j) >; longitude from beta(x_j) = W_j x_pi(j) W_j^-1.
BraidData := function(n, word)
  local F, x, imgs, s, i, phi, j, rels, G, pi, W, L0, c, cur, lst, len, k, mid;
  F := FreeGroup(n); x := GeneratorsOfGroup(F); imgs := ShallowCopy(x);
  for s in word do
    i := AbsInt(s); phi := ShallowCopy(x);
    if s > 0 then phi[i] := x[i]*x[i+1]*x[i]^-1; phi[i+1] := x[i];
    else phi[i] := x[i+1]; phi[i+1] := x[i+1]^-1*x[i]*x[i+1]; fi;
    imgs := List(imgs, w -> MappedWord(w, x, phi));
  od;
  rels := List([1..n], j -> imgs[j]*x[j]^-1);
  G := F / rels;
  pi := []; W := [];
  for j in [1..n] do
    lst := LetterRepAssocWord(imgs[j]); len := Length(lst); mid := lst[(len+1)/2];
    Assert(0, mid > 0); pi[j] := mid;
    W[j] := AssocWordByLetterRep(FamilyObj(x[1]), lst{[1..(len-1)/2]});
  od;
  L0 := One(F); cur := 1;
  for k in [1..n] do L0 := L0*W[cur]; cur := pi[cur]; od;
  Assert(0, cur = 1);
  c := Sum(LetterRepAssocWord(L0), l -> SignInt(l));   # abelianization, all x_j -> 1
  return rec(F := F, x := x, G := G, L0 := L0, c := c, Lam := L0*x[1]^(-c), pi := pi);
end;
Reps := function(D, mu)   # all transitive actions of degree exactly mu, up to conjugacy
  local L, res, H, hom, gi;
  L := LowIndexSubgroupsFpGroup(D.G, mu); res := [];
  for H in L do
    if Index(D.G, H) = mu then
      hom := FactorCosetAction(D.G, H);
      gi := List(GeneratorsOfGroup(D.G), g -> Image(hom, g));
      Add(res, gi);
    fi;
  od;
  return res;
end;
EvalP := function(D, w, gi) return MappedWord(w, D.x, gi); end;
