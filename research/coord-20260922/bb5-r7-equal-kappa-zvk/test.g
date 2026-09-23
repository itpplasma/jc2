# Usage: set fname, NMAX before Read("test.g").
# (1) Q = G/<<[c,d]>> simplified (should be G_C x G_D);
# (2) all transitive reps of degree <= NMAX (LowIndexSubgroups): count those where the normal
#     closures of the C-meridians and of the D-meridians do NOT commute (a product never does).
Read(fname);
gG := GeneratorsOfGroup(G);
cC := List(mC, w -> MappedWord(w, GeneratorsOfGroup(F), gG));
cD := List(mD, w -> MappedWord(w, GeneratorsOfGroup(F), gG));
Print("file ", fname, "\n");
comms := Concatenation(List(mC, c -> List(mD, d -> Comm(c, d))));
Q := F / Concatenation(RelatorsOfFpGroup(G), comms);
Qs := SimplifiedFpGroup(Q);
Print(" G/[C,D] simplified rels: ", RelatorsOfFpGroup(Qs), "\n");
L := LowIndexSubgroupsFpGroup(G, NMAX);
nc := 0; tot := 0; ex := fail;
for H in L do
  k := Index(G, H);
  if k < 2 then continue; fi;
  tot := tot + 1;
  hom := FactorCosetAction(G, H);
  im := Image(hom);
  NC := NormalClosure(im, Group(List(cC, x -> x^hom)));
  ND := NormalClosure(im, Group(List(cD, x -> x^hom)));
  if not ForAll(GeneratorsOfGroup(NC), a -> ForAll(GeneratorsOfGroup(ND), b -> a*b = b*a)) then
    nc := nc + 1;
    if ex = fail then ex := [k, Size(im), List(cC, x -> x^hom), List(cD, x -> x^hom)]; fi;
  fi;
od;
Print(" reps deg 2..", NMAX, ": ", tot, "  noncommuting: ", nc, "\n");
if ex <> fail then Print(" first noncommuting: deg ", ex[1], " |im| ", ex[2], " C ", ex[3], " D ", ex[4], "\n"); fi;
