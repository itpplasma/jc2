# G14 full-normalizer branch divisor: the marked-value term

24 September 2026. **NARROWED.** The finite normalizer has a global trace-
discriminant identity containing the marked branch divisor of `p`. The reviewed
full-Jacobian ledger supplies no identity for its residue-branch or conductor
terms, so the identity does not yet force the fold values to coincide.

## Exact claim and scope

Let `F=(P,Q): A^2 -> A^2` be an actual Keller pair, with
`dP wedge dQ = kappa dx wedge dy`, `kappa != 0`. Put
`R=C[U,V]`, with `U=P`, `V=Q`, `K=Frac(R)`, and let `A` be the full integral
closure of `R` in `C(x,y)`, of rank `mu`. Assume the complete nonproper locus
is the singleton irreducible curve `D=V(h)` and its finite birational
normalization is

```text
nu: C_t -> D,        nu(t)=(p(t),q(t)),        deg(p,q)=(4,5).
```

This packet identifies a global source-normalizer discriminant in which the
critical values of the *same* restriction `p=P|D^nu` occur. It does not show
that the discriminant has the G14 repeated-fold factor. The component control
with distinct values is not used as an actual-source realization.

## Full-normalizer discriminant identity

Let `E` range over **all** height-one primes of `A` above `(h)`, without
selecting only primes already marked as source-missing. Write

```text
epsilon_E = ord_E(h),
f_E       = [Frac(A/E) : Frac(R/(h))].
```

The actual missing primes over `D` are among these `E` and retain their own
source markings. Localization at the DVR `R_(h)` gives

```text
                         sum_(E over h) epsilon_E f_E = mu.       (1)
```

Indeed, `A tensor_R R_(h)` is a finite torsion-free module over a DVR, hence
free of rank `mu`. Its reduction modulo `h` has length `mu`; decomposing that
length at the maximal ideals over `(h)` gives (1). No prime or residue degree
is discarded.

Normalize each curve `E`, obtaining `E^nu`, and let
`rho_E:E^nu -> D^nu` be the induced finite map. Its degree is `f_E`. The
coordinate `P` on `E^nu` is the composite

```text
g_E = p o rho_E : E^nu -> A^1_P,
deg(g_E)=4 f_E,
```

and `Q` is the restriction of the same target mate `Q` (not an independently
chosen curve function). Let `O_E=C[A/E]`; it is a finite torsion-free,
hence free, `C[P]`-algebra of rank `4 f_E`. Its generic trace pairing is
nondegenerate in characteristic zero, so its discriminant `Delta_E(P)` is a
nonzero polynomial, defined up to a nonzero scalar. Let

```text
R_p       = sum_(c: p'(c)=0) (e_c(p)-1)[c]       (finite ramification),
B_p       = p_* R_p                              (finite branch divisor),
R_rho_E   = ramification divisor of rho_E,
B_rho_E   = (g_E)_* R_rho_E,
I_E       = sum_(a in A^1) length_(C[P])_a(E^nu/O_E)[a].
```

Then the following equality of effective divisors on the `P`-line holds for
each `E`:

```text
div(Delta_E) = f_E B_p + B_rho_E + 2 I_E.                       (2)
```

For the normalization, the discriminant divisor is the pushforward of the
ramification divisor of `g_E`. The composition formula
`R_(p o rho_E)=R_rho_E+rho_E^*R_p` gives
`(g_E)_* rho_E^*R_p=f_E p_*R_p=f_E B_p`. Passing from the normal ring
`O_(E^nu)` to the order `O_E` multiplies the discriminant by the square of
the basis-index determinant; its valuation at `a` is twice the module length
`length_a(O_(E^nu)/O_E)`. This proves (2), including the local conductor
correction at every finite point.

Weighting every prime by its full pullback multiplicity and summing (2) gives
the source-global relation

```text
    sum_(E over h) epsilon_E div(Delta_E)
       = mu B_p + sum_(E over h) epsilon_E (B_rho_E + 2 I_E).    (3)
```

Thus the marked branch divisor occurs with the full field-degree coefficient
`mu`, while residue-cover branching and every curve-order/conductor defect
remain explicit. The nonnormality correction `I_E` is kept separate from the
G08 closed-point source excess `sum_(r in Z_i)(d_r-e_i)`; no equality between
those two quantities is asserted.

## What the marked term says

Under the target profile, `p` has three simple critical points: one marked by
the isolated `A4`, and two marked smooth folds. Hence `deg(B_p)=3`. If the
fold values are distinct and all three critical values differ, `B_p` has
three simple support points. If the two fold values coincide at `a`, their
marked contribution is `2[a]`; the A4 point contributes its own unit at its
critical value, unless that value also coincides. Equivalently, the
normalization discriminant `Disc_t(p(t)-P)` has a repeated root at `a` exactly
when multiple marked simple critical points lie over `a`.

Equation (3) is a coefficient-level normalizer invariant, stronger than a
degree count. It still has two uncontrolled source terms: the branch divisors
of all residue maps `rho_E`, and the conductor divisors `I_E`. The surface
Jacobian's divisorial ramification indices alone do not determine either
term's support on the `P`-line.

## First unsupported bridge

The reviewed G08 identities retain every actual missing prime, every
target-polar divisor, and signed completion order; they give source-coordinate
degree sums such as `deg_z(P)=4A+B_P`, `deg_z(Q)=5A+B_Q`. The local full-J
expansion at an actual prime gives only the pointwise normal-jet equation

```text
rho'(p' b_1-q' a_1) = kappa h_0  (normal index 1),
rho'(p' b_1-q' a_1) = 0          (normal index >1).
```

Those formulas constrain generic divisorial orders and first normal
coefficients. They give no formula for `div(Delta_E)` on the `P`-line and no
relation that cancels or fixes `B_rho_E` and `I_E` in (3). Target-polar
components remain in `B_P,B_Q` on the common resolution; they lie outside the
finite pullback `pi^{-1}(D)` and no reviewed identity links their signed sums
to (3). The already-reviewed local first-jet control has distinct fold values
and satisfies the leading Jacobian equation, but is not a global source.

For precision, the all-polar part of the reviewed ledger is retained as

```text
B_P = mu + sum_(H_P,m>0) u_E d_P(E) - sum_(H_P,m<=0) q_E d_P(E),
B_Q = mu + sum_(H_Q,m>0) u_E d_Q(E) - sum_(H_Q,m<=0) p_E d_Q(E),
a=4A+B_P,     b=5A+B_Q,
mu=1+sum_i e_i+sum_i sum_(r in Z_i)(d_r-e_i).
```

Here `H_P,H_Q` are the complete target-polar sets on the common model,
including their nonpositive source-projection orders; `u_E=m_E-q_E` on `H_P`
and `u_E=m_E-p_E` on `H_Q`. `A` sums all actual missing primes over the
degree-ray components. These terms and the closed-point source excess remain
in the source ledger; the point-order formula supplies no coefficient-level
map from them to the `P`-line divisor in (3).

The exact missing source adapter is therefore a comparison theorem for the
**codimension-two finite discriminant** of the complete normalizer over the
marked `P`-line: it must express or bound the right-hand residue/conductor
terms of (3) using the full common-model Jacobian, all actual-prime point
excesses, and all target-polar/completion contributions, and then isolate
the marked fold factor of `B_p`. A relation only for total degree, generic
ramification, or the total slice length cannot distinguish a repeated root
from three distinct roots. This is a scoped no-go for the present
divisorial-order/first-jet adapter, not for every possible source-global
constraint.

## Frontier handoff

```text
MODE / RESULT: DISCOVER / NARROWED
CLAIM AND SCOPE: actual singleton (4,5) source; equation (3) for every
  normalizer prime above D, retaining residue degrees, ramification weights,
  the same Q action, and normalization conductor lengths.
EVIDENCE: finite DVR length gives (1); Riemann-Hurwitz/different plus the
  trace-discriminant index formula gives (2)-(3).
FIRST GAP: no source identity computes the full normalizer discriminant on
  the P-line from the full-J order/polar ledger or isolates its marked fold
  factor after residue branching and conductor terms.
SURVIVING CONDITIONAL SUFFIX: if an actual-source theorem makes the marked
  fold part of B_p have a repeated root, the reviewed G14 consumer remains
  available under its isolated-A4, finite-contact/infinity, and based
  source-action contracts.
NON-CLAIMS: no actual source with distinct fold values; no G14 admission;
  no based-meridian extension; no unrestricted JC2 result.
```

Sharpness is **L2 -> L3**: the missing claim is now an explicit
full-normalizer discriminant comparison with the exact residue-branch and
conductor terms in (3). The equivalence wall is **approaching**, not reached;
proving a source-specific bound for those terms could be easier than G14
admission, but no such bound is supplied here. Next test: derive a
full-common-model formula for the discriminant of `A/(h)` over `C[P]`,
including all target-polar/completion contributions, and check whether its
marked factorization constrains `B_p`.

## Provenance

The exact source-side context is the reviewed finite-boundary carrier theorem
in `docs/finite-boundary-carrier.md` and the full-normalizer fiber identities
in `docs/plane-boundary-and-fibers.md`. The G14 source-admission, distinct-fold
component control, G14 source-Jacobian adapter, and equal-fold consumer are
the cited scoped inputs in
`research/coord-20260924/strategy-execution/{G14-45-source-admission,G14-45-SINGLETON-CLOSURE,G14-source-jacobian-adapter,G14-quartic-profile-admission}/`.
The distinct-fold curve remains a non-Keller control. This packet does not
change PLAN, proof graph, registry, or route ledger.
