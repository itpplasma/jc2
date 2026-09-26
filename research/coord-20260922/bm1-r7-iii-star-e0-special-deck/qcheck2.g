# Oracle for the uniform lemma: impose, at the special point (triple point or D5 point), commutation of
# meridians of distinct local branches (what [TA] forces under rho); then test, in every transitive rho of
# the quotient up to degree N, that the two C1 branch meridians at the C1 self-node n1 have equal images.
Read(FILE);
W := t -> AssocWordByLetterRep(FamilyObj(F.1), t);
sp := First(loc, l -> Length(l[2]) >= 6);
cm := [];
for i in [1..3] do for j in [i+1..3] do
  if sp[3][i] <> sp[3][j] or Length(sp[2]) = 6 then Add(cm, Comm(W(sp[4][i]), W(sp[4][j]))); fi; od; od;
# C1 self-node pair: the triple point itself (D=-3) or the C1-C1 sigma^2 fibre (D=-6)
if Length(sp[2]) = 6 then nd := W(sp[4]{Positions(sp[3],0)}[1]); nd := [W(sp[4][Positions(sp[3],0)[1]]), W(sp[4][Positions(sp[3],0)[2]])];
else l := First(loc, l -> Length(l[2]) = 2 and l[3] = [0,0]); nd := List(l[4], W); fi;
Q := F / Concatenation(List(rels, W), cm);
gq := GeneratorsOfGroup(Q); L := LowIndexSubgroupsFpGroup(Q, N);
bad := Number(L, H -> Image(FactorCosetAction(Q,H), MappedWord(nd[1], GeneratorsOfGroup(F), gq)) <>
                       Image(FactorCosetAction(Q,H), MappedWord(nd[2], GeneratorsOfGroup(F), gq)));
Print(FILE, " special alpha ", sp[2], " curves ", sp[3], " #commutators ", Length(cm),
      " Q profile ", List([1..N], n -> Number(L, H -> Index(Q,H)=n)), " #rho with rho(n1 branch0)<>rho(n1 branch1): ", bad, "\n");
QUIT;
