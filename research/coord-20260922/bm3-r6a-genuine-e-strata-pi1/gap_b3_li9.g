F := FreeGroup("a","b");
a:=F.1;; b:=F.2;;
B3 := F / [ a*b*a*b^-1*a^-1*b^-1 ];
t := Runtime();
L := LowIndexSubgroupsFpGroup(B3, 9);
Print("B3 li9 count=", Length(L), " time=", Runtime()-t, "\n");
QUIT;
