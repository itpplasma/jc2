# Low-index profiles (number of conjugacy classes of subgroups of index n, n<=7)
Prof := function(G, N) return List([1..N], n -> Number(LowIndexSubgroupsFpGroup(G, n), H -> Index(G,H)=n)); end;
F := FreeGroup("x0","x1","x2"); x0:=F.1; x1:=F.2; x2:=F.3;
# Z x B3 reference
ZB := F / [Comm(x0,x1), Comm(x0,x2), x1*x2*x1*(x2*x1*x2)^-1];
# e0=1, x-projection (zvk_e1_x.log)
G1 := F / [x1*x0*x1^-1*x0^-1, x2*x0*x2^-1*x0^-1, x2*x1*x2*x1^-1*x2^-1*x1^-1];
# e0=1, eps=3/7 (zvk_e1_eps3d7.log)
G2 := F / [x0*x1^-1*x0^-1*x1, x2^-1*x1*x2*x1^-1, x2*x0*x2*x0^-1*x2^-1*x0^-1];
# e0=0 control (zvk_e0_eps0.log) = stratum (L)
G0 := F / [x0^-1*x2^-1*x1^-1*x2*x0*x2^-1*x1*x2, x0*x2*x1*x2^-1*x0^-1*x2*x1^-1*x2^-1, x1*x2*x1*x2^-1*x1^-1*x2*x1^-1*x2^-1, x0^-1*x1*x2*x1^-1*x0*x2*x1^-1*x0^-1*x1*x2^-1, x0*x1*x2*x1^-1*x0^-1*x2^-1*x1^-1*x0^-1*x1*x2, x1^-1*x0*x1*x2*x1^-1*x0*x1*x2^-1*x1^-1*x0^-1*x1*x2^-1];
Print("ZxB3   ", Prof(ZB,7), "\n");
Print("e0=1 x ", Prof(G1,7), "\n");
Print("e0=1 sh", Prof(G2,7), "\n");
Print("e0=0 x ", Prof(G0,7), "\n");
# e0=0: is the C1 meridian x1 central?  find a transitive perm rep with [x1,x0]<>1 or [x1,x2]<>1
found := false;
for n in [2..7] do
  for H in LowIndexSubgroupsFpGroup(G0, n) do
    if Index(G0,H)=n and not found then
      hom := FactorCosetAction(G0, H);
      g := List(GeneratorsOfGroup(G0), u -> Image(hom,u));
      if Comm(g[2],g[1])<>() or Comm(g[2],g[3])<>() then
        Print("e0=0: C1 meridian x1 NOT central, witness index ", n, ": ", g, "\n"); found := true;
      fi;
    fi;
  od;
od;
QUIT;
