SizeScreen([4000,24]);; Read("G_B4.g");; Sk := SymmetricGroup(4);;
pi := GroupHomomorphismByImages(G, Sk, GeneratorsOfGroup(G), [(1,2),(2,3),(3,4)]);;
subs := LowIndexSubgroupsFpGroup(G, mumax);; np := 0;; ns := 0;;
for H in subs do mu := Index(G, H); if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H); pa := Image(act, G.1); pb := Image(act, G.2); pc := Image(act, G.3);
  d := Number([1..mu], s -> s^pa = s); if d = 0 then continue; fi; ns := ns + 1;
  fx := function(gens) return Number([1..mu], s -> ForAll(gens, g -> s^g = s)); end;
  b2 := mu - 3*d + fx([pa,pc]) + fx([pa,pb]) + fx([pc, pb^-1*pa*pb]) - 1;   # = chi(X_H) - 1 = b_2 - b_1 ... with b_1 from H/N_half: report chi-1
  isSk := Size(Image(pi, H)) = 24;
  if b2 = 0 then np := np + 1; Print("chi(X_H)=1: mu=", mu, " d=", d, " pi(H)=S4:", isSk, " H^ab=", AbelianInvariants(H), "\n"); fi;
od; Print("B4 index<=", mumax, ": ", ns, " subgroups with fixed point; chi(X_H)=1 for ", np, "\n"); QUIT;
