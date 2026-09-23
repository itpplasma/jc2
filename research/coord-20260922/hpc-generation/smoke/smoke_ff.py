# smoke_ff.py -- FF pipeline (engine braid monodromy -> GAP ff.g) on the published controls: T34 (3,4) and the
# (4,5) curves A1, A2, A3, c295, F4 at index <= 9 (published: 66 / 10 transitive actions, max D = 0), plus the
# frozen-data exporter cross-check (scan.g's own Scan on our export vs the published d_*.g transitive counts).
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
import paths, ffjob
from smoke import coeffs
CUR = {"T34": ("t^3+t^2", "9*t^4+11*t^3+3*t^2"), "A2": ("t^4+2*t^2+t", "24*t^5+40*t^3+15*t^2"),
       "A3": ("t^4-t^2+t", "24*t^5-20*t^3+15*t^2"), "c295": ("-5*t^4-2*t", "4*t^5+t^2"), "F4": ("t^4-t^2", "12*t^5-10*t^3")}
if __name__ == "__main__":
    wd = sys.argv[1]; os.makedirs(wd, exist_ok=True)
    for tag in sys.argv[2:]:
        p, q = CUR[tag]
        r = ffjob.run_curve(dict(cid=tag, family="control", pc=coeffs(p), qc=coeffs(q)), budget=1800, workdir=wd, levels=[9])
        lv = r.get("levels", [{}])
        print(f"{tag}: {r['status']} G ngens={r.get('ngens')} abinv={r.get('abinv')} types={r.get('types')} "
              f"index<=9: trans {lv[-1].get('trans')} fail {lv[-1].get('fail')} star {lv[-1].get('star')} "
              f"maxD_star {lv[-1].get('maxD_star')} maxD_all {lv[-1].get('maxD_all')} triples {lv[-1].get('triples')} "
              f"flags {len(r.get('flags', []))} [{r.get('total_s')}s]", flush=True)
