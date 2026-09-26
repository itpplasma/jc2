# Globals expected: F (free group), g, G (fp group), EVTS (events).
# scan.g: after Read("TAG.g"), call Scan(maxindex).  For every transitive action rho of G of degree
# 2..maxindex (one per conjugacy class of subgroups) report d=|Fix rho(m)|, (*) at nodes,
# S = sum over unibranch events of delta = |supp rho(K)| - |supp rho(m)|, and the verdict
#   S <= d-1 : every tube frame is intransitive (union bound): EG fails for this rho;
#   S  = d-1 with (*) at all nodes: the C/284 Euler count (4.2) holds (u=0).
# Local relations are validated per event (fold: equal; node: commute; A2 cusp: braid relation).
EvType := function(w)
  if Length(w) = 1 then return "fold"; fi;
  if Length(w) = 2 and w[1] = w[2] then return "node"; fi;
  if Length(w) = 3 and w[1] = w[2] and w[2] = w[3] then return "A2"; fi;
  return "other";
end;;
Supp := function(L, mu) return Filtered([1..mu], i -> ForAny(L, x -> i^x <> i)); end;;
Scan := function(maxind)
  local iso, G2, gimg, subs, H, hom, mu, perms, img, M, w, d, ok, star, S, e, L, t, res, bad, nstar, others, cnt;
  iso := IsomorphismSimplifiedFpGroup(G); G2 := Range(iso);
  gimg := List(GeneratorsOfGroup(G), x -> Image(iso, x));
  subs := LowIndexSubgroupsFpGroup(G2, maxind);
  res := []; cnt := 0;
  for H in subs do
    mu := Index(G2, H);
    if mu = 1 then continue; fi;
    hom := FactorCosetAction(G2, H);
    perms := List(gimg, x -> Image(hom, x));
    img := w -> MappedWord(w, GeneratorsOfGroup(F), perms);
    M := perms[1]; w := NrMovedPoints(M); d := mu - w;
    if w = 0 then continue; fi;
    ok := true; star := true; S := 0; others := [];
    for e in EVTS do
      t := EvType(e[2]); L := List(e[3], img);
      if t = "fold" then ok := ok and ForAll(L, x -> x = L[1]);
      elif t = "node" then
        ok := ok and L[1]*L[2] = L[2]*L[1];
        star := star and Intersection(Supp([L[1]], mu), Supp([L[2]], mu)) = [];
      elif t = "A2" then
        ok := ok and L[1]*L[2]*L[1] = L[2]*L[1]*L[2];
        S := S + Length(Supp(L, mu)) - w;
      else Add(others, e[2]); S := S + Length(Supp(L, mu)) - w; fi;
    od;
    cnt := cnt + 1;
    Add(res, [mu, d, CycleStructurePerm(M), star, S, S <= d-1, S = d-1 and star, ok]);
  od;
  return res;
end;;
Report := function(res)
  local r, bad;
  Print("transitive actions (mu>1, m nontrivial): ", Length(res), "\n");
  Print("local relation validation failures: ", Number(res, r -> not r[8]), "\n");
  bad := Filtered(res, r -> r[6]);
  Print("S<=d-1 (every tube frame intransitive): ", Length(bad), "  with (*) at all nodes: ", Number(bad, r -> r[4]), "\n");
  Print("S=d-1 and (*): ", Number(res, r -> r[7]), "\n");
  for r in bad do Print("  ", r{[1..7]}, "\n"); od;
  Print("max chi=d-S over all actions: ", Maximum(Concatenation([-infinity], List(res, r -> r[2]-r[5]))), "\n");
  Print("(*)-actions [mu,d,S]: ", List(Filtered(res, r -> r[4]), r -> [r[1], r[2], r[5]]), "\n");
end;;
