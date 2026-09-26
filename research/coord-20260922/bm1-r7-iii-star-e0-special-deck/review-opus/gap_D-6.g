# Reviewer oracle at 27e0^2=-2, x-projection, own tracker (my_D-6_x.g). X1..X4 curves [C2,C1,C2,C1].
# tangent x=0 (X2,X4); self-node x=-1 (X4, X4X3X2X3^-1X4^-1); mutual node x=-25/24 (X4, X4X3X1X3^-1X4^-1);
# D5 x=-2/3 (C2 X1, C2 X3, C1 X3X2X3^-1).
Read("my_D-6_x.g");
W := t -> AssocWordByLetterRep(FamilyObj(F.1), t);
Prof := function(G, N) local L; L := LowIndexSubgroupsFpGroup(G, N);
  return List([1..N], n -> Number(L, H -> Index(G,H)=n)); end;
Gl := F / List(rels, W);
Print("G_loop profile to 5: ", Prof(Gl,5), " H1 ", AbelianInvariants(Gl), "\n");
d5 := List(loc[4][3], W); sn := List(loc[2][3], W);
Q := F / Concatenation(List(rels, W), [Comm(d5[3], d5[1]), Comm(d5[3], d5[2])]);
gq := GeneratorsOfGroup(Q); L := LowIndexSubgroupsFpGroup(Q, 5);
bad := Number(L, H -> Image(FactorCosetAction(Q,H), MappedWord(sn[1], GeneratorsOfGroup(F), gq)) <>
                      Image(FactorCosetAction(Q,H), MappedWord(sn[2], GeneratorsOfGroup(F), gq)));
Print("Q profile to 5: ", List([1..5], n -> Number(L, H -> Index(Q,H)=n)), " #rho with self-node images unequal: ", bad, "\n");
# negative control: without the (OB) commutators
L := LowIndexSubgroupsFpGroup(Gl, 5); gq := GeneratorsOfGroup(Gl);
bad := Number(L, H -> Image(FactorCosetAction(Gl,H), MappedWord(sn[1], GeneratorsOfGroup(F), gq)) <>
                      Image(FactorCosetAction(Gl,H), MappedWord(sn[2], GeneratorsOfGroup(F), gq)));
Print("control G_loop: #rho with self-node images unequal: ", bad, "\n");
QUIT;
