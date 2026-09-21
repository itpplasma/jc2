# RT35b_straight_50_m37 j0=1: G = F_5/<<g.beta=g>>; chain subgroups (fold-inclusive)
FG := FreeGroup(5);; g1 := FG.1;; g2 := FG.2;; g3 := FG.3;; g4 := FG.4;; g5 := FG.5;;
rels := [g1*g1^-1, g2*g2^-1, g3*g4*g3*g4^-1*g3^-1*g3^-1, g3*g4*g3^-1*g4^-1, g5*g5^-1, g1*g1^-1, g2*g2^-1, g3*g5*g3*g5^-1*g3^-1*g3^-1, g3*g5*g3^-1*g5^-1*g4*g5*g3*g5^-1*g3^-1*g4^-1, g3*g5*g3^-1*g5^-1, g1*g1^-1, g2*g5^-1*g4*g5*g2^-1*g2^-1, g2*g5^-1*g4^-1*g5*g3*g5^-1*g4*g5*g2^-1*g3^-1, g2*g5^-1*g4^-1*g5*g4*g5*g2*g5^-1*g4^-1*g5^-1*g4*g5*g2^-1*g4^-1, g2*g5^-1*g4^-1*g5*g4*g5*g2^-1*g5^-1, g1*g1^-1, g2*g2^-1, g3*g3^-1, g4*g5*g4*g5*g4^-1*g5^-1*g4^-1*g4^-1, g4*g5*g4*g5^-1*g4^-1*g5^-1, g1*g2*g3*g4*g5*g4^-1*g3^-1*g2^-1*g1^-1*g1^-1, g2*g2^-1, g3*g3^-1, g4*g4^-1, g4^-1*g3^-1*g2^-1*g1*g2*g3*g4*g5^-1, g1*g2*g3*g2^-1*g1*g2*g3*g2^-1*g1^-1*g2*g3^-1*g2^-1*g1^-1*g1^-1, g2*g2^-1, g2^-1*g1*g2*g3*g2^-1*g1*g2*g3^-1*g2^-1*g1^-1*g2*g3^-1, g4*g4^-1, g5*g5^-1];;
G := FG / rels;;
gens := GeneratorsOfGroup(G);; G1 := gens[1];; G2 := gens[2];; G3 := gens[3];; G4 := gens[4];; G5 := gens[5];;
imG := function(w) return MappedWord(w, GeneratorsOfGroup(FG), gens); end;;
H_all := [g1*g2*g3*g4*g5*g4^-1*g3^-1*g2^-1*g1^-1, g1*g2*g3*g4*g5^-1*g4^-1*g3^-1*g2^-1*g1*g2*g3*g4*g5*g4^-1*g3^-1*g2^-1*g1^-1, g2*g3*g4*g3^-1*g2^-1, g2*g3*g4*g5*g4^-1*g3^-1*g2^-1, g2*g3*g4*g3^-1*g2^-1, g2*g3*g5*g2*g5^-1*g3^-1*g2^-1, g1*g2*g3*g2^-1*g1^-1, g1*g2*g3^-1*g2^-1*g1*g2*g3*g2^-1*g1^-1];;
H_badthru := [g2*g3*g4*g3^-1*g2^-1, g2*g3*g4*g5*g4^-1*g3^-1*g2^-1, g1*g2*g3*g2^-1*g1^-1, g1*g2*g3^-1*g2^-1*g1*g2*g3*g2^-1*g1^-1];;
H_badonly := [g1*g2*g3*g2^-1*g1^-1, g1*g2*g3^-1*g2^-1*g1*g2*g3*g2^-1*g1^-1];;
foldfac := [[g1*g2*g3*g4*g5*g4^-1*g3^-1*g2^-1*g1^-1, g1*g2*g3*g4*g5^-1*g4^-1*g3^-1*g2^-1*g1*g2*g3*g4*g5*g4^-1*g3^-1*g2^-1*g1^-1], [g2*g3*g4*g3^-1*g2^-1, g2*g3*g5*g2*g5^-1*g3^-1*g2^-1]];;
badfac := [[g2*g3*g4*g3^-1*g2^-1, g2*g3*g4*g5*g4^-1*g3^-1*g2^-1], [g1*g2*g3*g2^-1*g1^-1, g1*g2*g3^-1*g2^-1*g1*g2*g3*g2^-1*g1^-1]];;
kinds := ["node", "node", "fold", "bad", "fold", "bad"];; order := [5, 4, 3, 6];;
