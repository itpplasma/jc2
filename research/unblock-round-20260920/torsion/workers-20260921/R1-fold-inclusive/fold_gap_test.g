# fold_gap_test.g -- usage: gap -q -b -c 'DATAFILE := "<path>.g";; Read("fold_gap_test.g");'
# Reads G := F_n/<<g.beta=g>> and the chain subgroups. Checks: abelian invariants; coset-enumeration index
# (bound MAXC) of H_badthru (= <K_t(tube) : t bad> up to conjugation, Theorem 2), of H_all and of the cyclic
# <g_1> (index 1 <=> G = Z); when G is not shown cyclic, the low-index subgroups (<= LIDX) and whether a proper
# one contains H_badthru. (F1)/(F2) are exact free-group identities checked in fold_chain.py.
if not IsBound(MAXC) then MAXC := 200000; fi;
Read(DATAFILE);
n := Length(gens);;
if not IsBound(LIDX) then if n <= 4 then LIDX := 8; else LIDX := 6; fi; fi;
Print("== ", DATAFILE, "\n");
Print("   AbelianInvariants(G) = ", AbelianInvariants(G), "\n");
sub := function(ws) return Subgroup(G, List(ws, imG)); end;;
try_index := function(H, label)
    local T, i;
    T := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G),
             List(GeneratorsOfGroup(H), UnderlyingElement) : max := MAXC, silent := true);
    if T = fail then Print("   index(", label, ") : not enumerated within ", MAXC, " cosets\n"); return fail; fi;
    i := Length(T[1]);
    Print("   index(", label, ") = ", i, "\n"); return i;
end;;
ia := try_index(sub(H_all), "H_all");;
ib := try_index(sub(H_badthru), "H_badthru");;
ic := try_index(Subgroup(G, [gens[1]]), "<g_1>  (1 <=> G = Z)");;
if ic <> 1 then
    L := LowIndexSubgroupsFpGroup(G, LIDX);;
    Print("   low-index subgroups (<= ", LIDX, "): ", List(L, IndexInWholeGroup), "\n");
    Hb := sub(H_badthru);;
    cont := Filtered(L, S -> IndexInWholeGroup(S) > 1 and ForAll(GeneratorsOfGroup(Hb), h -> h in S));;
    Print("   proper low-index subgroups containing H_badthru: ", List(cont, IndexInWholeGroup), "\n");
fi;
