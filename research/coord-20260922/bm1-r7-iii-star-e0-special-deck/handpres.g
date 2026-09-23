# V2: hand-read presentation P at 27e0^2=-1 (x-projection), generators a=x0, m=x1=x2, b=x3 (Sage names).
Prof := function(G, N) local L; L := LowIndexSubgroupsFpGroup(G, N);
  return List([1..N], n -> Number(L, H -> Index(G,H)=n)); end;
Fr := FreeGroup("a","m","b");; a:=Fr.1;; m:=Fr.2;; b:=Fr.3;;
w := a*m^2;;
u1 := b;; u2 := a^(m*b);;                        # cusp pair
n1 := a;; n2 := m*b*m*b^-1*m^-1;;               # node pair (conjugated by (a m^2 b)^-1)
g0 := m;; g1 := m^w;; h := b^w;;                 # triple point (conjugated by b^-1)
c := g0*g1*h;;
P := Fr / [u1*u2*u1*(u2*u1*u2)^-1, Comm(n1,n2), Comm(g0,c), Comm(g1,c), Comm(h,c)];
Print("P profile to 7: ", Prof(P,7), "\n");
Print("P abelian invariants: ", AbelianInvariants(P), "\n");
# Q = P / <<[g1,h]>> : the quotient forced by disjoint supports of g1 and h
Q := Fr / Concatenation(RelatorsOfFpGroup(P), [Comm(g1,h)]);
Print("Q profile to 7: ", Prof(Q,7), "   (Z x B_3 is [1,3,5,9,7,28,14])\n");
QUIT;
