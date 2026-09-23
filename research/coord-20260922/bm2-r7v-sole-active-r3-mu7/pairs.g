# Second engine for Lemma H: in every transitive triple of 3-cycles on mu points (g1 fixed),
# the multiset of |supp x u supp y| over the three unordered pairs, and the minimum.
for mu in [6,7] do
  cl := AsList(ConjugacyClass(SymmetricGroup(mu), (1,2,3)));
  U := []; 
  for g2 in cl do for g3 in cl do
    if IsTransitive(Group((1,2,3),g2,g3),[1..mu]) then
      Add(U, Minimum(List([[(1,2,3),g2],[(1,2,3),g3],[g2,g3]], p -> Length(Union(MovedPoints(p[1]),MovedPoints(p[2]))))));
    fi;
  od; od;
  Print("mu=", mu, " transitive(g1 fixed)=", Length(U), " min pair-union support: ", Collected(U), "\n");
od;
QUIT;
