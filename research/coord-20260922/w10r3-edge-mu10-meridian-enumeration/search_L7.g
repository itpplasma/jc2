# L7 mu=10 exhaustive edge-rho search, reusing g1/cls/g2-orbit-reps from the L4 run.
g1 := (1,2,3,4,5);;
cls := Filtered(SymmetricGroup(10), p -> CycleStructurePerm(p) = [,,,1]);;
Read("reps_L4_g2.g");;
Print("g2 candidate reps = ", Length(reps), "\n");

ev := function(ext, x1, x2, x3)
  local gens, w, i, g, e;
  gens := [x1,x2,x3];;
  w := ();;
  i := 1;;
  while i <= Length(ext) do
    g := gens[ext[i]];; e := ext[i+1];;
    w := w * g^e;;
    i := i + 2;;
  od;
  return w;
end;;
rel1ext := [3,-1,2,-1,1,-1,2,1,1,1,2,1,3,1,2,-1,1,-1,2,1,1,1,2,1,3,1,2,-1,1,-1,2,1,1,1,2,1,3,-1,2,-1,1,-1,2,-1,1,1,2,1,3,-1,2,-1,1,-1,2,-1,1,1,2,1];;
rel2ext := [2,1,1,1,2,1,1,1,2,-1,1,-1,2,-1,1,-1];;
rel3ext := [3,-1,2,-1,1,-1,2,-1,1,-1,2,1,1,1,2,1,3,1,2,-1,1,-1,2,1,1,1,2,1];;

# rel2 needs only g1,g2: filter g2 candidates first.
g2ok := Filtered(reps, x2 -> ev(rel2ext, g1, x2, x2) = ());;
Print("g2 reps surviving relator2 (g1,g2 only) = ", Length(g2ok), "\n");

sols := [];;
for x2 in g2ok do
  for x3 in cls do
    if ev(rel1ext,g1,x2,x3) = () and ev(rel3ext,g1,x2,x3) = () then
      Gr := Group(g1,x2,x3);;
      if IsTransitive(Gr, [1..10]) then
        Add(sols, [x2, x3, Size(Gr)]);
      fi;
    fi;
  od;
od;
Print("DONE L7 mu=10. transitive nonabelian edge solutions found = ", Length(sols), "\n");
for s in sols do
  Print("  g2=",s[1]," g3=",s[2]," |Im|=",s[3],"\n");
od;
QUIT;
