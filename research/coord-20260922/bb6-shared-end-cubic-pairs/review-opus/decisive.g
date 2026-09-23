# Decisive product test by retrying Tietze simplification under random relabelings of the meridian generators.
# Success = presentation of the SAME group in which the C1 and C2 meridian images use disjoint letter sets that
# cover all generators, and every cross pair of letters has its commutator literally as a relator.
Read("check.g");
Crit := function(S, m1, m2)
  # Try every partition L1|L2 of the simplified generators: all cross commutators literal relators, and the
  # L2-letters of each C1-meridian word (resp. L1-letters of each C2 word) freely cancel. Then <L1>,<L2>
  # commute and generate, so are normal, and contain N_1 resp. N_2: [N_1,N_2]=1.
  local rels, cyc, n, sub, L1, L2, lits, fc, gen;
  rels := RelatorsOfFpGroup(S); n := Length(GeneratorsOfGroup(S)); gen := FreeGeneratorsOfFpGroup(S);
  cyc := function(r) local l, k, out; l := LetterRepAssocWord(r); out := [];
    for k in [0..Length(l)-1] do Add(out, Concatenation(l{[k+1..Length(l)]}, l{[1..k]})); od; return out; end;
  lits := Concatenation(List(rels, r -> Concatenation(cyc(r), cyc(r^-1))));
  fc := function(x, L) return IsOne(Product(List(Filtered(LetterRepAssocWord(x), l -> AbsInt(l) in L),
          l -> gen[AbsInt(l)]^SignInt(l)), One(gen[1]))); end;   # free reduction in the free group
  for sub in Combinations([1..n]) do
    L1 := sub; L2 := Difference([1..n], sub);
    if IsEmpty(L1) or IsEmpty(L2) then continue; fi;
    if ForAll(L1, i -> ForAll(L2, j -> LetterRepAssocWord(Comm(gen[i], gen[j])) in lits))
       and ForAll(m1, x -> fc(x, L2)) and ForAll(m2, x -> fc(x, L1)) then return [L1, L2]; fi;
  od;
  return false;
end;
Dec := function(file, tries)
  local F, n, t, pi, rels, H, iso, S, m1, m2, ok;
  Read(file); n := Length(GeneratorsOfGroup(G)); F := FreeGroup(n); ok := false; t := 0;
  while not ok and t < tries do
    t := t + 1; if t = 1 then pi := (); else pi := Random(SymmetricGroup(n)); fi;
    rels := List(RelatorsOfFpGroup(G), r -> AssocWordByLetterRep(FamilyObj(F.1),
              List(LetterRepAssocWord(r), l -> SignInt(l) * (AbsInt(l)^pi))));
    H := F / rels;
    iso := IsomorphismSimplifiedFpGroup(H); S := Range(iso);
    m1 := List(comp[1], i -> UnderlyingElement(Image(iso, GeneratorsOfGroup(H)[i^pi])));
    m2 := List(comp[2], i -> UnderlyingElement(Image(iso, GeneratorsOfGroup(H)[i^pi])));
    ok := Crit(S, m1, m2); if ok <> false then Print(" partition ", ok, " m1 ", m1, " m2 ", m2, "\n"); ok := true; fi;
  od;
  Print(file, " decisive-product ", ok, " after ", t, " tries; simplified ", RelatorsOfFpGroup(S), "\n");
end;
Reset(GlobalMersenneTwister, 11);
for f in ["I_A1A1","II_A1A1","III_A1A1","IIneg_A1A1","ctrlNstar","ctrlLstar","I_A1A2","I_A2A1","I_A2A2","II_A1A2","II_A2A1","II_A2A2","III_A1A2","III_A2A1","III_A2A2","ctrl_V"] do
  Dec(Concatenation(f, ".g"), 40);
od;
QUIT;
