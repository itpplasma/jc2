Read("pi1_tangent.gap");
F2:=FreeGroup("a","b","c","d");; AssignGeneratorVariables(F2);;
P:=F2/[a*b*a*(b*a*b)^-1, c*d*c*(d*c*d)^-1, Comm(a,c),Comm(a,d),Comm(b,c),Comm(b,d)];;
Print("low-index counts <=6: G_tan ",List([1..6],i->Number(LowIndexSubgroupsFpGroup(G,i),H->Index(G,H)=i)),
      " B3xB3 ",List([1..6],i->Number(LowIndexSubgroupsFpGroup(P,i),H->Index(P,H)=i)),"\n");
# Is the quotient by the cross commutators equal to G? Compare abelian invariants and index counts of G/<<[x0,x2]>>.
Q:=G/[Comm(G.1,G.3)];; Print("G/<<[x0,x2]>> counts ",List([1..6],i->Number(LowIndexSubgroupsFpGroup(Q,i),H->Index(Q,H)=i)),"\n");
QUIT;
