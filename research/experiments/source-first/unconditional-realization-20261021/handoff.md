Read base revision: 51a3e9ba6a17e36e4298e8ab1b5230da1d2fa5c3

VERDICT: LOCAL OBSTRUCTION FOUND at profile type (2); Theorem R as stated is false.

VERIFIED: At any actual affine missing prime of a polynomial plane map,
v(x)=-M<0<v(y)=a and v(J-kappa)>=1 force e>a-M.
Thus (-1,3,e=1) and (-1,3,e=2) cannot be realized by ANY such map.
The proof uses the volume inequality and a polynomial equality exclusion;
its two reconstructions include the actual full-normalization source adapter.

VERIFIED unconditional realization: every M,a>=1, including non-coprime
values, every e>=max(1,a-M+2), and every finite depth K are realized
with line image, f=1, actual missing prime, and nonconstant Jacobian.
The M=1 family also realizes the sharp index e=a.
Prescribed derivative jets of the constructed formal model can be matched;
arbitrary external finite data, f>1, several primes and W are not covered.

VERIFIED BEFORE/AFTER: remove mixed profiles a>M, 1<=e<=a-M from the
hypothetical Keller class; all remaining profiles and JC2 remain open.
The balanced exact-Keller exclusion is respected: our bound adds nothing
when a=M, and the prior balanced finite-order controls still pass.

VERIFIED finite-data refutation scope: one-prime impossibility arguments
using only the displayed constructed finite Keller data, at the stated
realizable profiles, without a degree bound or additional global input.
A blanket prohibition on finite local obstructions is false.

Files and SHA256 (relative to this owned directory):
result.md: cb569ea2cc452d4bcd8db3ddf27f8d475a76e1e75e04b9ec3ab41f21d8c42155
check.py: 3f0e94d8a920e682abfcd7d11b47c3347f73a45abdfc41fae5c5b96ad54e96c5
checks.json: ac29602e727d68ffafb01e5451090a3e6617dab4adf5388b63500b13b4e8d5d1
check.log: 0623a6cab960b6442362f757f55c57fef035cf7c7a096788e3ce79a63143b5b3
freeze.json: complete input/artifact manifest, including this handoff;
manifest excludes its own hash to avoid recursion.

Re-run from /Users/ert/proj/jc2:
MPLBACKEND=Agg /Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/unconditional-realization-20261021/check.py

VERIFIED checks: 109 exact SymPy checks passed, including positive,
negative actual-prime, sign-mutated, truncated-correction, and genuine
automorphism controls. Universal claims use the written proofs, not search.

HYPOTHESIS / first unproved implication: admissible e>a-M and arbitrary
prescribed marked finite data imply polynomial realization. In particular,
non-coprime e=a-M+1>0 is not settled here.

Recommended next step: controller independently reconstructs theorem B,
especially equality exclusion, and theorem A's unit-inversion and actual
full-normalization arguments. Stop the all-profile claim at (2); do not
promote or launch higher-profile work from these author-only results.
