"""Rank filter, found while executing the torsion filter.

LEMMA (proved in the packet).  For a Keller pair with nonproper set S_F,
  H_1(X - Sigma; Z) = Z^(#irreducible components of Sigma)   (X = A^2),
and Sigma -> S_F is finite unramified of degree d_i over h_i, so
  #comp(Sigma) = sum_i #comp(Sigma over h_i) <= sum_i d_i <= sum_i fix(rho(m_i)),
the last step because m_i >= moved(rho(m_i)).  Also #comp(Sigma) >= k.
Hence for every admissible rho:      k <= rank H_1(H) <= sum_i fix(rho(m_i)).

Run:  python3 P-INV-A-topology-1-rankfilter.py [MUMAX]
"""
import importlib.util, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("core", os.path.join(HERE, "P-INV-A-topology-1-core.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
E = type(sys)("enum")
src = open(os.path.join(HERE, "P-INV-A-topology-1-enumerate.py")).read().rsplit("\nmain()", 1)[0]
E.__dict__["__file__"] = os.path.join(HERE, "P-INV-A-topology-1-enumerate.py")
exec(compile(src, "enum", "exec"), E.__dict__)

MUMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
print("MUMAX =", MUMAX)
print("Columns: T = rejected by TORSION, R = rejected by RANK (rank > sum_i fix_i),")
print("         L = rejected by rank < k, S = SURVIVES both filters.\n")

grand = dict(adm=0, T=0, R=0, L=0, S=0)
for name, model in E.MODELS.items():
    print("=" * 74)
    print("MODEL " + name)
    comps = model["comps"]; k = len(comps)
    tot = dict(adm=0, T=0, R=0, L=0, S=0)
    for mu in range(1, MUMAX + 1):
        t0 = time.time()
        n_raw, adm = E.candidates(model, mu)
        lines = []
        cnt = dict(T=0, R=0, L=0, S=0)
        for gens in adm:
            rank, tors = C.abelianization(list(gens), model["rels"], mu)
            sumfix = sum(C.n_fixed(gens[comp[0]]) for comp in comps)
            tag = "S"
            if tors: tag = "T"
            elif rank > sumfix: tag = "R"
            elif rank < k: tag = "L"
            cnt[tag] += 1
            lines.append((tuple(C.cycle_type(gens[g]) for g in range(model["ngen"])),
                          rank, tuple(tors), sumfix, tag, gens))
        tot["adm"] += len(adm)
        for key in "TRLS": tot[key] += cnt[key]
        print("  mu=%d  admissible=%-4d  T=%-4d R=%-4d L=%-3d SURVIVE=%-4d  %.1fs"
              % (mu, len(adm), cnt["T"], cnt["R"], cnt["L"], cnt["S"], time.time() - t0))
        prof = {}
        for ct, rank, tors, sumfix, tag, gens in lines:
            key = (ct, rank, tors, sumfix, tag)
            prof.setdefault(key, []).append(gens)
        for key in sorted(prof):
            ct, rank, tors, sumfix, tag = key
            print("      %s  types %s  H_1 = Z^%d + %s   sum_i d_i <= %d   (%d classes)"
                  % (tag, list(ct), rank, list(tors) if tors else "0", sumfix, len(prof[key])))
            if tag == "S":
                for g in prof[key][:2]:
                    print("            SURVIVOR rho =", g)
    print("  TOTAL mu<=%d: admissible=%d  T=%d  R=%d  L=%d  SURVIVE=%d"
          % (MUMAX, tot["adm"], tot["T"], tot["R"], tot["L"], tot["S"]))
    for key in grand: grand[key] += tot[key]
    print()

print("=" * 74)
print("GRAND TOTAL admissible rho (mu <= %d): %d" % (MUMAX, grand["adm"]))
print("  rejected by torsion      : %d" % grand["T"])
print("  rejected by rank upper   : %d" % grand["R"])
print("  rejected by rank lower   : %d" % grand["L"])
print("  SURVIVING both filters   : %d" % grand["S"])
