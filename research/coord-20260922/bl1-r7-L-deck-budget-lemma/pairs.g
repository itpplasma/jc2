# Test 4 Hurwitz conventions: build Gamma (quotient curve), orbifold Z/2 on L0, index-2 kernel = pi_1(C^2 - C u D_L),
# compare transitive-class profile with bb6 L_c1.g.
BR := [ [2,2,2,2,2,2], [-2,-1,-2,-1,2,2,2,2,1,2,1,2], [2,1,1,-2], [-2,-2,1,1,2,2] ];
Fr := FreeGroup("xg","xf","x0");; XX := GeneratorsOfGroup(Fr);;
Act := function(v, s, cv)  # apply sigma_|s|^sign(s) to tuple v
  local i, w;
  i := AbsInt(s); w := ShallowCopy(v);
  if cv = 1 then
    if s > 0 then w[i] := v[i]*v[i+1]*v[i]^-1; w[i+1] := v[i];
    else w[i] := v[i+1]; w[i+1] := v[i+1]^-1*v[i]*v[i+1]; fi;
  else
    if s > 0 then w[i] := v[i+1]; w[i+1] := v[i+1]^-1*v[i]*v[i+1];
    else w[i] := v[i]*v[i+1]*v[i]^-1; w[i+1] := v[i]; fi;
  fi;
  return w;
end;
Build := function(cv, rev)
  local rels, b, v, s, word, G, Gb, h, K;
  rels := [];
  for b in BR do
    word := b; if rev then word := Reversed(b); fi;
    v := ShallowCopy(XX);
    for s in word do v := Act(v, s, cv); od;
    Append(rels, List([1..3], i -> v[i]*XX[i]^-1));
  od;
  G := Fr/rels;
  Gb := Fr/Concatenation(rels, [XX[3]^2]);
  h := GroupHomomorphismByImages(Gb, SymmetricGroup(2), GeneratorsOfGroup(Gb), [(),(),(1,2)]);
  K := Kernel(h);
  return [G, Gb, K];
end;
r := Build(1, false); Gb := r[2]; K := r[3];
gb := GeneratorsOfGroup(Gb); xg:=gb[1]; xf:=gb[2]; x0:=gb[3];
wd := function(w) local v, s; v := ShallowCopy(gb); for s in w do v := Act(v, s, 1); od; return v; end;
inv := w -> Reversed(-w);
T := List(LowIndexSubgroupsFpGroup(Gb, 6), U -> FactorCosetAction(Gb, U));;
holds := function(rel) return ForAll(T, h -> Image(h, rel) = ()); end;
comm := function(p,q) return p*q*p^-1*q^-1; end;
for w in [[],[1,2,1,2],inv([1,2,1,2])] do v:=wd(w); Print("Dnode w=",w," (v2 v3)^2=(v3 v2)^2: ",holds(comm(v[2]*v[3]*v[2],v[3]))," v3~x0:",holds(v[3]^2), "\n"); od;
for w in [[2],[-2]] do v:=wd(w); Print("tang w=",w," [v1,v2]=1: ",holds(comm(v[1],v[2])),"\n"); od;
for w in [[2,2],[-2,-2]] do v:=wd(w); Print("mut w=",w," [v1,v2]=1: ",holds(comm(v[1],v[2])),"\n"); od;
Print("cusp braid: ", holds(xf*(x0*xf*x0)*xf*(x0*xf*x0)^-1*xf^-1*(x0*xf*x0)^-1), "\n");
QUIT;
