f:=FreeGroup(3);; rels:=[f.1*f.1^-1,f.2*f.3*f.2*f.3^-1*f.2^-1*f.2^-1,f.2*f.3*f.2^-1*f.3^-1,f.1*f.2*f.3*f.2^-1*f.1*f.2*f.3^-1*f.2^-1*f.1^-1*f.1^-1,f.2*f.2^-1,f.2^-1*f.1*f.2*f.3*f.2^-1*f.1^-1*f.2*f.3^-1];;
G:=f/rels;; P:=PresentationFpGroup(G,0);; TzGoGo(P);; H:=FpGroupPresentation(P);;
Print("ctl_nodes3 gens ", Length(GeneratorsOfGroup(H)), " rels ", RelatorsOfFpGroup(H), " abinv ", AbelianInvariants(G), "\n");
if Length(GeneratorsOfGroup(H))=2 then Print("  B3 test (xyx=yxy after TzGoGo): ", RelatorsOfFpGroup(H), "\n"); fi;
QUIT;
