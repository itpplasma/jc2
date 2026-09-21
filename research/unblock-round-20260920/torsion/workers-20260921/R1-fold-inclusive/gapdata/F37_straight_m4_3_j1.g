# F37_straight_m4_3 j0=1: G = F_3/<<g.beta=g>>; chain subgroups (fold-inclusive)
FG := FreeGroup(3);; g1 := FG.1;; g2 := FG.2;; g3 := FG.3;;
rels := [g1*g2*g3*g2^-1*g1*g2*g3^-1*g2^-1*g1^-1*g1^-1, g2*g2^-1, g2^-1*g1*g2*g3*g2^-1*g1^-1*g2*g3^-1, g1*g2*g1*g2^-1*g1^-1*g1^-1, g1*g2*g1^-1*g2^-1, g3*g3^-1, g1*g1^-1, g2*g3*g2*g3^-1*g2^-1*g2^-1, g2*g3*g2^-1*g3^-1, g1*g2*g3*g2^-1*g1*g2*g3*g2^-1*g1^-1*g2*g3^-1*g2^-1*g1^-1*g1^-1, g2*g2^-1, g2^-1*g1*g2*g3*g2^-1*g1*g2*g3^-1*g2^-1*g1^-1*g2*g3^-1, g1*g2*g1*g2^-1*g1^-1*g1^-1, g1*g2*g1^-1*g2^-1, g3*g3^-1, g1*g1^-1, g2*g3*g2^-1*g2^-1, g2*g3^-1, g1*g1^-1, g2*g3*g2*g3^-1*g2^-1*g2^-1, g2*g3*g2^-1*g3^-1];;
G := FG / rels;;
gens := GeneratorsOfGroup(G);; G1 := gens[1];; G2 := gens[2];; G3 := gens[3];;
imG := function(w) return MappedWord(w, GeneratorsOfGroup(FG), gens); end;;
H_all := [g1*g2*g3*g2^-1*g1^-1, g1*g2*g3^-1*g2^-1*g1*g2*g3*g2^-1*g1^-1, g2, g2*g3*g2^-1];;
H_badthru := [g1*g2*g3*g2^-1*g1^-1, g1*g2*g3^-1*g2^-1*g1*g2*g3*g2^-1*g1^-1];;
H_badonly := [g1*g2*g3*g2^-1*g1^-1, g1*g2*g3^-1*g2^-1*g1*g2*g3*g2^-1*g1^-1];;
foldfac := [[g2, g2*g3*g2^-1]];;
badfac := [[g1*g2*g3*g2^-1*g1^-1, g1*g2*g3^-1*g2^-1*g1*g2*g3*g2^-1*g1^-1]];;
kinds := ["node", "node", "node", "bad", "node", "fold", "node"];; order := [4, 6];;
