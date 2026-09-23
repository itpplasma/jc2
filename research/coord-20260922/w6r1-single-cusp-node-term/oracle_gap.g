# Independent oracle for stage 1 of search_k1.py.
# Knot group of T(p,q) as the braid closure of (s_1...s_{p-1})^q (Artin/Hurwitz action),
# meridian = generator x1 (NOT the u^a v^b formula used in search_k1.py).
# For each transitive action of degree n (conjugacy classes of subgroups of index n) with
# x1 of cycle type e^r 1^eps, add |C_{S_n}(x1)|/|C_{S_n}(image)| = number of homs with x1 -> fixed M.
Hurw := function(xs, i)   # sigma_i
  local ys; ys := ShallowCopy(xs);
  ys[i] := xs[i]*xs[i+1]*xs[i]^-1; ys[i+1] := xs[i]; return ys; end;
KnotGroup := function(p, q)
  local F, xs, ys, t, i;
  F := FreeGroup(p); xs := GeneratorsOfGroup(F); ys := ShallowCopy(xs);
  for t in [1..q] do for i in [1..p-1] do ys := Hurw(ys, i); od; od;
  return F / List([1..p], j -> xs[j]^-1*ys[j]);
end;
Run := function(name, p, q, NMAX)
  local G, subs, H, n, hom, S, img, x, ct, e, r, eps, key, tab, w, ab;
  G := KnotGroup(p, q); tab := rec();
  subs := LowIndexSubgroupsFpGroup(G, NMAX);
  for H in subs do
    n := Index(G, H); if n < 3 then continue; fi;
    hom := FactorCosetAction(G, H); img := Image(hom); x := Image(hom, GeneratorsOfGroup(G)[1]);
    ct := CycleLengths(x, [1..n]); e := Maximum(ct);
    if e < 2 or e > 3 or ForAny(ct, c -> c <> 1 and c <> e) then continue; fi;
    r := Number(ct, c -> c = e); eps := Number(ct, c -> c = 1);
    S := SymmetricGroup(n);
    w := Size(Centralizer(S, x)) / Size(Centralizer(S, img));
    key := Concatenation("n", String(n), "_e", String(e), "_r", String(r));
    if not IsBound(tab.(key)) then tab.(key) := [0, 0]; fi;
    tab.(key)[1] := tab.(key)[1] + w;
    ab := IsAbelian(img); if not ab then tab.(key)[2] := tab.(key)[2] + w; fi;
  od;
  for key in RecNames(tab) do
    Print("ORACLE ", name, " ", key, " homs=", tab.(key)[1], " nonabelian=", tab.(key)[2], "\n");
  od;
end;
Run("A2=T(2,3)", 2, 3, 8); Run("A4=T(2,5)", 2, 5, 8); Run("A6=T(2,7)", 2, 7, 8);
Run("E6=T(3,4)", 3, 4, 8); Run("E8=T(3,5)", 3, 5, 8);
QUIT;
