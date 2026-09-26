# usage: gap -q --quitonbreak -c 'NAME:="m23"; P:=5 or 3 (torus type (2,P)); N:=6;' prod.g
Read(Concatenation("R_", NAME, ".g"));
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
Print(NAME, ": H1 ", AbelianInvariants(G), "; simplified gens ", Length(GeneratorsOfGroup(S)), "\n");
Print("rels ", RelatorsOfFpGroup(S), "\n");
Print("strand images ", List(GeneratorsOfGroup(G), g -> Image(iso, g)), " comp ", comp, "\n");
F := FreeGroup(4);; a1:=F.1;; b1:=F.2;; a2:=F.3;; b2:=F.4;;
tr := function(a, b) if P = 3 then return a*b*a/(b*a*b); else return a*b*a*b*a/(b*a*b*a*b); fi; end;;
H := F/[tr(a1,b1), tr(a2,b2), Comm(a1,a2), Comm(a1,b2), Comm(b1,a2), Comm(b1,b2)];;
cnt := function(K) local L; L := LowIndexSubgroupsFpGroup(K, N);
  return List([1..N], i -> Number(L, U -> Index(K, U) = i)); end;;
cG := cnt(S);; cH := cnt(H);;
Print("LI ", cG, " target T2", P, " x T2", P, ": ", cH, " equal ", cG = cH, "\n");
QUIT;
