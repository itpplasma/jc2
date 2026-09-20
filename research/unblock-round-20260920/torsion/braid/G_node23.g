F := FreeGroup("g1","g2");
g1 := F.1;
g2 := F.2;
rels := [g1*g2*g1^-1*g1^-1, g1*g2^-1, g1*g2*g1*g2^-1*g1^-1*g1^-1, g1*g2*g1^-1*g2^-1];
G := F/rels;
