# WritePres(G, comp, fn, simplify): write an fp group for rhoenum. The enumeration runs on
# H = G (simplify=false) or on the Tietze-simplified H = Range(IsomorphismSimplifiedFpGroup(G));
# the original generators (meridians) are written as words in H's generators ("orig" lines)
# with their 0-based component ids comp[i] (-1: no budget role).
WritePres := function(G, comp, fn, simplify)
  local iso, H, rels, s, r, l, out, i;
  if simplify then iso := IsomorphismSimplifiedFpGroup(G);
  else iso := IdentityMapping(G); fi;
  H := Range(iso); rels := RelatorsOfFpGroup(H);
  s := Concatenation("ngens ", String(Length(GeneratorsOfGroup(H))), "\nnrels ", String(Length(rels)), "\n");
  for r in rels do
    l := LetterRepAssocWord(r);
    s := Concatenation(s, "rel ", String(Length(l)), " ", JoinStringsWithSeparator(List(l, String), " "), "\n");
  od;
  s := Concatenation(s, "norig ", String(Length(GeneratorsOfGroup(G))), "\n");
  for i in [1..Length(GeneratorsOfGroup(G))] do
    l := LetterRepAssocWord(UnderlyingElement(Image(iso, GeneratorsOfGroup(G)[i])));
    s := Concatenation(s, "orig ", String(comp[i]), " ", String(Length(l)), " ", JoinStringsWithSeparator(List(l, String), " "), "\n");
  od;
  if IsBound(LOC) and IsList(LOC) and Length(LOC) > 0 then
    s := Concatenation(s, "nloc ", String(Length(LOC)), "\n");
    for r in LOC do
      s := Concatenation(s, "loc ", String(r[1]));
      for i in [2, 3] do
        l := LetterRepAssocWord(UnderlyingElement(Image(iso, MappedWord(r[i], GeneratorsOfGroup(FreeGroupOfFpGroup(G)), GeneratorsOfGroup(G)))));
        s := Concatenation(s, " ", String(Length(l)), " ", JoinStringsWithSeparator(List(l, String), " "));
      od;
      s := Concatenation(s, "\n");
    od;
  fi;
  out := OutputTextFile(fn, false); SetPrintFormattingStatus(out, false); WriteAll(out, s); CloseStream(out);
  return [Length(GeneratorsOfGroup(H)), Length(rels)];
end;
