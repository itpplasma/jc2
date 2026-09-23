F := FreeGroup("x1","x2");
x1:=F.1;; x2:=F.2;;
G := F / [ x1^2*x2^-3*x1, x2*x1^-1*x2^-1*x1^-1*x2*x1 ];
t := Runtime();
L := LowIndexSubgroupsFpGroup(G, 9);
Print("li9 count=", Length(L), " time=", Runtime()-t, "\n");
QUIT;
