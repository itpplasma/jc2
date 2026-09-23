# Reviewer oracle at 27e0^2=-1, x-projection, own tracker (my_D-3_x.g). Generators X1..X4 = base
# strands left->right, curves [C2,C1,C2,C1]. Local words read as standard loops at a fibre near each
# critical value: tangent x=0 (X2,X4); node x=-3/4 (C2 X3, C1 X3 X1^-1 X2 X1 X3^-1); cusp x=-2/3 (X1,X3);
# triple x=-1 (C1 X4, C2 X4X3X1X3^-1X4^-1, C1 X4X3X2X3^-1X4^-1).
Read("my_D-3_x.g");
W := t -> AssocWordByLetterRep(FamilyObj(F.1), t);
Prof := function(G, N) local L; L := LowIndexSubgroupsFpGroup(G, N);
  return List([1..N], n -> Number(L, H -> Index(G,H)=n)); end;
Xg := GeneratorsOfGroup(F);
Gl := F / List(rels, W);
t := List(loc[1][3], W); nd := List(loc[2][3], W); cu := List(loc[3][3], W); tr := List(loc[4][3], W);
c := tr[3]*tr[2]*tr[1];   # boundary loop: right-to-left product in this convention
lm := [t[1]/t[2], Comm(nd[1],nd[2]), cu[1]*cu[2]*cu[1]/(cu[2]*cu[1]*cu[2])] ;
Append(lm, List(tr, g -> Comm(g, c)));
Gm := F / lm;
Print("G_loop profile to 5:  ", Prof(Gl,5), " H1 ", AbelianInvariants(Gl), "\n");
Print("G_local profile to 5: ", Prof(Gm,5), " H1 ", AbelianInvariants(Gm), "\n");
# each loop relator vs local-model group, by coset action images up to index 5 (evidence only)
# (OB) quotient: commutators of meridians of distinct branches at the triple point
Q := F / Concatenation(lm, [Comm(tr[1],tr[2]), Comm(tr[2],tr[3]), Comm(tr[1],tr[3])]);
Print("Q profile to 5: ", Prof(Q,5), "   (author: [1,3,5,9,7,28])\n");
# the hand argument, checked as identities in the free group:
M := Xg[4];
Print("g1 = X2^((X4 X3)^-1): ", tr[3] = Xg[2]^((M*Xg[3])^-1), "  h = X1^((M X3)^-1): ",
      tr[2] = Xg[1]^((Xg[4]*Xg[3])^-1), "\n");
Print("node pair = (X3, (X2^X1)^(X3^-1)): ", nd[1] = Xg[3] and nd[2] = (Xg[2]^Xg[1])^(Xg[3]^-1), "\n");
Cnt := function(G, N, p, q) local L, gq; L := LowIndexSubgroupsFpGroup(G, N); gq := GeneratorsOfGroup(G);
  return Number(L, H -> Image(FactorCosetAction(G,H), MappedWord(p, GeneratorsOfGroup(F), gq)) <>
                       Image(FactorCosetAction(G,H), MappedWord(q, GeneratorsOfGroup(F), gq))); end;
Q1 := F / Concatenation(List(rels, W), [Comm(tr[2],tr[3])]);   # only [g1,h], as in the proof
Print("#rho (index<=5) with g0<>g1 images: G_loop ", Cnt(Gl,5,tr[1],tr[3]), ", G_loop/<<[g1,h]>> ",
      Cnt(Q1,5,tr[1],tr[3]), "\n");
QUIT;
