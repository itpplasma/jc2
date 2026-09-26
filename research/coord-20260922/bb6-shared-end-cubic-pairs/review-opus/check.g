# Reviewer's check of a zvk_mine.py presentation: Tietze simplification, literal cross commutators,
# and low-index transitive actions testing [rho(N_1), rho(N_2)] = 1 (normal closures, not just letters).
G := 0;; comp := 0;;
Chk := function(file, N)
  local iso, S, m1, m2, gs, lit, rels, cyc, cnt, both, bad, H, hom, A, B, i, j, w;
  Read(file);
  iso := IsomorphismSimplifiedFpGroup(G); S := Range(iso);
  m1 := List(comp[1], i -> UnderlyingElement(Image(iso, GeneratorsOfGroup(G)[i])));
  m2 := List(comp[2], i -> UnderlyingElement(Image(iso, GeneratorsOfGroup(G)[i])));
  rels := RelatorsOfFpGroup(S);
  cyc := function(r) local l, k, out; l := LetterRepAssocWord(r); out := [];
    for k in [0..Length(l)-1] do Add(out, Concatenation(l{[k+1..Length(l)]}, l{[1..k]})); od; return out; end;
  # decisive form: letters L_i used by C_i meridian images; disjoint, cover all gens; every a in L1, b in L2
  # has [a,b] literally among relators. Then <L_1>,<L_2> commute, generate, are normal, contain N_1, N_2.
  gs := List(GeneratorsOfGroup(FreeGroupOfFpGroup(S)), LetterRepAssocWord);
  w := [Set(Concatenation(List(m1, x -> List(LetterRepAssocWord(x), AbsInt)))),
        Set(Concatenation(List(m2, x -> List(LetterRepAssocWord(x), AbsInt))))];
  lit := IsEmpty(Intersection(w[1], w[2])) and Union(w[1], w[2]) = [1..Length(gs)] and
         ForAll(w[1], i -> ForAll(w[2], j -> ForAny(rels, r ->
          LetterRepAssocWord(Comm(FreeGeneratorsOfFpGroup(S)[i], FreeGeneratorsOfFpGroup(S)[j])) in
          Concatenation(cyc(r), cyc(r^-1)))));
  Print(file, "\n  abinv ", AbelianInvariants(G), " simplified gens ", Length(GeneratorsOfGroup(S)),
        " nrels ", Length(rels), " letters ", w, " literal-cross ", lit, "\n");
  cnt := List([1..N], i -> 0); both := 0; bad := 0;
  for H in LowIndexSubgroupsFpGroup(S, N) do
    cnt[Index(S, H)] := cnt[Index(S, H)] + 1;
    if Index(S, H) = 1 then continue; fi;
    hom := FactorCosetAction(S, H);
    A := List(m1, x -> Image(hom, ElementOfFpGroup(FamilyObj(One(S)), x)));
    B := List(m2, x -> Image(hom, ElementOfFpGroup(FamilyObj(One(S)), x)));
    if ForAll(A, x -> x = ()) or ForAll(B, x -> x = ()) then continue; fi;
    both := both + 1;
    A := GeneratorsOfGroup(NormalClosure(Image(hom), Group(A)));
    B := GeneratorsOfGroup(NormalClosure(Image(hom), Group(B)));
    if not ForAll(A, x -> ForAll(B, y -> x*y = y*x)) then bad := bad + 1; fi;
  od;
  Print("  lowindex<=", N, " ", cnt, " both-nontrivial ", both, " N1-N2-noncommuting ", bad, "\n");
end;
