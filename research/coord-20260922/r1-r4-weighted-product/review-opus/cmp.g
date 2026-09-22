# usage: gap -q -c 'NAME:="cusp"; TGT:="<a,b|aba=bab>" as fp group H; N:=6;' cmp.g
Read(Concatenation("R_", NAME, ".g"));
S := Range(IsomorphismSimplifiedFpGroup(G));;
cnt := function(H) local L; L := LowIndexSubgroupsFpGroup(H, N);
  return List([1..N], i -> Number(L, K -> Index(H, K) = i)); end;;
Print(NAME, ": H1 ", AbelianInvariants(G), " vs ", AbelianInvariants(H), "; gens ", Length(GeneratorsOfGroup(S)),
      "; rels ", RelatorsOfFpGroup(S), "\n");
cG := cnt(S);; cH := cnt(H);;
Print("  LI ", cG, " target ", cH, " equal ", cG = cH, "\n");
QUIT;
