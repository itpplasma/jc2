# Upstairs ZvK group from LOOPS (read from up_*.g), both Hurwitz conventions; profile, H1, simplified relators.
Fr := FreeGroup(4);; XG := GeneratorsOfGroup(Fr);;
Act := function(v, s, cv) local i, w; i := AbsInt(s); w := ShallowCopy(v);
  if (s > 0) = (cv = 1) then w[i] := v[i]*v[i+1]*v[i]^-1; w[i+1] := v[i];
  else w[i] := v[i+1]; w[i+1] := v[i+1]^-1*v[i]*v[i+1]; fi; return w; end;
Ap := function(word, cv) local v, s; v := ShallowCopy(XG); for s in word do v := Act(v, s, cv); od; return v; end;
Prof := function(H, n) local L, c, U; L := LowIndexSubgroupsFpGroup(H, n); c := List([1..n], i->0);
  for U in L do c[Index(H,U)] := c[Index(H,U)]+1; od; return c; end;
Run := function(file) local cv, R, b, v, i, G, S;
  Read(file);
  for cv in [1,2] do R := [];
    for b in LOOPS do v := Ap(b, cv); for i in [1..4] do Add(R, v[i]*XG[i]^-1); od; od;
    G := Fr/R; S := SimplifiedFpGroup(G);
    Print(file," conv ",cv," H1=",AbelianInvariants(G)," gens ",Length(GeneratorsOfGroup(S))," rels ",RelatorsOfFpGroup(S)," prof6=",Prof(G,6),"\n");
  od; end;
Run("up_b2_e0.g"); Run("up_b13_e25.g");
QUIT;
