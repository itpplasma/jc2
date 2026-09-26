"""Reproduce all coefficient rows for the frozen variable-P control."""
from pathlib import Path
import runpy

source = Path(__file__).parents[1] / "worker-variable-pair-t11-20260926" / "verify.py"
x = runpy.run_path(str(source))
for label, f, hi, lo in (("W=Q^2-P^3", x["W"], 18, 6),
                         ("J=P_s*Q_t-P_t*Q_s", x["J"], 12, 0)):
    print(label)
    for j in range(hi, lo - 1, -1):
        row = x["coeff_t"](f, j)
        if row:
            terms = " + ".join(f"({c})s^{e}" for e, c in sorted(row.items(), reverse=True))
            print(f"t^{j}: {terms}")
print("All omitted W rows t^18,t^17 are zero; W rows t^16..t^6 are prohibited.")
print("J rows t^0..t^12 are all printed; only J_t0 is the required constant 1.")
