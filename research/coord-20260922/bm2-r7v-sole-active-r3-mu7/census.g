# bm2 census (GAP engine). r=3 conjugate branch elements in S_mu, mu=6,7.
# Class level: s=|supp|, c=#nontrivial cycles, ind=s-c. Filters: MG (3*ind>=mu-1),
# HS3/collision (s<=mu/2, from m_W>=w_W=s and 2 m_W<=mu), SA2 (transposition => mu<=r+1).
# Tuple level, run only for HS-passing classes or |class|<=120 (g1 fixed = class rep; totals = |class| * fixed count): transitive triples.
# For surviving classes: group orders, primitivity, F1 (nilpotent? normal closure of Stab(1) = G?),
# product cycle types (genus/infinity: 2-2g = mu + c_inf - r*ind).
Census := function(mu)
  local S, cl, g, s, c, ind, mg, hs, sa2, elts, g2, g3, G, n, fixedcount, prods, sizes, f1, x, p;
  S := SymmetricGroup(mu);
  Print("=== mu=", mu, " ===\n");
  for cl in ConjugacyClasses(S) do
    g := Representative(cl);
    if g = () then continue; fi;
    s := NrMovedPoints(g); c := Number(CycleLengths(g,[1..mu]), l -> l > 1);
    ind := s - c;
    mg := 3*ind >= mu-1; hs := 2*s <= mu; sa2 := not (s = 2 and c = 1 and mu > 4);
    elts := AsList(cl); n := 0; prods := []; sizes := []; f1 := [];
    if mg and (hs or Size(cl) <= 120) then
      for g2 in elts do for g3 in elts do
        if IsTransitive(Group(g, g2, g3), [1..mu]) then
          n := n + 1;
          if hs then
            G := Group(g, g2, g3); x := Size(G);
            AddSet(sizes, [x, IsPrimitive(G,[1..mu]), IsNilpotent(G),
               Size(NormalClosure(G, Stabilizer(G,1))) = x]);
            p := CycleLengths(g*g2*g3, [1..mu]);
            Add(prods, SortedList(p));
          fi;
        fi;
      od; od;
    fi;
    Print("type ", CycleLengths(g,[1..mu]), " s=", s, " c=", c, " ind=", ind,
          " MG=", mg, " HS=", hs, " SA2=", sa2, " |cl|=", Size(cl),
          " transitive(g1 fixed)=", n, " total=", n*Size(cl), "\n");
    if hs and n > 0 then
      Print("   groups [order,primitive,nilpotent,NC(Stab)=G]: ", sizes, "\n");
      Print("   product types (g1 fixed): ", Collected(prods), "\n");
    fi;
  od;
end;
Census(6);
Census(7);
QUIT;
