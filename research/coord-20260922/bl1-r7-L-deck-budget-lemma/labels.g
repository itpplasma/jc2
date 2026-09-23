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
vm := wd([-2,-2]); vd := wd([-2,-1,-2,-1]);
# labels via abelianisation of Gamma-bar: exponent sums
ab := MaximalAbelianQuotient(Gb);
Print("labels mut: ", List([vm[1],vm[2]], e->Image(ab,e)), " dnode: ", List([vd[2],vd[3]], e->Image(ab,e)),
      " gens: ", List([xg,xf,x0], e->Image(ab,e)), "\n");
isoK := IsomorphismFpGroup(K); Kf := Range(isoK); isoS := IsomorphismSimplifiedFpGroup(Kf); Ks := Range(isoS);
toKs := e -> Image(isoS, Image(isoK, e));
Print("Ks gens ", Length(GeneratorsOfGroup(Ks)), " rels ", Length(RelatorsOfFpGroup(Ks)), "\n");
QUIT;
