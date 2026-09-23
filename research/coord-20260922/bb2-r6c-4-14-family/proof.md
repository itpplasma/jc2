# R6(c) s=7 two-cusp (4,14) family for p=t^4+4t: pi_1=Z at three samples

    CLAIM      For p=t^4+4t, Q(w)=w^7+a5 w^5+a3 w^3+a1 w (deepest level, s=7, type (4,14)), the
               two-bad-point locus is a1=70-6*a3, a5=-3*a3/10, a3 free (one-parameter family),
               third root t=-1 a smooth fold (q'(-1)=36*a3, nonzero for a3!=0). At the three
               rational samples a3 in {1,2,-3} the complement group of the resulting curve is Z.
    STATUS     EXACT-COMPUTATION-SCOPED (three rational members; x-projection sirocco braid
               monodromy + independent GAP low-index check; two independent singularity
               certifications). Author only, not reviewed. Checkpoint result, not a family proof.
    BASE       main@dceb9de8 (HEAD at freeze)
    CELL       FA/08 s.4 R6(c) = FA/06 s.9 R6(c): protected-rigid nonprimitive, I>=2, s>=7 member
               named as the first gap of `R/bb1-r6c-protected-rigid` (its section 5)
    MECHANISM  same as the (4,10) instance: if pi_1(A^2\C)=Z then every meridian generates G, so
               every local complement group acts transitively, contradicting C/267 s.1 (or closing
               via the abelian-complement automorphism consumer, IPWS)
    DEPENDS    torsion/42 normal form (C/277, scoped PASS); C/267 s.1 (IPWS) or abelian consumer
               (IPWS); `R/bb1-r6c-protected-rigid` for the s=5 (4,10) template and its controls
    CONTROLS   s.4 below; each fails at the same line as in the (4,10) packet
    FIRST GAP  only 3 of infinitely many a3 checked; no equisingularity proof, only matching
               discriminant patterns + matching pi_1 (evidence, not a deformation argument); the
               fold point a3=0 and other exceptional a3 (where two of the 10 nodes could collide)
               are not located exactly; y-projection (fibre B_14) not run (exceeds the 120s cap)

## 1. Building the family (`build.py`, `family.sage`)

Deepest level (torsion/42 s.2, C/277): q = Pol(Q(w)), w = p^{1/2} = t^2(1+4t^{-3})^{1/2},
Q monic of degree s=7. Only odd powers matter (even powers give a target shear y -> y+h(x),
C/277). Exact Laurent computation (sympy, `build.py`):

    Pol(w)   = t^2
    Pol(w^3) = t^6 + 6t^3 + 6
    Pol(w^5) = t^10 + 10t^7 + 30t^4 + 20t
    Pol(w^7) = t^14 + 14t^11 + 70t^8 + 140t^5 + 70t^2

so q = Pol(w^7) + a5 Pol(w^5) + a3 Pol(w^3) + a1 Pol(w). Bad points are common roots of
p' = 4(t^3+1) and q'. Reducing q'(t0) mod t0^3=-1 (three roots: t=-1 and the two roots of
t^2-t+1):

    q'(t0) = 12 a3 t0^2 + (2 a1 - 140) t0 - 40 a5     (exact, both projections cross-checked)

Vanishing at *both* roots of t^2-t+1 (the (4,10)-analogous two-cusp locus) forces the
coefficients of {1, t0} to vanish after t0^2 = t0-1:

    12a3 + 2a1 - 140 = 0  =>  a1 = 70 - 6a3
    -12a3 - 40a5 = 0      =>  a5 = -3a3/10

a3 is free: **one-parameter family**, matching the task's prediction. At t0=-1:
q'(-1) = 12a3 - 2a1 + 140 - 40a5 = 36a3 (exact, after substitution), a smooth fold whenever
a3 != 0. a3=0 is excluded from this family (it degenerates; not analyzed here).

## 2. Singularity certification, two methods, at a3 in {1, 2, -3} (`certify.sage`)

Ran under `timeout 120` per value; both methods agree for all three samples:

* **Method 1 (local, Taylor expansion at each bad point over Q(z), z^2-z+1=0).**
  `gcd(p',q') = t^2-t+1` exactly (only the two claimed points are bad); birationality
  `deg_T gcd(p(T)-p(t), q(T)-q(t)) = 1` (irreducible parametrization, normalization A^1); at
  each root, ord(X-X0)=2 and ord(Y-cX0)=3 for the matching c — an ordinary A_2 cusp, unibranch,
  same type as the (4,10) instance.
* **Method 2 (global, discriminant factorization).** x-discriminant (fibre B_4, deg_y F=4) has
  degree 27, pattern (1,1)(2,3)(10,2): one fold + one degree-2 factor with multiplicity 3 (the
  matched pair of A_2 cusps, braid exponent 3) + a degree-10 factor with multiplicity 2 (10
  ordinary nodes). y-discriminant (fibre B_14) degree 37, pattern (2,3)(10,2)(11,1), consistent.
  Identical pattern at a3 = 1, 2, -3.

This is one fold, two A_2 cusps and ten nodes for every sample checked; F is birational in both
projections (no vertical/horizontal asymptote correction needed for Zariski-van Kampen).

## 3. pi_1 at the three samples (`certify.sage`, `lowindex.sage`; sirocco, Sage 10.9)

x-projection (fibre B_4, ZvK on the affine plane), braid_monodromy under `timeout 120`:

| a3 | a5 | a1 | braids | sum expsum | time | G simplified | abelian invariants |
|---|---|---|---|---|---|---|---|
| 1  | -3/10 | 64 | 13 | 27 | 11.7s | `<x0 | >` | (0,) i.e. Z |
| 2  | -3/5  | 58 | 13 | 27 | 12.2s | `<x0 | >` | (0,) i.e. Z |
| -3 | 9/10  | 88 | 13 | 27 | 14.8s | `<x0 | >` | (0,) i.e. Z |

Independent second oracle (GAP `LowIndexSubgroupsFpGroup` on the sirocco presentation, a3=1):
exactly one conjugacy class of subgroups at every index 1..5 — the signature of Z, not of a
larger abelianization or a nonabelian group with the same rank. (Direct y-projection
braid_monodromy at fibre B_14 was attempted and killed by the 120s cap; it is not used as
a second oracle here — the low-index check plays that role, as it did for a3 fixed at the
(4,10) instance's oracle C.)

**Checkpoint answer: pi_1(A^2\C) = Z at all three sampled parameter values a3 in {1,2,-3}; the
family is abelian at every checked point, not the counterexample shape.**

## 4. Equisingular constancy on the connected good-parameter set (argument, not a proof)

The discriminant combinatorial pattern (1,1)(2,3)(10,2) in the x-projection is identical at
a3=1,2,-3 (degree-27 total, same multiplicities), and Method 1's local data (ord 2, ord 3 at
both bad points, gcd(p',q')=t^2-t+1 exactly, independent of a3) holds for *every* a3 by the
symbolic computation in s.1 — it was never specialized. So the equisingularity type (fold +
A_2 + A_2 + 10 ordinary nodes, all away from each other) is constant on the Zariski-open locus
where (i) the 10 nodes stay simple and mutually distinct (discriminant of the degree-10 factor
nonzero) and (ii) the fold point a3 != 0 does not collide with a node or a cusp. This locus is
a3 in Q minus a finite bad set (not yet located exactly, see first gap); it is connected (a
punctured affine line over R or C). ZvK braid monodromy is constant on such an equisingular
stratum up to a global conjugation of the braid group (Zariski's theorem for the fundamental
group of a family with constant combinatorics), so pi_1 = Z should hold on the whole good locus,
not merely at the three samples — but this is an argument sketch, not the deformation proof, and
the bad locus is not certified.

## 5. Controls (where each fails against this argument — identical to the (4,10) packet, s.4)

* Punctured-plane C* x C pairs: source is not A^2; C/267 s.1's "actual source point over a
  unibranch point" step is unavailable; fails at s.3's contradiction line.
* Danielewski etale maps A^2 -> Y_(l+1) (review-luna): target is Y, not A^2; ZvK on A^2 does not
  apply to Y minus a divisor; fails where s.3 invokes the affine ZvK theorem.
* Fold cusp W=(z^3+wz,w): proper, not etale — C would be a branch curve, not a nonproper
  divisor of a Keller map; the singleton-orbit step needs etaleness.
* Briancon (no mate): no Keller map exists to test against the consumer's hypothesis.
* 3D control (docs/control-normalization.md): its nonproper locus is a surface in A^3 with a
  smooth finite normalizer and a connection pole; the plane-curve ZvK / A^1-normalization
  hypotheses used in s.2-3 are dimension-two only.
* RK maps (registry line 217): source is not A^2; same failure as C* x C.

## 6. Scope, next step

Proved (ECS, three points): the s=7 two-cusp family is abelian at a3 = 1, 2, -3. Not proved:
the whole family, or its exclusion. This is a checkpoint, not a closure: s.4's argument would
close R6(c) at s=7 only after (a) locating the bad a3 locus exactly and (b) either a genuine
equisingular-deformation pi_1-invariance proof (Zariski / Libgober-type, not sketched here) or a
direct ZvK run at enough further samples to make non-detection of a nonabelian member
implausible. Next: locate the discriminant-of-node-factor bad locus in a3 (resultant computation,
timeout 120); if the good locus is all of a3 != 0, treat the family as ECS-excluded pending
review; then move to p = t^4+a t^2+b t rigid members (task's stated next target after s=7),
which changes p and needs the s.1 computation redone from Pol(w^{2k+1}) for the new p.

Files (this directory): build.py (sympy Laurent expansion), family.sage (family derivation
check), certify.sage (two-method singularity certification + x-proj sirocco pi_1), yproj.sage
(y-projection attempt, killed by timeout 120, kept as evidence of the gap), lowindex.sage (GAP
low-index second oracle). Each run under `timeout 120` except yproj.sage, which was launched
under `timeout 118` and hit the cap (exit 124), confirming it does not fit the budget as run.
