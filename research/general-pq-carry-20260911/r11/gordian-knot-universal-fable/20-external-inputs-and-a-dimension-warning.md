# R11-20: external inputs, with evidence classes — and a warning about dimension-uniform arguments

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**READING RECORD, not mathematics.** Nothing here is proved in this lane. Each
item carries its evidence class. Nothing in `01`-`19` depends on any item below
except where explicitly flagged.

## 1. A dimension warning that changes route selection

**Class: REPORTED, NOT PEER REVIEWED. Treat as context, never as an input.**

A literature sweep reports that T. Tao's blog, 21 July 2026, announces a
polynomial COUNTEREXAMPLE to the Jacobian conjecture in dimension 3 (credited to
L. Alpoge with model assistance, pending peer review), which would disprove JC
for every `n>=3`; the same post states that the plane case `n=2` remains open.

This lane does not rely on that report and does not need it. But if it stands it
has one immediate strategic consequence, which is worth recording whatever its
final status:

> **Any argument that would prove JC uniformly in all dimensions `n>=2` is
> wrong.** A route must use genuinely two-dimensional input.

Audited against this lane:
- `01`-`02` (Keller frame, Euler lift, Darboux rigidity): the frame construction
  works in any dimension, but the conclusion `C[x]^{V-lf}=C[P]` and the
  semigroup argument use that `(P,Q)` is a LOCAL COORDINATE SYSTEM at a point of
  the fibre, which is dimension-free. **These are dimension-uniform and
  therefore cannot close JC2 alone** — consistent with the fact that they do not.
- `03`-`13`, `15`-`18` (dicriticals, budgets, the different, Euler
  characteristics): these use the theory of divisors at infinity of a SURFACE,
  adjunction on a surface, and Riemann-Hurwitz for curves. Genuinely 2D.
- `19` (one variable suffices; Abhyankar-Moh-Suzuki): **the most strongly 2D
  statement in the lane.** AMS is false in higher dimensions (the Abhyankar-Moh
  epimorphism theorem is open/false beyond the plane), so Route G of `14` is
  exactly the kind of route the warning recommends.

## 2. Brunella's classification of complete polynomial vector fields

**Class: QUOTED, hypotheses NOT met by this lane's `V` without further work.**

M. Brunella, *Complete polynomial vector fields on the complex plane*,
Topology 43 (2004), 433-445. "Complete" means the holomorphic flow is defined
for all complex times and all initial points. Up to a polynomial automorphism of
`C^2`, every complete polynomial vector field is tangent to one of three
fibrations: (I) the levels of a coordinate; (II) the levels of a monomial pencil
`z^m w^n`; (III) the levels of a twisted pencil `z^m (z^l w + p(z))^n`. In each
case `V = v_1 + v_2` with `v_2` the general complete field tangent to the
fibration and `v_1` moving fibres to fibres.

**Relevance and the exact gap.** Case (II) is a structural match: our first
integral is `Q^m/P^n`, and `v_2` there is proportional to the weighted Euler
field `m z d/dz + n w d/dw`, which is exactly `02`'s `V` read in the target
coordinates. **But the hypothesis is completeness of `V`, which this lane does
NOT have:** by `02` Theorem 2.2 and `04` Theorem 5.1, `V` is complete iff the
pair is an automorphism. So Brunella's theorem is not circular in itself (its
proof assumes no Jacobian conjecture), but applying it here WOULD be circular
unless completeness is obtained independently. Recorded so that no successor
mistakes it for an available input.

## 3. Bialynicki-Birula / Gutwirth linearization

**Class: QUOTED-CHECKED, and NOT needed.** Every effective algebraic `C^*`-action
on `C^2` is linearizable. `02` Theorem 2.3 proves the instance this lane needs
from scratch, by graded Nakayama, so the external theorem is not used.

## 4. Jelonek's non-properness theorem

**Class: QUOTED, and NOT needed.** The non-properness set of a dominant
polynomial map `C^n -> C^n` is empty or of pure codimension one, and is
C-uniruled. `08` Theorem 2.1 proves the codimension-one purity this lane needs
from the Euler flow, without citation, and `18` Corollary 2b.3 sharpens the
uniruledness in the direction needed.

## 5. What the sweep did NOT find

- **No classification** of polynomial vector fields on `C^2` with constant
  nonzero divergence admitting a rational first integral. Only partial
  building blocks (Jouanolou 1979; Cerveau-Lins Neto 1991; Lins Neto 2002;
  Galindo-Monserrat 2014).
- **No theorem** stating that a polynomial vector field all of whose
  singularities are nondegenerate with the SAME eigenvalue ratio, and which has
  a rational first integral, is linearizable or of bounded degree. This is the
  statement `02` would need to close Route C, and it must be PROVED, not cited.

## 6. Open literature questions handed forward

Still unanswered at the time of writing, and directly load-bearing for Route G
of `14`:
 (i) is a polynomial submersion `C^2 -> C` with connected fibres a variable, or
     is there a published counterexample?
 (ii) can the generic fibre of a polynomial submersion of `C^2` have strictly
     negative Euler characteristic?
 (iii) the exact AMS statement and its one-place-at-infinity semigroup
     criterion.
`19` Corollary 2.3 quotes AMS in the form it needs; (i) and (ii) would close or
kill Route G outright.
