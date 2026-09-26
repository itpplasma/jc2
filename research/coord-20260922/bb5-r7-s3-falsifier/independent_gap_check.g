# Fresh third-method cross-check (row-HNF sublattice enumeration, GAP
# native), independent of bb4-r7-s3-s4-falsifier's rho_order_filter.g
# (LowIndexSubgroupsFpGroup) and independent_check.py (column-HNF).
# Sublattices L <= Z^2 of index mu <-> rows (a,b),(0,d), a*d=mu, 0<=b<a.
OrderInQuotient := function(Mrows, v, mu)
  local n, p, q, found;
  for n in [1..mu] do
    found := false;
    for p in [-mu..mu] do
      if (n*v[1] - p*Mrows[1][1]) = 0 then
        if Mrows[1][2] <> 0 then
          q := (n*v[2] - p*Mrows[1][2]) / Mrows[2][2];
        else
          q := (n*v[2]) / Mrows[2][2];
        fi;
        if IsInt(q) and n*v[1] = p*Mrows[1][1] then
          found := true; break;
        fi;
      fi;
    od;
    if found then return n; fi;
  od;
  return -1;
end;

for mu in [1..8] do
  total := 0;
  counts := [0,0,0];
  for a in DivisorsInt(mu) do
    d := mu/a;
    for b in [0..d-1] do
      M := [[a,b],[0,d]];
      total := total + 1;
      oa := OrderInQuotient(M, [1,0], mu);
      ob := OrderInQuotient(M, [0,1], mu);
      for idx in [1..3] do
        mval := [2,3,4][idx];
        if oa = mval and ob = mval then
          counts[idx] := counts[idx] + 1;
        fi;
      od;
    od;
  od;
  Print("mu=", mu, " total=", total, " survivors(m=2,3,4)=", counts, "\n");
od;
