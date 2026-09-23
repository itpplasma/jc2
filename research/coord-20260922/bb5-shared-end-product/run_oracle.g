Read("oracle.g");;
for f in ["pi1_direct.gap", "pi1_oracle.gap"] do
  Read(f);; FF := FreeGroupOfFpGroup(G);;
  m1 := MappedWord(Product(List(dicwords[1][1], a -> GeneratorsOfGroup(FF)[AbsInt(a)]^SignInt(a)), One(FF)), GeneratorsOfGroup(FF), GeneratorsOfGroup(G));;
  m2 := MappedWord(Product(List(dicwords[2][1], a -> GeneratorsOfGroup(FF)[AbsInt(a)]^SignInt(a)), One(FF)), GeneratorsOfGroup(FF), GeneratorsOfGroup(G));;
  Print(f, " ", CrossTestN(G, m1, m2, 7), "\n");
od;
F2 := FreeGroup(4);; a:=F2.1;; b:=F2.2;; c:=F2.3;; d:=F2.4;;
P := F2/[a*b*a*b^-1*a^-1*b^-1, c*d*c*d*c*(d*c*d*c*d)^-1, Comm(a,c), Comm(a,d), Comm(b,c), Comm(b,d)];;
Print("abstract B3 x G(2,5) ", CrossTestN(P, P.1, P.3, 7), "\n");
QUIT;
