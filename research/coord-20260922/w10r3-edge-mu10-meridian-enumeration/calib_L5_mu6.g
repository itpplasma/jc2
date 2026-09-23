# Calibration oracle: L5 at mu=6, edge meridian cycle type 3-cycle + 3 fixed points (M=3, deg 6).
# Brute-force backtracking search (independent of the LowIndexSubgroupsFpGroup method that
# produced m6_L5.txt): fix g1, enumerate g2,g3 over the FULL conjugacy class (size 40, small
# enough not to need centralizer-orbit reduction), prune by relator1 (only needs g2,g3) first.
g1 := (1,2,3);;
cls := Filtered(SymmetricGroup(6), p -> CycleStructurePerm(p) = [,1]);;
Print("class size = ", Length(cls), "\n");
w1 := function(x1,x2,x3) return x2^-1*x2*x3*x2*x3*x2*x3*x2^-1*x3^-1*x2^-1*x3^-1*x2^-1; end;;
survivors12 := [];;
for x2 in cls do
  for x3 in cls do
    if w1(g1,x2,x3) = () then Add(survivors12, [x2,x3]); fi;
  od;
od;
Print("relator1 survivors (g2,g3 pairs) = ", Length(survivors12), "\n");
rels := function(x1,x2,x3) return [
  x2^-1*x2*x3*x2*x3*x2*x3*x2^-1*x3^-1*x2^-1*x3^-1*x2^-1,
  (x2*x3*x2^-1)^-1*x2*x3*x2*x3*x2*x3*x2*x3^-1*x2^-1*x3^-1*x2^-1*x3^-1*x2^-1,
  x1^-1*x2*x3*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2*x3^-1*x2^-1,
  x2^-1*x2*x3*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2*x3^-1*x2^-1*x1^-1*x2*x1*x2*x3*x2^-1*x1*x2*x3^-1*x2^-1*x1^-1*x2*x3^-1*x2^-1,
  (x2*x3*x2^-1)^-1*x2*x3*x2^-1*x1*x2*x3*x2^-1*x1*x2*x3^-1*x2^-1*x1^-1*x2*x3^-1*x2^-1,
  x1^-1*x2*x1*x2^-1,
  x2^-1*x2*x1*x2*x1^-1*x2^-1,
  (x2*x3*x2^-1)^-1*x2*x3*x2^-1,
]; end;;
sols := [];;
for p in survivors12 do
  x2 := p[1];; x3 := p[2];;
  ok := true;;
  for w in rels(g1,x2,x3) do
    if w <> () then ok := false; break; fi;
  od;
  if ok then
    Gr := Group(g1,x2,x3);;
    if IsTransitive(Gr, [1..6]) then
      Add(sols, [x2,x3,Size(Gr), StructureDescription(Gr)]);
    fi;
  fi;
od;
Print("DONE. transitive nonabelian solutions found = ", Length(sols), "\n");
for s in sols do
  Print("  g2=",s[1]," g3=",s[2]," |G|=",s[3]," struct=",s[4],"\n");
od;
QUIT;
