# Generic edge-rho search at mu=10, reused for L5/L7/L8 on the NEW puiseux=False
# presentations (pres_L5_x.g / pres_L7_x.g / pres_L8_x.g, review-opus, bb2-r5ii-census-c1-review).
# Method: identical to w10r3 (research/coord-20260922/w10r3-edge-mu10-meridian-enumeration/):
#   rho(g1) fixed to the 5-cycle (1,2,3,4,5) [WLOG by conjugation];
#   rho(g2) ranges over the 66 Centralizer(g1)-orbit representatives of the class of
#     cycle type 5+1^5 in S_10 (reps_L4_g2.g, reused verbatim: depends only on g1 and S_10);
#   rho(g3) ranges over the FULL class (6048 elements);
#   all relators of the presentation checked via MappedWord (generic: no manual per-relator
#   rewriting, so it cannot silently mis-transcribe a relator -- independent of the old
#   hand-transcribed w10r3 scripts).
# Usage: gap -q -c 'presfile:="pres_L5_x.g"; outfile:="out_L5.g"; Read("search_generic.g");'

Read(presfile);;   # defines F (FreeGroup(3)), g, G := F/rels
rels := RelatorsOfFpGroup(G);;
Print("presfile = ", presfile, "  ngens(F) = ", Length(GeneratorsOfGroup(F)),
      "  nrels = ", Length(rels), "\n");

g1 := (1,2,3,4,5);;
cls := Filtered(SymmetricGroup(10), p -> CycleStructurePerm(p) = [,,,1]);;
Print("class size = ", Length(cls), "\n");
Read("reps_L4_g2.g");;   # reps: 66 Centralizer(g1)-orbit representatives for g2
Print("g2 orbit reps = ", Length(reps), "\n");

fgens := GeneratorsOfGroup(F);;

sols := [];;
tested := 0;;
t0 := Runtime();;
for x2 in reps do
  for x3 in cls do
    tested := tested + 1;;
    ok := true;;
    for r in rels do
      if MappedWord(r, fgens, [g1, x2, x3]) <> () then
        ok := false;;
        break;;
      fi;
    od;
    if ok then
      Gr := Group(g1, x2, x3);;
      Add(sols, [x2, x3, Size(Gr), IsTransitive(Gr, [1..10])]);;
    fi;
  od;
od;
t1 := Runtime();;
Print("tested = ", tested, "  raw solutions = ", Length(sols),
      "  time(ms) = ", t1 - t0, "\n");

trans := Filtered(sols, s -> s[4] = true);;
Print("transitive solutions = ", Length(trans), "\n");
for s in trans do
  Print("  |G| = ", s[3], "\n");
od;

PrintTo(outfile, "sols := ", sols, ";;\n");
Print("wrote ", outfile, "\n");
QUIT;
