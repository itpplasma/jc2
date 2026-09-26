# usage: gap -q <datafile> test.g   ; needs F, rels, elts, kinds
G := F / rels;; gg := GeneratorsOfGroup(G);
toG := w -> MappedWord(w, GeneratorsOfGroup(F), gg);
names := RecNames(elts);
Print("gens ", Length(gg), " rels ", Length(rels), "\n");
# P = nonnode points (cusps); a and b generators
Pn := Filtered(RecNames(kinds), n -> kinds.(n) <> "node");
Hgens := Concatenation([elts.m], List(Pn, n -> elts.(Concatenation(n, "a"))), List(Pn, n -> elts.(Concatenation(n, "b"))));
ct := CosetTableFromGensAndRels(GeneratorsOfGroup(F), rels, Hgens : max := 400000, silent := true);
if ct = fail then Print("coset enumeration of H=<m,K_P>: FAIL (limit)\n"); else Print("index [G : <m,K_P>] = ", Length(ct[1]), "\n"); fi;

ct := fail;

# low-index check
LowCheck := function()
  local L,U,hom,im,nrep,nfail,nbad,rm,n,ra,rb,H;

L := LowIndexSubgroupsFpGroup(G, MAXIDX);
nrep := 0; nfail := 0; nbad := 0;
for U in L do
  if Index(G, U) = 1 then continue; fi;
  hom := FactorCosetAction(G, U);; im := Image(hom);
  if IsAbelian(im) then continue; fi;
  nrep := nrep + 1;
  rm := Image(hom, toG(elts.m));
  # consistency: every tube meridian 'a' equals m; local relations
  for n in RecNames(kinds) do
    ra := Image(hom, toG(elts.(Concatenation(n, "a"))));; rb := Image(hom, toG(elts.(Concatenation(n, "b"))));
    if ra <> rm then nbad := nbad + 1; Print("INCONSISTENT tube meridian at ", n, "\n"); fi;
    if kinds.(n) = "node" and ra*rb <> rb*ra then nbad := nbad + 1; Print("node relation fails ", n, "\n"); fi;
    if kinds.(n) = "cusp" or kinds.(n) = "A2" then if ra*rb*ra <> rb*ra*rb then nbad := nbad + 1; Print("A2 rel fails ", n, "\n"); fi; fi;
    if kinds.(n) = "A4" then if ra*rb*ra*rb*ra <> rb*ra*rb*ra*rb then nbad := nbad + 1; Print("A4 rel fails ", n, "\n"); fi; fi;
  od;
  H := Group(List(Hgens, w -> Image(hom, toG(w))));
  if Size(H) <> Size(im) then nfail := nfail + 1;
     Print("GEN FAILS idx ", Index(G, U), " |im|=", Size(im), " |H|=", Size(H), " transitive:", IsTransitive(H, [1..Index(G,U)]), "\n"); fi;
od;
Print("nonabelian transitive reps idx<=", MAXIDX, ": ", nrep, "  generation failures: ", nfail, "  consistency errors: ", nbad, "\n");
end;
if MAXIDX > 0 then LowCheck(); fi;
QUIT;
