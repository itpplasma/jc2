# R295_straight_1d3_1d5 j0=1: G = F_5/<<g.beta=g>>; chain subgroups (fold-inclusive)
FG := FreeGroup(5);; g1 := FG.1;; g2 := FG.2;; g3 := FG.3;; g4 := FG.4;; g5 := FG.5;;
rels := [g1*g3*g4*g3^-1*g1^-1*g1^-1, g1*g3*g4^-1*g3^-1*g2*g3*g4*g3^-1*g1^-1*g2^-1, g3*g3^-1, g3^-1*g1*g3*g4^-1, g5*g5^-1, g1*g1^-1, g2*g3*g2*g3^-1*g2^-1*g2^-1, g2*g3*g2^-1*g3^-1, g4*g4^-1, g5*g5^-1, g1*g1^-1, g2*g4*g2*g4*g2^-1*g4^-1*g2^-1*g2^-1, g2*g4*g2*g4^-1*g2^-1*g4^-1*g3*g4*g2*g4*g2^-1*g4^-1*g2^-1*g3^-1, g2*g4*g2*g4^-1*g2^-1*g4^-1, g5*g5^-1, g1*g1^-1, g2*g5*g2*g5^-1*g2^-1*g2^-1, g2*g5*g2^-1*g5^-1*g3*g5*g2*g5^-1*g2^-1*g3^-1, g2*g5*g2^-1*g5^-1*g4*g5*g2*g5^-1*g2^-1*g4^-1, g2*g5*g2^-1*g5^-1, g1*g1^-1, g2*g2^-1, g3*g3^-1, g4*g5*g4*g5*g4^-1*g5^-1*g4^-1*g4^-1, g4*g5*g4*g5^-1*g4^-1*g5^-1, g1*g1^-1, g2*g2^-1, g3*g4*g5*g4^-1*g3*g4*g5^-1*g4^-1*g3^-1*g3^-1, g4*g4^-1, g4^-1*g3*g4*g5*g4^-1*g3^-1*g4*g5^-1, g1*g1^-1, g2*g2^-1, g3*g4*g3*g4*g3^-1*g4^-1*g3^-1*g3^-1, g3*g4*g3*g4^-1*g3^-1*g4^-1, g5*g5^-1];;
G := FG / rels;;
gens := GeneratorsOfGroup(G);; G1 := gens[1];; G2 := gens[2];; G3 := gens[3];; G4 := gens[4];; G5 := gens[5];;
imG := function(w) return MappedWord(w, GeneratorsOfGroup(FG), gens); end;;
H_all := [g1*g3*g4*g3^-1*g1^-1, g1*g3*g4^-1*g3^-1*g1*g3*g4*g3^-1*g1^-1, g3*g4*g3^-1, g3*g4^-1*g2*g4*g3^-1, g3*g4*g3^-1, g3*g5*g3^-1, g3, g3*g4*g3^-1];;
H_badthru := [g3*g4*g3^-1, g3*g4^-1*g2*g4*g3^-1, g3*g4*g3^-1, g3*g5*g3^-1, g3, g3*g4*g3^-1];;
H_badonly := [];;
foldfac := [[g1*g3*g4*g3^-1*g1^-1, g1*g3*g4^-1*g3^-1*g1*g3*g4*g3^-1*g1^-1]];;
badfac := [[g3*g4*g3^-1, g3*g4^-1*g2*g4*g3^-1], [g3*g4*g3^-1, g3*g5*g3^-1], [g3, g3*g4*g3^-1]];;
kinds := ["fold", "node", "bad", "node", "bad", "node", "bad"];; order := [1, 3, 5, 7];;
