# L4 mu=10 exhaustive edge-rho search (steps 3-4 of the method).
g1 := (1,2,3,4,5);;
cls := Filtered(SymmetricGroup(10), p -> CycleStructurePerm(p) = [,,,1]);;
Read("reps_L4_g2.g");;
Print("g2 orbit reps = ", Length(reps), "\n");

w1 := function(x2,x3)
  return x3*x2*x3*x2*x3*x2*x3*x2^-1*x3^-1*x2^-1*x3^-1*x2^-1*x3^-1*x2^-1;
end;;
w2 := function(x1,x2,x3)
  return x3^-1*x2^-1*x3^-1*x2^-1*x1*x2*x3*x2;
end;;
w3 := function(x1,x2,x3)
  return x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2;
end;;

survivors := [];;
for x2 in reps do
  for x3 in cls do
    if w1(x2,x3) = () then Add(survivors, [x2,x3]); fi;
  od;
od;
Print("relator1 survivors (over g2 reps x full g3 class) = ", Length(survivors), "\n");

sols := [];;
for p in survivors do
  x2 := p[1];; x3 := p[2];;
  if w2(g1,x2,x3) = () and w3(g1,x2,x3) = () then
    Gr := Group(g1,x2,x3);;
    if IsTransitive(Gr, [1..10]) then
      Add(sols, [x2, x3, Size(Gr), IsSimpleGroup(Gr)]);
    fi;
  fi;
od;
Print("DONE L4 mu=10. transitive nonabelian edge solutions found = ", Length(sols), "\n");
for s in sols do
  Print("  g2=",s[1]," g3=",s[2]," |Im|=",s[3]," simple=",s[4],"\n");
od;
QUIT;
