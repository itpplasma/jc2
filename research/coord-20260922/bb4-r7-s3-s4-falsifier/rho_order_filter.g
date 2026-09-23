# For each transitive abelian rho: Z^2 -> S_mu (mu<=8), i.e. each index-mu
# subgroup H of G=<a,b|[a,b]>, compute ord(a mod H), ord(b mod H) in the
# regular quotient action, and filter by "both orders == m" for candidate m.
F := FreeGroup("a","b");;
a := F.1;; b := F.2;;
G := F / [ Comm(a,b) ];;
ag := G.1;; bg := G.2;;
L := LowIndexSubgroupsFpGroup(G, 8);;
Print("total subgroups index<=8: ", Length(L), "\n");
counts := List([1..8], x -> 0);;
byorder := List([1..8], x -> []);;
for H in L do
  ix := Index(G,H);
  if ix <= 8 then
    counts[ix] := counts[ix] + 1;
    Q := G / Core(G,H);;  # H normal since G abelian, Core(G,H)=H
    oa := Order(Image(NaturalHomomorphismByNormalSubgroup(G,H), ag));;
    ob := Order(Image(NaturalHomomorphismByNormalSubgroup(G,H), bg));;
    Add(byorder[ix], [oa, ob]);
  fi;
od;
Print("counts by index 1..8: ", counts, "\n");
for mu in [1..8] do
  Print("mu=", mu, " (ord a, ord b) list: ", byorder[mu], "\n");
od;
# Filter: both orders equal candidate m (necessary condition for the
# fixed-points-plus-m_i-cycles pattern in a regular abelian action, m|mu,
# zero fixed points unless a or b trivial i.e. m=1)
for m in [2,3,4] do
  Print("--- candidate m_i = ", m, " ---\n");
  for mu in [1..8] do
    survivors := Filtered(byorder[mu], p -> p[1]=m and p[2]=m);
    Print("mu=", mu, ": ", Length(survivors), " of ", counts[mu], " survive ord(a)=ord(b)=", m, "\n");
  od;
od;
QUIT;
