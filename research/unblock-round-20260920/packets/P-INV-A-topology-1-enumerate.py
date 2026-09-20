"""INV-A-topology-1: torsion filter on admissible sheet monodromies.

For each model branch divisor D (given by a standard Zariski-van Kampen
presentation of G = pi_1(C^2 - D) on meridian generators) and each mu <= MUMAX,
enumerate transitive rho: G -> S_mu whose meridian images satisfy
   (i)  fix(rho(m_i)) >= 1 for every component i     [d_i >= 1]
   (ii) sum_i moved(rho(m_i)) <= mu - 1              [(E2), rho-visible form]
then compute H_1(H;Z), H = rho^{-1}(Stab(0)), by Reidemeister-Schreier + Fox +
Smith normal form, and REJECT rho iff H_1(H) has a nontrivial elementary divisor.

Run:  python3 P-INV-A-topology-1-enumerate.py [MUMAX]
"""
import importlib.util, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("core", os.path.join(HERE, "P-INV-A-topology-1-core.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

MUMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
a, b, c = 0, 1, 2
def braid(i, j):  return [(i, 1), (j, 1), (i, 1), (j, -1), (i, -1), (j, -1)]
def comm(i, j):   return [(i, 1), (j, 1), (i, -1), (j, -1)]

MODELS = {
 "NODE  D = two transverse smooth branches (xy=0), k=2":
   dict(ngen=2, rels=[comm(a, b)], comps=[[a], [b]], strategy="centralizer"),
 "CUSP  D = cuspidal cubic x^2=y^3, G=B_3, k=1":
   dict(ngen=2, rels=[braid(a, b)], comps=[[a, b]], strategy="braid2"),
 "TWOCUSP  D irreducible, 3 strands, two cusps, k=1":
   dict(ngen=3, rels=[braid(a, b), braid(b, c)], comps=[[a, b, c]], strategy="braid3chain"),
 "CUSPTRANS  D = cuspidal curve + unlinked transverse component, k=2":
   dict(ngen=3, rels=[braid(a, b), comm(a, c), comm(b, c)], comps=[[a, b], [c]], strategy="braid2cent"),
 "CUSPNODE  D = cuspidal curve + component meeting it in one node, k=2":
   dict(ngen=3, rels=[braid(a, b), comm(b, c)], comps=[[a, b], [c]], strategy="braid2cent"),
}

def admissible(gens, comps, mu):
    if not C.is_transitive(gens, mu):
        return False, "not transitive"
    total = 0
    for comp in comps:
        fixes = [C.n_fixed(gens[g]) for g in comp]
        if len(set(fixes)) != 1:
            return False, "meridians of one component are not conjugate"
        if fixes[0] < 1:
            return False, "d_i = 0"
        total += mu - fixes[0]
    if total > mu - 1:
        return False, "sum m_i > mu-1"
    return True, ""

def raw_tuples(model, mu, P, reps):
    """Yield generator tuples with the pinned generator ranging over cycle-type reps."""
    st = model["strategy"]
    cent_cache = {}
    def cent(p):
        if p not in cent_cache:
            cent_cache[p] = [q for q in P if C.mult(p, q) == C.mult(q, p)]
        return cent_cache[p]
    for ct, r in reps.items():
        if C.n_fixed(r) < 1:
            continue
        if st == "centralizer":
            for y in cent(r):
                yield (r, y)
        elif st == "braid2":
            for y in P:
                if C.mult(C.mult(r, y), r) == C.mult(C.mult(y, r), y):
                    yield (r, y)
        elif st == "braid3chain":          # r is the MIDDLE meridian b
            Sb = [x for x in P if C.mult(C.mult(x, r), x) == C.mult(C.mult(r, x), r)]
            for x in Sb:
                for z in Sb:
                    yield (x, r, z)
        elif st == "braid2cent":           # r is a; c commutes with b (and with a for CUSPTRANS)
            both = (len(model["rels"]) == 3)
            Sa = [y for y in P if C.mult(C.mult(r, y), r) == C.mult(C.mult(y, r), y)]
            ra = cent(r)
            for y in Sa:
                pool = [z for z in ra if C.mult(y, z) == C.mult(z, y)] if both else cent(y)
                for z in pool:
                    yield (r, y, z)


def candidates(model, mu):
    """Admissible tuples, deduplicated up to conjugacy by the pinned generator's centralizer."""
    P = C.all_perms(mu)
    reps = C.cycle_type_reps(mu)
    pinned = 1 if model["strategy"] == "braid3chain" else 0
    cent_cache = {}
    n_raw = 0
    seen = set()
    out = []
    for tup in raw_tuples(model, mu, P, reps):
        n_raw += 1
        ok, why = admissible(list(tup), model["comps"], mu)
        if not ok:
            continue
        r = tup[pinned]
        if r not in cent_cache:
            cent_cache[r] = [q for q in P if C.mult(r, q) == C.mult(q, r)]
        key = min(tuple(C.mult(C.mult(C.inv(g), x), g) for x in tup) for g in cent_cache[r])
        if key in seen:
            continue
        seen.add(key)
        out.append(tup)
    return n_raw, out


def main():
    print("MUMAX =", MUMAX)
    grand = dict(adm=0, rej=0)
    for name, model in MODELS.items():
        print("\n" + "=" * 72)
        print("MODEL " + name)
        print("  relators:", model["rels"], " components:", model["comps"])
        tot_adm = tot_rej = 0
        for mu in range(1, MUMAX + 1):
            t0 = time.time()
            n_rej = 0
            profiles = {}
            rejected = []
            n_cand, adm_list = candidates(model, mu)
            n_adm = len(adm_list)
            for gens in adm_list:
                rank, tors = C.abelianization(list(gens), model["rels"], mu)
                key = (tuple(C.cycle_type(gens[g]) for g in range(model["ngen"])), rank, tuple(tors))
                profiles[key] = profiles.get(key, 0) + 1
                if tors:
                    n_rej += 1
                    rejected.append((gens, rank, tors))
            tot_adm += n_adm; tot_rej += n_rej
            print("  mu=%d  raw tuples=%-8d admissible classes=%-6d rejected(torsion)=%-4d  %.1fs"
                  % (mu, n_cand, n_adm, n_rej, time.time() - t0))
            for key in sorted(profiles):
                cts, rank, tors = key
                print("      cycle types %s -> H_1 = Z^%d + %s   (%d classes)"
                      % (list(cts), rank, list(tors) if tors else "0", profiles[key]))
            for g, rank, tors in rejected[:4]:
                print("      *** REJECTED rho =", g, " H_1 = Z^%d + %s" % (rank, list(tors)))
            if len(rejected) > 4:
                print("      ... %d further rejected rho suppressed" % (len(rejected) - 4))
        print("  TOTAL over mu<=%d: admissible=%d  rejected=%d" % (MUMAX, tot_adm, tot_rej))
        grand["adm"] += tot_adm; grand["rej"] += tot_rej
    print("\n" + "=" * 72)
    print("GRAND TOTAL admissible rho (all models, mu <= %d): %d" % (MUMAX, grand["adm"]))
    print("GRAND TOTAL rejected by the torsion filter:        %d" % grand["rej"])
    print("VERDICT:", "SOME admissible rho WAS rejected" if grand["rej"]
          else "NO admissible rho was rejected -> filter empty in this range")

main()
