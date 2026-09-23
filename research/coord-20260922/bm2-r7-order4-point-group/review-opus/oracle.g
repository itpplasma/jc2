# Independent oracle: C1={g=0}, C2={g=4/27}, g=y^2-x(x+1)^2 (f2=f1-4/27 at b=-4/3,e0=0).
# g tame, only critical values 0,4/27 (Morse nodes), generic fibre = punctured torus.
# => pi_1 = F<a,b> x| F<s,t>, s,t acting by lifts of Dehn twists with |a.b|=1.
fp := function(sgnb)
  local F, a, b, s, t, rels;
  F := FreeGroup("a","b","s","t"); a:=F.1; b:=F.2; s:=F.3; t:=F.4;
  rels := [ s*a*s^-1*a^-1, s*b*s^-1*(b*a)^-1,
            t*a*t^-1*(a*b^(-sgnb))^-1, t*b*t^-1*b^-1 ];
  return F/rels;
end;
auth := function(which)
  local F, x0, x1, x2, rels;
  F := FreeGroup("x0","x1","x2"); x0:=F.1; x1:=F.2; x2:=F.3;
  if which = 0 then rels := [x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
    (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
    x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2];
  elif which = 1 then rels := [x2*x1^-1*x0*x1*x2^-1*x1^-1*x0^-1*x1,
    x0^-1*x1*x2*x1*(x2^-1*x1^-1)^2*x0*x1*x0*x1^-1,
    x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2*x1^-1*x0^-1*x1*x0*x1];
  else rels := [x1*x2*x1^-1*x2^-1,
    x2^-1*x0*x2*x0*x1*x2^-1*x0^-1*x1^-1*x0^-1*x1,
    x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x0*x2]; fi;
  return F/rels;
end;
fingerprint := function(G, n)
  local L;
  L := LowIndexSubgroupsFpGroup(G, n);
  return [List([1..n], k -> Number(L, H -> Index(G,H)=k)),
          Collected(List(Filtered(L, H -> Index(G,H) <= 3), H -> [Index(G,H), AbelianInvariants(H)]))];
end;
for pr in [["H oracle (+,+)", fp(1)], ["H control (+,-)", fp(-1)],
           ["author eps=0", auth(0)], ["author eps=1/2,1/3", auth(1)], ["author eps=2", auth(2)]] do
  Print(pr[1], ": ab=", AbelianInvariants(pr[2]), " fp=", fingerprint(pr[2], 5), "\n");
od;
QUIT;
