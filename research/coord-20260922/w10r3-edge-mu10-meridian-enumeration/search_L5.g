# L5 mu=10 exhaustive edge-rho search, same g1/cls/g2-orbit-reps as L4/L7.
# Presentation source: research/coord-20260922/r3-tube-generation/review-opus/pres_L5.g
# (named-generator FreeGroup presentation of the same L5 curve, independently sourced from
# the sg2.sage / review-opus computation, not from export_presentation.sage).
g1 := (1,2,3,4,5);;
cls := Filtered(SymmetricGroup(10), p -> CycleStructurePerm(p) = [,,,1]);;
Read("reps_L4_g2.g");;
Print("g2 candidate reps = ", Length(reps), "\n");

# relators only needing g1,g2 (rels[6],[7] of pres_L5.g, 0-indexed skip trivial rels[0]):
a12 := function(x1,x2) return x1^-1*x2*x1*x2^-1; end;;
b12 := function(x1,x2) return x2^-1*x2*x1*x2*x1^-1*x2^-1; end;;
g2ok := Filtered(reps, x2 -> a12(g1,x2) = () and b12(g1,x2) = ());;
Print("g2 reps surviving g1,g2-only relators = ", Length(g2ok), "\n");

# relators only needing g2,g3 (rels[1],[2]):
w1 := function(x2,x3) return x2^-1*x2*x3*x2*x3*x2*x3*x2^-1*x3^-1*x2^-1*x3^-1*x2^-1; end;;
w2 := function(x2,x3) return (x2*x3*x2^-1)^-1*x2*x3*x2*x3*x2*x3*x2*x3^-1*x2^-1*x3^-1*x2^-1*x3^-1*x2^-1; end;;

# relators needing all three (rels[3],[4],[5]):
w3 := function(x1,x2,x3) return x1^-1*x2*x3*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2*x3^-1*x2^-1; end;;
w4 := function(x1,x2,x3)
  return x2^-1*x2*x3*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2*x3^-1*x2^-1*x1^-1*x2*x1*x2*x3*x2^-1*x1*x2*x3^-1*x2^-1*x1^-1*x2*x3^-1*x2^-1;
end;;
w5 := function(x1,x2,x3)
  return (x2*x3*x2^-1)^-1*x2*x3*x2^-1*x1*x2*x3*x2^-1*x1*x2*x3^-1*x2^-1*x1^-1*x2*x3^-1*x2^-1;
end;;

sols := [];;
cnt12 := 0;;
for x2 in g2ok do
  for x3 in cls do
    if w1(x2,x3) = () and w2(x2,x3) = () then
      cnt12 := cnt12 + 1;;
      if w3(g1,x2,x3) = () and w4(g1,x2,x3) = () and w5(g1,x2,x3) = () then
        Gr := Group(g1,x2,x3);;
        if IsTransitive(Gr, [1..10]) then
          Add(sols, [x2, x3, Size(Gr)]);
        fi;
      fi;
    fi;
  od;
od;
Print("relator(g2,g3)-only survivors = ", cnt12, "\n");
Print("DONE L5 mu=10. transitive nonabelian edge solutions found = ", Length(sols), "\n");
for s in sols do
  Print("  g2=",s[1]," g3=",s[2]," |Im|=",s[3],"\n");
od;
QUIT;
