# Reviewer's product test on own presentations. (i) behavioural: transitive rho of degree <= 6 with
# [rho(N_C), rho(N_D)] <> 1; (ii) exact: after Tietze simplification, the generators split into S_C, S_D
# such that images of C-gens are words in S_C, D-gens words in S_D, and every [s,t] is literally a relator.
Rot := function(w) local l, i, out; l := LetterRepAssocWord(w); out := [];
  for i in [0..Length(l)-1] do Add(out, Concatenation(l{[i+1..Length(l)]}, l{[1..i]})); od;
  l := Reversed(-l);
  for i in [0..Length(l)-1] do Add(out, Concatenation(l{[i+1..Length(l)]}, l{[1..i]})); od;
  return out; end;
PTest := function(fn)
  local fg, L, U, hom, im, NC, ND, nonc, iso, H, hg, imC, imD, SC, SD, lit, rr, s, t, tot;
  Read(fn); fg := FreeGeneratorsOfFpGroup(G);
  L := LowIndexSubgroupsFpGroup(G, 6); nonc := 0; tot := 0;
  for U in L do
    if Index(G,U) = 1 then continue; fi; tot := tot + 1;
    hom := FactorCosetAction(G,U); im := List(GeneratorsOfGroup(G), x->Image(hom,x));
    NC := NormalClosure(Group(im), Group(im{genC})); ND := NormalClosure(Group(im), Group(im{genD}));
    if ForAny(GeneratorsOfGroup(NC), x->ForAny(GeneratorsOfGroup(ND), y->x*y<>y*x)) then nonc := nonc+1; fi;
  od;
  iso := IsomorphismSimplifiedFpGroup(G); H := Range(iso); hg := FreeGeneratorsOfFpGroup(H);
  imC := List(genC, i->LetterRepAssocWord(UnderlyingElement(Image(iso, GeneratorsOfGroup(G)[i]))));
  imD := List(genD, i->LetterRepAssocWord(UnderlyingElement(Image(iso, GeneratorsOfGroup(G)[i]))));
  SC := Set(List(Concatenation(imC), AbsInt)); SD := Set(List(Concatenation(imD), AbsInt));
  rr := Concatenation(List(RelatorsOfFpGroup(H), Rot));
  lit := Intersection(SC,SD) = [] and Union(SC,SD) = [1..Length(hg)] and
         ForAll(SC, s->ForAll(SD, t->[s,t,-s,-t] in rr or [t,s,-t,-s] in rr));
  Print(fn, " transitive<=6: ", tot, " noncommuting N_C,N_D: ", nonc, " | simplified ngens ", Length(hg),
        " S_C ", SC, " S_D ", SD, " literal product: ", lit, "\n");
end;
for f in ["S5n.g","S5c.g","S4n.g","S4c.g","S3n.g","V.g","L.g"] do PTest(f); od;
Read("rfilter.g");
