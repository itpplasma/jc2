# Independent review: A1 fixed-degree (Theorem R, Corollary ST#, Prop N)

Fresh reviewer, base `4abaefc6`. Reran `check_exact.py` (28/28 PASS,
unchanged) and cross-checked `oracle_singular.sing`/`oracle_branches.py`/
`oracle_briancon.py` logs against the README's numeric claims (e_p, alpha_p,
genera all match). Wrote a fresh oracle `oracle_review.py` (11/11 PASS)
using methods independent of the author's scripts and of each other.

## What the fresh oracle checks, and how it differs

1. **Genus 0 of the R1 fibre**: re-derived `k->(s,t)` from scratch via
   `sympy.solve({K=k,P=T})` instead of trusting the closed forms; a single
   branch returns, confirming birationality without `Singular genus()`.
2. **Coordinate-invariance of omega**: proved symbolically, for generic
   `s,t`, that `ds/P_t = dx/P_y` along the fibre (`x=s+t,y=t`). This
   resolves a real trap: `check_exact.py`'s `om` uses `diff(P,t)` alone,
   which is not `P_y=P_t-P_s`; the two forms coincide identically on the
   fibre by the classical invariance of the Poincaré residue of
   `dx^dy/(P-T)` under the unimodular change `(s,t)->(s+t,t)`. No bug.
3. **alpha_p=2/5** at the oversized root via symbolic `limit`, not mpmath
   root-finding: same answer, different method.
4. **Identity (4)**: `mu=3` recomputed from the numerator degree of
   `Q_T(k)`, independent of the author's bookkeeping; `3+1+0-2=1+1` holds.
5. **Lemma P disconnection**: `G` evaluated directly on parametrisations of
   the three components of `{P=0}`, confirming `0,0,-4/27`.

## Assessment

Theorem R (1)-(4) is standard curve differential calculus (implicit
differentiation, termwise Laurent integration, residue criterion), correctly
executed. Corollary ST# is an immediate restatement of the classical "exact
iff residues and periods vanish" criterion. Theorem F / Lemma P
(Galois-averaging; `dG|_{TZ}=0` on a connected smooth fibre) are correct and
standard. Proposition N's identity (4) is a tautological Riemann-Hurwitz
count and checks out.

The R1 control is the load-bearing piece for "no all-order lower bound," and
it is correct: `Jac(P,Q)=1`, fibre genus 0, oversized root at `k=infinity`
(`e=5, alpha=2/5`), and `Q_T=G/T^2` solves the recursion to all orders with
fixed `deg G=9`; the only defect (`D=T^2`) is vacuous for an actual Keller
pair (`D=1`, Theorem F(2)). Scope-limiting, not defect-inducing: T1's
"terminal formulation" is a strategic reading consistent with the theorem
but not itself part of it; section 6's reopening trigger is correctly left
open.

## Card

| Item | Verdict |
|---|---|
| Theorem R (1)-(4) | Correct, standard, no gap |
| Corollary ST# | Correct, immediate consequence |
| Theorem F / Lemma P | Correct, standard |
| Proposition N / identity (4) | Correct (tautological R-H count) |
| R1 exact control (crux) | Correct; confirmed by 3 independent methods |
| Author's `om`=`ds/P_t` | Verified equal to `dx/P_y`, not a bug |
| T1 "terminal formulation" | Strategic reading, consistent, not itself a theorem |
| Novelty claim | Consistent: classical residue theory only |
| Numeric oracles | Cross-checked against README, consistent |
| **Overall** | **INDEPENDENT-PASS-WITH-SCOPE** |
