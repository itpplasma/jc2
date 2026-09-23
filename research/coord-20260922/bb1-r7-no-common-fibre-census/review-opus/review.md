# Review: R7 no-common-fibre census (bb1-r7-no-common-fibre-census)

## Card (10 lines)
- Verdict: **FAIL** (first bad bridge: proof.md s.0/s.1, identity (*)).
- (*) d f f'' = (d-1) f'^2 characterizes f = c(t-t0)^d, i.e. only the fibre a=0, not f-a = c(t-t0)^d.
- Author method returns a false negative on a positive control (pencil with beta=3, a=7 found "unit ideal").
- Both author "methods" (Groebner, GF(20011) scan) use the same flawed identity: not independent.
- GF(p) scan over beta in GF(p) only can never certify nonexistence over C.
- Repair (reviewer's, needs its own fresh review): free-a system is the unit ideal for A,B,C,G + Q branches.
- Birationality (author's secondary gap) holds for A,B,C,G; intersection counts 10,15,15,16,16 confirmed.
- Scope even after repair: 4 hand-picked curves, affine-linear coordinates only, no Keller source.
- Closes no RED cell; excludes nothing; not an obstruction to Theorem A beyond linear coordinates.
- Flag: no-progress. Base 15837cbd; reviewer oracles in this directory.

## Frozen inputs
Base commit 15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5 (files untracked). sha256 prefixes: proof.md 7f9129d1fb436c5f,
census2.py 7bbbcb272e9407ba, verify2.py 3fcbd71c6d9b9481, intersect.py ac59139c201bce1f, census.py fbd6b1452210142c,
verify.py 14d54a45684aa3d7. Consumer read: connector Theorem A (multi-active-fixed-core/proof.md s.0, IPWS by Luna),
whose hypothesis is p_i(t) = a + c_i (t-t_i)^{r_i} with ONE free a in C.

## 1. First bad bridge
proof.md s.1 asserts: f has a totally ramified fibre at some a iff d f f'' - (d-1) f'^2 == 0.
That is false. The identity is equivalent to (f^{1/d})'' = 0, i.e. f = c(t-t0)^d with fibre value a = 0.
For f = c(t-t0)^d + a one gets d f f'' - (d-1) f'^2 = a c d^2 (d-1) (t-t0)^{d-2}, nonzero for a != 0.
Reviewer check: f = (t-1)^4 + 5 gives residual 240 (t-1)^2, although x^{-1}(5) is one point.
Since x = X + beta Y + c has a free translation c, the correct test is on f - a with a unknown,
equivalently f' = m (t-t0)^{d-1}. All five author scripts (census, census2, verify, verify2)
test only a = 0. For A,B,C,G one has P(0)=Q(0)=0, so the tested condition is essentially f = c t^d.
Positive control on the author's own code path: P = (t-1)^4 + 7 - 3(t^3-t), Q = t^3 - t.
The coordinate X + 3Y has the one-point fibre over 7. census2.ramified_locus returns ([], unit=True).
So the author's certificate cannot distinguish ramifiable from non-ramifiable curves.

## 2. Independence of the cross-check
verify2.py recomputes the same coefficient list from the same identity (*); it copies the
characterization, so it is not an independent behavioral oracle. It also scans beta only in GF(20011).
Zero roots there does not exclude roots in the algebraic closure, so it cannot certify nonexistence over C.
The Groebner result over Q is the only proof-grade step, and it proves the wrong statement.

## 3. Reviewer repair (outcome true, certificate new)
Two different code paths, both with the fibre value free:
- oracle_q.py: Groebner basis over Q of the coefficients of P + bQ - a - lc (t-t0)^d in (a,b,t0).
  The result is [1] for A,B,C,G; the beta = infinity branch Q - a - lc_Q (t-t0)^{deg Q} is also [1].
- oracle2.py: no Groebner. f' = P' + bQ' has t0 forced linearly by its subleading coefficient.
  The remaining coefficient conditions are univariate in b; their gcd over Q is 1 for A,B,C,G.
  Q' is not a pure power for all four curves.
  Controls: (t-1)^4+5 is detected ("pure power"); the pencil control returns gcd = b - 3.
Hence the stated per-curve conclusion (no one-point fibre of any affine-linear coordinate) is TRUE
for A,B,C,G. Since the repair is reviewer-authored, it needs its own fresh review before any promotion.
A dimension count explains this: for d = deg P >= 4, f' pure power imposes d-1 conditions on (b,t0).
It is overdetermined by d-3, so a generic curve fails. The per-curve result is expected and has little information.

## 4. Other claims
- Birationality (author's secondary gap): geom.py gives gcd_s((P(s)-P(t))/(s-t), (Q(s)-Q(t))/(s-t)) = 1
  over Q(t) for all four curves. The implicit resultants are irreducible of degree 4,5,5,4. Gap closed.
- Intersection counts: deg_t F_v(eta_u(t)) with the implicit F_v is 10,15,15,16,16. This matches intersect.py.
  It is an affine count with multiplicity (squarefree degrees 10,14,15,13,15, so A-B, A-C, G-C have tangencies).
- "5 smallest pairs by bidegree" is ordering WITHIN the sample {A,B,C,G} only. It is not a census of all
  curve pairs of bounded degree. The title word "census" overstates it.
- Affine-linear scope (author's own first gap) stands. Theorem A allows any polynomial coordinate system.
  For a curve with deg Q = 3, e.g. x = X - g(Y) changes p = P - g(Q), and this is untested.

## 5. Applicability, dependencies, controls
- No actual-source link: A,B,C,G are not shown to be active non-properness components of any Keller map.
  The result says only that Theorem A's hypothesis fails for these geometric curves in linear coordinates.
  It is a non-applicability observation, not an exclusion. The "claimed-exclusion" flag is a mislabel.
- Dependencies: only Theorem A's statement (IPWS). Nothing else is consumed.
- Controls: nothing is excluded, so the plane-/mate-lacking controls (C* x C, Danielewski, fold, Briancon,
  3D control) cannot be contradicted. The author's N/A markings are acceptable. The one control that bites
  is the computational positive control in s.1, and the author's method fails it.

## 6. Reproduction (each run under timeout 120, all finished in seconds)
    timeout 120 python3 oracle_q.py; timeout 120 python3 oracle2.py; timeout 120 python3 geom.py
