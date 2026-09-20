F := FreeGroup("g1","g2","g3");
g1 := F.1;
g2 := F.2;
g3 := F.3;
rels := [g1*g2*g3*g2*g3^-1*g2^-1*g1^-1*g1^-1, g1*g2*g3*g2^-1*g1^-1*g2^-1, g1*g3^-1];
G := F/rels;
