"""For each (4,6) end class at mu=2e (ledger enumeration, same filters), record w_inf with
ell_1 restricted to the e-cycle of t equal to t^w_inf.  Coupling test (*) of proof.md s.3:
w_inf = +-(2 - 2 N_k) mod e, N_k = (a+5)/2 - e (sum of node intersection numbers)."""
import sys, itertools
sys.path.insert(0, "../w8r2-r6b-edge-source-ledger")
import enum_46_actions as L
def classes(m, r, s, a, mu, e):
    n = mu; t = L.cyc(n, tuple(range(e)))
    allp = list(itertools.permutations(range(n))); roots = {}
    for g in allp: roots.setdefault(L.pw(g, r), []).append(g)
    cent = [g for g in allp if L.comp(g, t) == L.comp(t, g)]
    out = {}
    for q in allp:
        h = L.pw(q, m)
        if L.comp(h, t) != L.comp(t, h): continue
        h_, m0, l0, l1 = L.cable_words(q, t, m, a)
        if not all(l1[i] < e for i in range(e)): continue
        h0 = L.comp(l0, L.pw(m0, r*s))
        for x in roots.get(h0, []):
            y = L.comp(L.inv(m0), x)
            if L.pw(y, s) != h0 or len(L.orbit([x, y, t, q], 0)) != n: continue
            key = min(tuple(L.comp(L.comp(c, g), L.inv(c)) for g in (x, y, q)) for c in cent)
            w = [k for k in range(e) if all(l1[i] == L.pw(t, k)[i] for i in range(e))]
            out[key] = tuple(w)
    return out
if __name__ == "__main__":
  e = int(sys.argv[1]); mu = 2*e
  for a in (5, 7, 9):
      cl = classes(2, 2, 3, a, mu, e)
      if not cl: continue
      Nk = (a + 5)//2 - e; pred = (2 - 2*Nk) % e
      ws = sorted(cl.values())
      print(f"a={a} e={e} mu={mu} classes={len(cl)} N_k={Nk} w_inf list={ws} "
            f"pred +:{pred} -:{(-pred) % e}")
