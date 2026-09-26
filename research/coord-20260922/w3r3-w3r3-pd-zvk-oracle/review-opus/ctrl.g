Print("abelian invariants: ", AbelianInvariants(G), "\n");
for k in [3..6] do
  q := GQuotients(G, SymmetricGroup(k));
  if Length(q) > 0 then Print("epimorphisms onto S_", k, ": ", Length(q), " (nonabelian quotient)\n"); break; fi;
  Print("no epi onto S_", k, "\n");
od;
QUIT;
