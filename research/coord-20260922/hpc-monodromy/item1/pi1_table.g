# Exact Tietze simplification of every point presentation (both projections): prints the
# simplified relators, abelian invariants, and whether the result is literally <a,b | [a,b]>.
G:=0;; strandC:=0;; strandD:=0;; LOC:=0;; F:=0;;
out := OutputTextFile("pi1_table.txt", false);; SetPrintFormattingStatus(out, false);;
files := SortedList(Filtered(DirectoryContents("pres_pts"), f -> Length(f) > 2 and f{[Length(f)-1..Length(f)]} = ".g"));;
for fn in files do
  Read(Concatenation("pres_pts/", fn));
  H := Range(IsomorphismSimplifiedFpGroup(G));
  r := RelatorsOfFpGroup(H);
  # a cyclically reduced length-4 relator with zero exponent sums in both of two generators
  # is a cyclic conjugate of [x^+-1, y^+-1], so H = Z^2 exactly
  isZ2 := Length(GeneratorsOfGroup(H)) = 2 and Length(r) = 1 and Length(r[1]) = 4 and
          ExponentSums(r[1]) = [0, 0] and Length(Set(List(LetterRepAssocWord(r[1]), AbsInt))) = 2;
  AppendTo(out, fn, " ngens=", Length(GeneratorsOfGroup(H)), " nrels=", Length(r), " abinv=",
    AbelianInvariants(G), " Z2exact=", isZ2, " rels=", r, "\n");
od;
CloseStream(out); QUIT;
