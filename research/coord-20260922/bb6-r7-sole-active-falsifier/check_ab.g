F := FreeGroup("a","b");; a:=F.1;; b:=F.2;;
G1 := F / [a*b*a*(b*a*b)^-1];;
G2 := F / [a*b*a*b*a*(b*a*b*a*b)^-1];;
Print("G1 (trefoil) abelian invariants: ", AbelianInvariants(G1), "\n");
Print("G2 ((2,5)-torus) abelian invariants: ", AbelianInvariants(G2), "\n");
QUIT;
