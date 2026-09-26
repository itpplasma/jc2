# Try to exhibit x1 central in G6 (e0^2=-2/27) by Tietze moves after substituting w = x0*x2
F := FreeGroup("x0","x1","x2"); x0:=F.1; x1:=F.2; x2:=F.3;
rels := [x2^-1*x0^-1*x1*x0*x2*x1^-1, x2^-1*x0^-1*x2^-1*x0*x2*x1^-1*x0*x1, x0*x1*x0^-1*x1^-1*x0*x1^-1*x0^-1*x1, x2*x0*x1^-1*x0^-1*x2^-1*x0*x1*x0^-1, x1*x0^-1*x2*x0*x2^2*x0^-1*x2^-1*x1^-1*x0^-1];
G := F/rels;
P := PresentationFpGroup(G); TzOptions(P).printLevel := 0;
TzGoGo(P); Print("TzGoGo: ", TzRelators(P), "\n");
# test: adding [x1,x0] must not change the low-index profile (evidence only), and compute the quotient
Q := F/Concatenation(rels, [Comm(x1,x0), Comm(x1,x2)]);
PQ := PresentationFpGroup(Q); TzOptions(PQ).printLevel := 0; TzGoGo(PQ); Print("quotient by centrality: ", TzRelators(PQ), "\n");
QUIT;
