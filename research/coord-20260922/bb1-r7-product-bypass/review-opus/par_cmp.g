P := FreeGroup(3);; p := GeneratorsOfGroup(P);;
PG := P / [Comm(p[1],p[2]), Comm(p[1],p[3]), p[2]*p[3]*p[2]*(p[3]*p[2]*p[3])^-1];;
L := LowIndexSubgroupsFpGroup(PG, 6);; Print("T23xZ low index 1..6 ", List([1..6], i -> Number(L, K -> Index(PG, K) = i)), "\n");
QUIT;
