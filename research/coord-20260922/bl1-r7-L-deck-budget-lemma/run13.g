MAXMU:=13;;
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
Supp := g -> Length(MovedPoints(g));
ELT := [xf, xg, x0*xf*x0, x0*xg*x0, vm[2], vm[1], x0*vm[2]*x0, x0*vm[1]*x0, vd[3], vd[2]*vd[3]*vd[2]];
ELTs := List(ELT, toKs);
NodeOK := function(g,h,mu) local O; for O in Orbits(Group(g,h),[1..mu]) do if Length(O)>1 then
   if not ((ForAll(O,p->p^g=p) and Length(Cycles(h,O))=1) or (ForAll(O,p->p^h=p) and Length(Cycles(g,O))=1)) then return false; fi; fi; od; return true; end;
CuspEx := function(g,h,mu) local O, lens, ex; ex := 0; for O in Orbits(Group(g,h),[1..mu]) do if Length(O)>1 then
   lens := Set(Filtered(List(Cycles(g,O),Length), k->k>1)); if Length(lens)<>1 then return -1; fi; ex := ex+Length(O)-lens[1]; fi; od; return ex; end;
Run := function(maxmu) local L, U, mu, hom, im, cnt, a, b, ex, R, Rt, dk, G, n1, n2;
  L := LowIndexSubgroupsFpGroup(Ks, maxmu); cnt := [0,0,0,0,0];
  for U in L do mu := Index(Ks,U); if mu=1 then continue; fi;
    hom := FactorCosetAction(Ks,U); im := List(ELTs, e->Image(hom,e)); cnt[1]:=cnt[1]+1;
    a := im[1]; b := im[2]; if a=() or b=() then continue; fi; cnt[2]:=cnt[2]+1;
    n1 := NodeOK(im[5],im[6],mu); n2 := NodeOK(im[7],im[8],mu);
    if not (n1 and n2 and NodeOK(im[9],im[10],mu)) then continue; fi; cnt[3]:=cnt[3]+1;
    ex := CuspEx(im[1],im[3],mu); if ex<0 then continue; fi; cnt[4]:=cnt[4]+1;
    R := im{[1..4]}; Rt := im{[3,4,1,2]};
    dk := RepresentativeAction(SymmetricGroup(mu), R, Rt, OnTuples);
    G := Group(im);
    Print("  K2 mu=",mu," a=",CycleLengths(a,[1..mu])," b=",CycleLengths(b,[1..mu])," ex=",ex," |G|=",Size(G),
      " budget ",Supp(a)+Supp(b)+ex,"<=",mu-1,"? deck-stable=",dk<>fail,
      " |S0nS1|=",Length(Intersection(MovedPoints(im[1]),MovedPoints(im[3]))),
      " |T0nT1|=",Length(Intersection(MovedPoints(im[2]),MovedPoints(im[4]))),
      " |SnT|=",Length(Intersection(Union(MovedPoints(im[1]),MovedPoints(im[3])),Union(MovedPoints(im[2]),MovedPoints(im[4])))),
      " orbits<a0,a1>=",List(Orbits(Group(im[1],im[3]),[1..mu]),Length),
      " orbits<b0,b1>=",List(Orbits(Group(im[2],im[4]),[1..mu]),Length), "\n");
    if Supp(a)+Supp(b)+ex <= mu-1 then cnt[5]:=cnt[5]+1; Print("   SURVIVOR ", im{[1..4]}, "\n"); fi;
  od;
  Print("maxmu ",maxmu," [all,K0,K1,K2,K3]=",cnt,"\n");
end;
Run(MAXMU);
QUIT;
