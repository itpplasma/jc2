"""Generate the first colliding-order slices outside the adaptive theorem."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
(HERE / "cases-open").mkdir(parents=True, exist_ok=True)

for p, q, alpha, beta in ((6, 9, 5, 9), (6, 9, 7, 9),
                           (6, 9, 5, 11), (6, 9, 7, 11),
                           (8, 12, 9, 13)):
    # The affine high direction is the final base slot, hence t^(p+1).
    # It remains present even when the newly restored term has smaller degree.
    for delta in range(2, min(p + 4, p * beta - 1)):
        i = max(1, delta - p * (beta - alpha))
        for value in (-1, 1):
            remainder_degree = max(delta, p + 1)
            case = {
                "p": p, "q": q, "alpha": alpha, "beta": beta,
                "a": 1, "b": 1, "base": [0] * p,
                "direction": [0] * (p - 1) + [1],
                "restored": [[i, delta, str(value)]],
                "remainder_degree": remainder_degree,
                "classification": "colliding-order high line",
                "adaptive_theorem_applies": (
                    beta > ((q + p - 1) // p) * remainder_degree),
            }
            name = f"p{p}q{q}-a{alpha}b{beta}-j{delta}-v{value}.json"
            (HERE / "cases-open" / name).write_text(json.dumps(case, indent=2) + "\n")
