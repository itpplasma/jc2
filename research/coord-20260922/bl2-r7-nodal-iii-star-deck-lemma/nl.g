# Nodal (L) stratum, b=2: quotient ZvK (bmq_b2.log) -> Gamma, RS kernel K (upstairs pi_1), local groups.
Fr := FreeGroup("g","f","e");; XX := GeneratorsOfGroup(Fr);; g:=XX[1];; f:=XX[2];; e:=XX[3];;
Act := function(v, s) local i, w; i := AbsInt(s); w := ShallowCopy(v);
  if s > 0 then w[i] := v[i]*v[i+1]*v[i]^-1; w[i+1] := v[i];
  else w[i] := v[i+1]; w[i+1] := v[i+1]^-1*v[i]*v[i+1]; fi; return w; end;
wd := function(w) local v, s; v := ShallowCopy(XX); for s in w do v := Act(v, s); od; return v; end;
LOOP := rec(n1:=[-2,2,2,2,2,2], v1:=[2,2,2,-2], n2:=[-2,-1,-2,-1,2,2,2,2,1,2,1,2], v2:=[2,1,1,-2], mut:=[-2,-2,1,1,2,2]);
LoopRels := Concatenation(List(RecNames(LOOP), k -> List([1..3], i -> wd(LOOP.(k))[i]*XX[i]^-1)));
CM := function(p,q) return p*q*p^-1*q^-1; end;
T2 := function(p,q) return (p*q)^2*(q*p)^-2; end;
# local pairs = wd(prefix) at the positions of the local twist
pn1 := wd([-2]){[2,3]};; pv1 := wd([2]){[2,3]};; pn2 := wd([-2,-1,-2,-1]){[2,3]};; pv2 := wd([2]){[1,2]};; pmu := wd([-2,-2]){[1,2]};;
Print("pairs n1 ",pn1," v1 ",pv1," n2 ",pn2," v2 ",pv2," mut ",pmu,"\n");
LocRels := [T2(pn1[1],pn1[2]), CM(pv1[1],pv1[2]), T2(pn2[1],pn2[2]), CM(pv2[1],pv2[2]), CM(pmu[1],pmu[2])];
Prof := function(H, n) local L, c, U; L := LowIndexSubgroupsFpGroup(H, n); c := List([1..n], i->0);
  for U in L do c[Index(H,U)] := c[Index(H,U)]+1; od; return c; end;
GGL := Fr/Concatenation(LoopRels,[e^2]);; GGP := Fr/Concatenation(LocRels,[e^2]);;
Print("prof Gamma/e^2 loop ",Prof(GGL,8),"\nprof Gamma/e^2 local ",Prof(GGP,8),"\n");
G0 := Fr/LoopRels;; Print("Gamma (no e^2) simplified: ", RelatorsOfFpGroup(SimplifiedFpGroup(G0)),"\n");
hom := GroupHomomorphismByImages(GGL, CyclicGroup(IsPermGroup,2), GeneratorsOfGroup(GGL), [(),(),(1,2)]);;
K := Kernel(hom);; gl := GeneratorsOfGroup(GGL);;
iso := IsomorphismFpGroupByGenerators(K, [gl[2], gl[3]*gl[2]*gl[3], gl[1], gl[3]*gl[1]*gl[3]]);;
PK := Range(iso);; S := SimplifiedFpGroup(PK);;
Print("upstairs K: gens a0=f,a1=efe,b0=g,b1=ege; H1(K)=",AbelianInvariants(PK)," simplified rels ",RelatorsOfFpGroup(S),"\n");
Print("is K abelian (check commutators in index<=6 quotients) prof(K,6)=",Prof(PK,6),"\n");
QUIT;
