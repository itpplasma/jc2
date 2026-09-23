"""Checkpoint mu=2e: count transitive (4,6) end actions (ledger presentation, residue degree one,
meridian type e 1^e) for mu=2e.  Reuses enum() of the w8r2 ledger unchanged (imported)."""
import sys, time
sys.path.insert(0, "../w8r2-r6b-edge-source-ledger")
import enum_46_actions as L
e = int(sys.argv[1]); mu = 2*e
for a in (1, 5, 7, 9):
    t0 = time.time(); N = L.enum(2, 2, 3, a, mu, e)
    print(f"a={a} mu={mu} e={e} classes={N} ({time.time()-t0:.1f}s)", flush=True)
