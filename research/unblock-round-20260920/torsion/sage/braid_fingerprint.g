# fingerprints of the Artin braid groups B_n for comparison with the computed complement groups
Braid := function(n) local F, rels, i, j; F := FreeGroup(n-1); rels := [];
  for i in [1..n-2] do Add(rels, F.(i)*F.(i+1)*F.(i)*(F.(i+1)*F.(i)*F.(i+1))^-1); od;
  for i in [1..n-1] do for j in [i+2..n-1] do Add(rels, Comm(F.(i), F.(j))); od; od;
  return F/rels; end;;
out := "braid_fingerprint.log";;
for spec in [ [4, 7], [5, 6], [6, 6], [7, 7] ] do
  n := spec[1]; B := Braid(n);
  li := LowIndexSubgroupsFpGroup(B, spec[2]);
  AppendTo(out, "B_", n, ": subgroup classes of index <= ", spec[2], ": ", Length(li), "; per index ", List([1..spec[2]], k -> Number(li, s -> Index(B, s) = k)), "\n");
  for Q in [ [ "S3", SymmetricGroup(3) ], [ "A4", AlternatingGroup(4) ], [ "S4", SymmetricGroup(4) ], [ "A5", AlternatingGroup(5) ], [ "SL23", SL(2,3) ], [ "S5", SymmetricGroup(5) ], [ "PSL27", PSL(2,7) ], [ "PSL28", PSL(2,8) ], [ "PSL211", PSL(2,11) ] ] do
    if n <= 5 or Q[1] in ["S3", "S4", "S5"] then AppendTo(out, "   ", Q[1], ": ", Length(GQuotients(B, Q[2])), "\n"); fi;
  od;
od;
# per-index counts of the computed groups
for name in [ "cusp34b_full", "k45c3s1_full", "k56c4s2_full" ] do
  Read(Concatenation("G_", name, ".g"));
  k := 7; if name = "k45c3s1_full" or name = "k56c4s2_full" then k := 6; fi;
  li := LowIndexSubgroupsFpGroup(G, k);
  AppendTo(out, name, ": per index ", List([1..k], j -> Number(li, s -> Index(G, s) = j)), "\n");
od;
AppendTo(out, "done\n");
