F:=FreeGroup("a","b");; a:=F.1;; b:=F.2;; G:=F/[a*b*a*(b*a*b)^-1];;
ws:=[b^-1,a^-1*b^-1*a,a^-1*b^-1*a,a^-1,b*a^-1*b^-1,b*a*b^-1*a^-1*b^-1];;
H:=Subgroup(G, List(ws, w->MappedWord(w,[a,b],GeneratorsOfGroup(G))));;
Print("index of H in B3 = ", Index(G,H), "\n");
QUIT;
