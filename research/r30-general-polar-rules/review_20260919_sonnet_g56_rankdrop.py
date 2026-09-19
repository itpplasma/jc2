"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent verification for R30 node 27 (q=3 [2,2,1,1] S=1 rank-drop g5/g6)
and its Lean consumer JC2Formal/R30/Q3TwoTwoOneOneRankDrop.lean.

Two independent legs, neither a repeat of the checker's own msolve call:

(A) Direct polynomial-identity re-expansion (own sympy code) of every
    `ring`-closed Lean lemma: the g5-difference identities
    (q51-q50=16p^3*hZero etc.), the g6-difference identities
    (g61-g60=-8p^3*kZero etc.), and the two large Bezout identities
    `54 = va*Q5+vh*h+vc*g6+vk*k+v0*(z*D-1)`. The Lean polynomials are
    extracted programmatically from the .lean source (regex, not by hand)
    to avoid transcription error. This independently confirms the Bezout
    certificates ARE genuine polynomial identities, not merely something
    Lean's `ring` tactic happened to accept.
(B) Term-for-term comparison of the Lean g5/g6 numerators against a FRESH
    re-run of the actual research checker's Sage algorithm (reproduced via
    `check_q3_two-two-one-one_g56_rankdrop.py`'s own SAGE_WORKER with two
    extra print statements dumping the full polynomials, not just their
    fingerprints) -- confirming the Lean transcription is value-identical
    to the real computation, not just fingerprint-matched.

Run: python3 review_20260919_sonnet_g56_rankdrop.py
"""
import re
from pathlib import Path

import sympy as sp

# The Lean formalization repository is normally the sibling checkout
# ../jc2-formal of this research repository (see AGENTS.md / CLAUDE.md
# routing). When this script runs from an isolated review worktree (not
# itself checked out next to jc2-formal), fall back to the fixed host path
# used by this reviewer's actual environment.
_candidates = [
    Path(__file__).resolve().parents[2].parent / "jc2-formal"
    / "JC2Formal" / "R30" / "Q3TwoTwoOneOneRankDrop.lean",
    Path("/home/ert/proj/jc2-formal/JC2Formal/R30/Q3TwoTwoOneOneRankDrop.lean"),
]
LEAN_PATH = str(next(c for c in _candidates if c.exists()))
NAMES = ["q50", "q51", "qm50", "qm51", "g60", "g61", "gm60", "gm61",
         "hZero", "hMinusOne", "kZero", "kMinusOne",
         "leakageLZero", "leakageLMinusOne",
         "localizingZero", "localizingMinusOne",
         "vaZero", "vcZero", "vkZero", "v0Zero", "vhZero",
         "vaMinusOne", "vcMinusOne", "vkMinusOne", "v0MinusOne", "vhMinusOne"]

p, r, T, z = sp.symbols("p r T z")
env = {"p": p, "r": r, "T": T, "z": z}


def extract_lean_defs(path, names):
    src = open(path).read()
    exprs = {}
    for name in names:
        pattern = re.compile(
            r"def " + re.escape(name) + r" \{K.*?\}.*?:=\n((?:  .*\n?)+)")
        m = pattern.search(src)
        assert m, f"definition {name} not found in {path}"
        text = " ".join(line.strip() for line in m.group(1).strip().splitlines())
        text = text.replace("^", "**")
        # Lean applies leakageL{Zero,MinusOne} as functions of (p, r, T);
        # substitute back to plain names since we keep everything in one
        # flat (p, r, T, z) environment here.
        text = text.replace("leakageLZero p r T", "leakageLZero")
        text = text.replace("leakageLMinusOne p r T", "leakageLMinusOne")
        exprs[name] = sp.sympify(text, locals={**env, **exprs})
    return exprs


L = extract_lean_defs(LEAN_PATH, NAMES)
print(f"[extract] pulled {len(L)} polynomial definitions directly from")
print(f"    {LEAN_PATH} by regex (no hand transcription).")

# --- (A) re-expand every `ring`-closed Lean identity independently ---
assert sp.expand(L["q51"] - L["q50"] - 16*p**3*L["hZero"]) == 0
assert sp.expand(L["qm51"] - L["qm50"] - 16*p**3*L["hMinusOne"]) == 0
print("[A] PASS: zero_g5_difference / minus_one_g5_difference re-expanded to 0")

assert sp.expand(L["g61"] - L["g60"] - (-8)*p**3*L["kZero"]) == 0
assert sp.expand(L["gm61"] - L["gm60"] - 8*p**3*L["kMinusOne"]) == 0
print("[A] PASS: zero_g6_difference / minus_one_g6_difference re-expanded to 0")

lhs_zero = (L["vaZero"]*L["q50"] + L["vhZero"]*L["hZero"] + L["vcZero"]*L["g60"]
            + L["vkZero"]*L["kZero"] + L["v0Zero"]*L["localizingZero"])
assert sp.expand(lhs_zero - 54) == 0
lhs_minus = (L["vaMinusOne"]*L["qm50"] + L["vhMinusOne"]*L["hMinusOne"]
             + L["vcMinusOne"]*L["gm60"] + L["vkMinusOne"]*L["kMinusOne"]
             + L["v0MinusOne"]*L["localizingMinusOne"])
assert sp.expand(lhs_minus - 54) == 0
print("[A] PASS: zero_bezout_identity / minus_one_bezout_identity both")
print("    independently re-expand to the exact constant 54.")
print("[A] Consequence checked: q50=q51=0,p!=0 => hZero=0; g60=g61=0 => kZero=0;")
print("    with localizingZero=0 (D invertible) the Bezout identity forces 54=0,")
print("    a characteristic-zero contradiction -- exactly msolve's unit ideal [-1].")

# --- (B) compare against a FRESH re-run of the actual research checker's
# Sage algorithm (reproduced 19 Sep 2026 by inserting two print() calls
# dumping str(contacts[5]) / str(contacts[6]) into a private copy of
# check_q3_two-two-one-one_g56_rankdrop.py's SAGE_WORKER and running
# `sage <that file>`; output recorded verbatim below). ---
fresh_checker_output = {
    ("q50", "q51"): (
        "64*p^6 + 128*p^5*r + 48*p^4*r^2 - 16*p^4*T - 96*p^3*T - 72*p^2*r*T + 27*T^2",
        "192*p^6 + 192*p^5*r + 48*p^4*r^2 + 16*p^4*T - 144*p^3*T - 72*p^2*r*T + 27*T^2"),
    ("g60", "g61"): (
        "256*p^8*r + 256*p^7*r^2 + 64*p^6*r^3 - 256*p^7*T - 192*p^6*r*T - 704*p^6*T"
        " - 1152*p^5*r*T - 432*p^4*r^2*T + 32*p^5*T^2 + 144*p^4*T^2 + 720*p^3*T^2"
        " + 540*p^2*r*T^2 - 189*T^3",
        "512*p^9 + 768*p^8*r + 384*p^7*r^2 + 64*p^6*r^3 + 384*p^7*T + 192*p^6*r*T"
        " - 1728*p^6*T - 1728*p^5*r*T - 432*p^4*r^2*T - 32*p^5*T^2 - 144*p^4*T^2"
        " + 1080*p^3*T^2 + 540*p^2*r*T^2 - 189*T^3"),
    ("qm50", "qm51"): (
        "192*p^6 + 192*p^5*r + 48*p^4*r^2 - 16*p^4*T + 144*p^3*T + 72*p^2*r*T + 27*T^2",
        "64*p^6 + 128*p^5*r + 48*p^4*r^2 + 16*p^4*T + 96*p^3*T + 72*p^2*r*T + 27*T^2"),
    ("gm60", "gm61"): (
        "512*p^9 + 768*p^8*r + 384*p^7*r^2 + 64*p^6*r^3 - 384*p^7*T - 192*p^6*r*T"
        " + 1728*p^6*T + 1728*p^5*r*T + 432*p^4*r^2*T - 32*p^5*T^2 - 144*p^4*T^2"
        " + 1080*p^3*T^2 + 540*p^2*r*T^2 + 189*T^3",
        "256*p^8*r + 256*p^7*r^2 + 64*p^6*r^3 + 256*p^7*T + 192*p^6*r*T + 704*p^6*T"
        " + 1152*p^5*r*T + 432*p^4*r^2*T + 32*p^5*T^2 + 144*p^4*T^2 + 720*p^3*T^2"
        " + 540*p^2*r*T^2 + 189*T^3"),
}
for (name0, name1), (s0, s1) in fresh_checker_output.items():
    e0 = sp.sympify(s0.replace("^", "**"), locals=env)
    e1 = sp.sympify(s1.replace("^", "**"), locals=env)
    ok0 = sp.expand(L[name0] - e0) == 0
    ok1 = sp.expand(L[name1] - e1) == 0
    print(f"[B] {name0}/{name1} vs fresh checker re-run: identical == "
          f"{ok0 and ok1}")
    assert ok0 and ok1

print("[B] PASS: all 8 Lean g5/g6 numerators are TERM-IDENTICAL to a freshly")
print("    re-executed run of the actual research checker's Sage computation")
print("    (not merely fingerprint-matched) -- confirms the Lean docstring's")
print("    claim of an exact algebraic port of the note-27 certificate packet.")
