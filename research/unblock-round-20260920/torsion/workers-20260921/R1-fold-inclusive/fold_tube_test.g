# fold_tube_test.g -- after the tube-word data are appended to DATAFILE (fold_tube_words.py): checks W1 (1.1)
# with fold passes in every transitive action of degree <= LIDX (necessary conditions; exact when G is finite):
# (T1) g_{j0} in every K_t(tube); (T2) fold K_f(tube) = <g_{j0}>; and in G itself:
# (T3) coset-enumeration index of H_tube (bad only) and H_tube_all; index 1 for both H_tube and the chain H_all
# proves (T4) H_tube = <chain H_all> = G.
if not IsBound(MAXC) then MAXC := 200000; fi;
if not IsBound(LIDX) then LIDX := 6; fi;
Read(DATAFILE);
Print("== ", DATAFILE, " tube test, j0 = ", j0, "\n");
gj0 := gens[j0];;
L := LowIndexSubgroupsFpGroup(G, LIDX);;
acts := List(Filtered(L, S -> IndexInWholeGroup(S) > 1), S -> FactorCosetAction(G, S));;
Print("   transitive actions of degree <= ", LIDX, ": ", List(acts, a -> NrMovedPoints(Image(a))), "\n");
t1 := ForAll(acts, a -> ForAll(K_tube, X -> Image(a, gj0) in Group(List(X, w -> Image(a, imG(w))))));;
t2 := ForAll(acts, a -> ForAll(Filtered([1..Length(K_tube)], i -> K_kind[i] = "fold"), i -> Group(List(K_tube[i], w -> Image(a, imG(w)))) = Group([Image(a, gj0)])));;
Print("   (T1) g_j0 in each K_t(tube) [all actions]: ", t1, "   (T2) fold K_f(tube) = <g_j0> [all actions]: ", t2, "\n");
enum := function(ws, label)
    local T;
    T := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), List(ws, w -> w) : max := MAXC, silent := true);
    if T = fail then Print("   index(", label, ") : not enumerated within ", MAXC, " cosets\n"); return fail; fi;
    Print("   index(", label, ") = ", Length(T[1]), "\n"); return Length(T[1]);
end;;
i1 := enum(H_tube, "H_tube (bad tube groups)");; i2 := enum(H_tube_all, "H_tube_all");; i3 := enum(H_all, "chain H_all");;
Print("   (T4) H_tube = chain H_all = G: ", i1 = 1 and i3 = 1, "\n");
nonab := ForAny(acts, a -> not IsAbelian(Image(a)));;
Print("   G has a nonabelian quotient of degree <= ", LIDX, ": ", nonab, "\n");
