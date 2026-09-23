# Independent upstairs ZvK (up_bm.log): fibre gens x1..x4 = positions of labels [D-,C-,C+,D+] at base.
Fr := FreeGroup(4);; XG := GeneratorsOfGroup(Fr);;
Act := function(v, s, cv) local i, w; i := AbsInt(s); w := ShallowCopy(v);
  if (s > 0) = (cv = 1) then w[i] := v[i]*v[i+1]*v[i]^-1; w[i+1] := v[i];
  else w[i] := v[i+1]; w[i+1] := v[i+1]^-1*v[i]*v[i+1]; fi; return w; end;
Ap := function(word, cv) local v, s; v := ShallowCopy(XG); for s in word do v := Act(v, s, cv); od; return v; end;
PRE := rec( cusp := [1,3,2,1,3], node := [1,3], tan := [2,1,3,2], mut := [1,3,2] );
LOOP := [ [1,3,2,1,3,2,2,2,-1,-3,-2,-1,-3], [1,3,2,2,-1,-3], [2,1,3,2,2,-2,-1,-3,-2], [1,3,2,1,3,1,3,-2,-1,-3] ];
CM := function(p,q) return p*q*p^-1*q^-1; end;
LocRels := function(cv) local c, n, t, m;
  c := Ap(PRE.cusp,cv); n := Ap(PRE.node,cv); t := Ap(PRE.tan,cv); m := Ap(PRE.mut,cv);
  return rec( rels := [ c[2]*c[3]*c[2]*(c[3]*c[2]*c[3])^-1, CM(n[2],n[3]), t[2]*t[3]^-1, CM(m[1],m[2]), CM(m[3],m[4]) ],
              cusp := [c[2],c[3]], dnode := [n[2],n[3]] ); end;
LoopRels := function(cv) local R, b, v, i; R := [];
  for b in LOOP do v := Ap(b, cv); for i in [1..4] do Add(R, v[i]*XG[i]^-1); od; od; return R; end;
Prof := function(H, n) local L, c, U; L := LowIndexSubgroupsFpGroup(H, n); c := List([1..n], i->0);
  for U in L do c[Index(H,U)] := c[Index(H,U)]+1; od; return c; end;
