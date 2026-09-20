# Exact Euler identity for B_4 actions through quotients: mu*nu = 1 + d(beta-1) - sum_p n_p with nu=1, beta=4,
# n_p = number of sheets fixed by the local group image: node <a,c>, cusp1 <a,b>, cusp2 <c, b^-1 a b>. Retained set = all fixed sheets of a.
SizeScreen([4000, 24]);;
Read("G_B4.g");; npass := 0;; ntest := 0;;
for ord in [6..maxord] do for kk in [1..NumberSmallGroups(ord)] do
  Q := SmallGroup(ord, kk); if IsAbelian(Q) then continue; fi;
  for f in GQuotients(G, Q) do
    a := Image(f, G.1); b := Image(f, G.2); c := Image(f, G.3);
    for Kc in ConjugacyClassesSubgroups(Q) do K := Representative(Kc); mu := Index(Q, K); if mu < 2 then continue; fi;
      act := FactorCosetAction(Q, K); pa := Image(act, a); pb := Image(act, b); pc := Image(act, c);
      d := Number([1..mu], s -> s^pa = s); if d = 0 or d = mu then continue; fi;
      if mu > 1 + 3*d then continue; fi;
      ntest := ntest + 1;
      fixgrp := function(gens) return Number([1..mu], s -> ForAll(gens, g -> s^g = s)); end;
      n_node := fixgrp([pa, pc]); n_c1 := fixgrp([pa, pb]); n_c2 := fixgrp([pc, pb^-1*pa*pb]);
      lhs := mu; rhs := 1 + 3*d - n_node - n_c1 - n_c2;
      if lhs = rhs then npass := npass + 1; Print("EXACT EULER PASS: Q=SmallGroup(", ord, ",", kk, ") mu=", mu, " d=", d, " n=", [n_node, n_c1, n_c2], "\n"); fi;
    od;
  od;
od; od;
Print("actions passing EB: ", ntest, "; passing exact Euler equality: ", npass, "\n");
QUIT;
