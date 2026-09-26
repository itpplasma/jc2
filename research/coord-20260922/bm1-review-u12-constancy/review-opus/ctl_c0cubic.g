f:=FreeGroup(2);; rels:=[f.1*f.2*f.1*f.2*f.1^-1*f.2^-1*f.1^-1*f.1^-1,f.1*f.2*f.1*f.2^-1*f.1^-1*f.2^-1];;
G:=f/rels;; P:=PresentationFpGroup(G,0);; TzGoGo(P);; H:=FpGroupPresentation(P);;
Print("ctl_c0cubic gens ", Length(GeneratorsOfGroup(H)), " rels ", RelatorsOfFpGroup(H), " abinv ", AbelianInvariants(G), "\n");
if Length(GeneratorsOfGroup(H))=2 then Print("  B3 test (xyx=yxy after TzGoGo): ", RelatorsOfFpGroup(H), "\n"); fi;
QUIT;
