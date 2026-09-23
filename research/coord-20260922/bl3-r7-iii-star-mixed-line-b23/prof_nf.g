# Profiles and C1-meridian centrality at the genuine exceptional points (C1 meridian = x1 per Sage dict)
Prof := function(G, N) return List([1..N], n -> Number(LowIndexSubgroupsFpGroup(G, n), H -> Index(G,H)=n)); end;
F := FreeGroup("x0","x1","x2"); x0:=F.1; x1:=F.2; x2:=F.3;
Witness := function(G, name)
  local n, H, hom, g;
  for n in [2..7] do
    for H in LowIndexSubgroupsFpGroup(G, n) do
      if Index(G,H)=n then
        hom := FactorCosetAction(G, H);
        g := List(GeneratorsOfGroup(G), u -> Image(hom,u));
        if Comm(g[2],g[1])<>() or Comm(g[2],g[3])<>() then
          Print(name, ": C1 meridian x1 NOT central, witness index ", n, ": ", g, "\n"); return;
        fi;
      fi;
    od;
  od;
  Print(name, ": no witness to index 7\n");
end;
G3 := F / [x2*x1^-1*x0^-1*x2^-1*x0^-1*x1*x2*x0, x1*x2*x0*x1*x2*x1^-1*x0^-1*x2^-1*x1^-1*x0^-1, x0*x1*x0^-1*x1*x2*x1^-1*x0*x1^-1*x0^-1*x2^-1, x1*x2*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1*x2^-1*x1^-1*x0^-1];
G6 := F / [x2^-1*x0^-1*x1*x0*x2*x1^-1, x2^-1*x0^-1*x2^-1*x0*x2*x1^-1*x0*x1, x0*x1*x0^-1*x1^-1*x0*x1^-1*x0^-1*x1, x2*x0*x1^-1*x0^-1*x2^-1*x0*x1*x0^-1, x1*x0^-1*x2*x0*x2^2*x0^-1*x2^-1*x1^-1*x0^-1];
Print("e0^2=-1/27 ", Prof(G3,7), "\n"); Witness(G3, "e0^2=-1/27");
Print("e0^2=-2/27 ", Prof(G6,7), "\n"); Witness(G6, "e0^2=-2/27");
QUIT;
