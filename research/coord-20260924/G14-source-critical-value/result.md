# G14 actual-source critical values: full-normalizer discriminants

24 September 2026. **NARROWED.** The complete normalizer yields a
source-global branch-discriminant identity containing the marked critical
values of `p=P|D^nu`. The current full-Jacobian and slice-length identities do
not constrain its residue-branch/contact terms, so the two smooth-fold values
remain unforced.

## Claim and scope

Let `F=(P,Q):A^2->A^2` be an actual Keller pair with constant nonzero
Jacobian and singleton complete nonproper locus `D`. In the reviewed common
ordered frame let

```text
nu:C_t -> D,   nu(t)=(p(t),q(t)),   deg(p,q)=(4,5),
```

with `p'` having three simple roots, one marking the isolated `A4` point and
two marking smooth simple projection folds. Seek a source-global relation
forcing the two fold values to agree, or a distinct-value consumer. This
packet finds neither. It sharpens the missing relation to the marked branch
divisor inside an explicit full-normalizer trace-discriminant formula. The
reviewed G14 consumer remains conditional on its complete profile, exact
finite-contact/infinity contract, and based source-action transfer.

## Whole-source slice and mate data

Use the project finite-boundary carrier
`C_F=(A^vee/A) direct-sum A/I_Z`, which retains all actual missing primes.
Because its support is the singleton `D` and it is pure of dimension one,
its generic length

```text
r = length_(R_(h)) (C_F)_(R_(h)) = sum_(Z_i over D) e_i f_i
```

is the full missing-sheet defect on `D`. The map `D->A^1_P` is finite of
degree four. Thus `M=Gamma(D,C_F)` is torsion-free over `C[P]`, hence free,
of rank `4r`; every slice, including a critical slice, has length

```text
dim_C M/(P-a)M = 4r.                                           (1)
```

Let `G(P,Y)` be the monic minimal polynomial of `q(t)` over `C(P)`.
Birationality gives `deg_Y G=4`, and integrality gives `G in C[P,Y]`. On the
generic support, `Q` acts on `M` with characteristic polynomial `G^r`.
For roots `t_1,...,t_4` of `p(t)-P`, the normalization discriminant factors
as

```text
Disc_Y G(P,Y)
  = c Disc_t(p(t)-P)
       product_(i<j) ((q(t_i)-q(t_j))/(t_i-t_j))^2,   c in C^*. (2)
```

The product is symmetric in the roots. It records finite contacts where two
normalization points have the same `Q` value, so the unmarked discriminant
does not by itself isolate fold branching. Formula (1) is branch-value blind:
two folds at one `P` value contribute intersection length `4r`; two distinct
fold values contribute `2r` at each slice plus the remaining `2r` at each
slice from the other points. Both patterns fit (1).

## Full-normalizer discriminant identity

Let `R=C[P,Q]`, `A` be its full integral closure in `C(x,y)`, and
`pi:Spec(A)->Spec(R)` have degree `mu`. Let `h=0` define `D`. Range over
**every** height-one prime `E` of `A` above `(h)`, including all actual
missing primes and any other valuation components. Put

```text
epsilon_E = ord_E(h),
f_E       = [Frac(A/E):Frac(R/(h))].
```

The finite DVR length identity is `sum_(E over h) epsilon_E f_E=mu`.
Normalize `E`, with finite residue map `rho_E:E^nu->D^nu` of degree `f_E`,
and set `g_E=p o rho_E:E^nu->A^1_P`. Write `O_E=C[A/E]`, a finite
torsion-free and therefore free `C[P]`-algebra of rank `4f_E`; let
`Delta_E(P)` be its trace discriminant. Let `R_p` be the finite ramification
divisor of `p`, `B_p=p_*R_p`, `R_rho_E` the ramification divisor of `rho_E`,
`B_rho_E=(g_E)_*R_rho_E`, and

```text
I_E = sum_(a in A^1) length_(C[P])_a(E^nu/O_E)[a].
```

For every `E`, composition of curve differents and the order-index formula
give

```text
div(Delta_E) = f_E B_p + B_rho_E + 2 I_E.
```

Weighting by every pullback multiplicity yields

```text
sum_(E over h) epsilon_E div(Delta_E)
   = mu B_p + sum_(E over h) epsilon_E (B_rho_E + 2 I_E).     (3)
```

This is an actual full-normalizer identity. The restriction of the same source
polynomial `Q` is retained as a distinguished element of every `O_E` (and
induces the `q(t)` used in `G`); the trace discriminant itself is that of the
whole `C[P]`-order, not the discriminant of a separately chosen `Q`-operator.
No curve control or independent mate is substituted. `I_E` records the
conductor/index correction at all finite singular points.
It is not identified with the G08 source Euler excess
`sum_(r in Z_i)(d_r-e_i)`.

For the stated quartic, `deg B_p=3`: each simple critical point contributes
one unit at its critical value. The marked fold equality is precisely that
the two fold units in `B_p` have common support. Three distinct critical
values give three simple support points; coincident fold values give a
coefficient two at the common fold value (with the A4 unit retained at its
own value unless it also coincides).

## First gap and surviving conditional suffix

The reviewed G08 full-Jacobian ledger retains all actual missing primes,
target-polar divisors, signed completion orders, and closed-point excesses:

```text
a=4A_src+B_P,   b=5A_src+B_Q,
B_P=mu+sum_(H_P,m>0)u_E d_P(E)-sum_(H_P,m<=0)q_E d_P(E),
B_Q=mu+sum_(H_Q,m>0)u_E d_Q(E)-sum_(H_Q,m<=0)p_E d_Q(E),
mu=1+sum_i e_i+sum_i sum_(r in Z_i)(d_r-e_i).
```

Here `A_src=sum_i m_i f_i` is the complete-source weighted degree of the actual
missing primes in this singleton `(4,5)` sector (the general common-ray
definition is `sum_i m_i f_i n_{j(i)}`); `a=deg_z(P)` and `b=deg_z(Q)` in the
reviewed common source frame. The remaining symbols are the full signed G08
polar ledger: `H_P,H_Q` are all target-polar components on the common model,
`u_E=m_E-q_E` on `H_P`, and `u_E=m_E-p_E` on `H_Q`.

The local first-normal-jet equation is pointwise and has no finite-value term.
These reviewed identities provide no comparison with the codimension-two
normalizer discriminant (3): they do not determine the residue-branch terms
`B_rho_E`, the conductor divisors `I_E`, or the marked factor of `B_p`.
Target-polar components remain present in `B_P,B_Q`; no cited identity links
their signed contributions to (3). The exact missing source adapter is a
comparison between (3) and the full common-model Jacobian, including those
polar/completion terms and every actual-prime point excess, that isolates the
marked fold factor after residue branching and contact corrections.

If a new actual-source theorem forces the two marked fold units of `B_p` to
share their value, the reviewed G14 consumer still applies under its existing
A4, allowed-contact/infinity, based-frame, and action-transfer hypotheses.
No distinct-fold actual source, distinct-value consumer, G14 profile
admission, or unrestricted JC2 result is established here.

## Package boundary

- **Owner / output:** `/root/g14_source_critical_value_bridge`;
  `research/coord-20260924/G14-source-critical-value/`.
- **Dependency slice:** the complete finite-boundary carrier, the reviewed
  full-normalizer fiber/DVR facts, the G08 signed source ledger, and the scoped
  G14 source-admission/Jacobian/profile packets. The G18 packets delimit the
  based-meridian transfer suffix.
- **Closest control:** the reviewed distinct-fold `(4,5)` component curve and
  formal first-normal jets; neither is an actual Keller source. They show why
  curve-level or pointwise-jet arguments do not settle the source claim.
- **Decisive falsifier for a forced-equality theorem:** an actual Keller source
  satisfying the full stated profile with distinct smooth-fold values. No such
  source is constructed here.
- **First checkpoint achieved:** equations (1)–(3) identify the complete
  carrier's branch-blind slice length and the full-normalizer marked-branch
  divisor with its exact residue and order-index corrections. The remaining
  test is whether a source/Jacobian comparison controls those corrections.
- **Consumer:** the reviewed conditional G14 mixed-fold consumer, only after
  equal-fold profile admission and its exact contact/infinity and based
  source-action hypotheses.

## Frontier handoff

```text
MODE / RESULT: DISCOVER / NARROWED
FIRST GAP: no source identity isolates the marked fold factor of B_p from
  residue branching and conductor/contact terms in (3).
SHARPNESS: L2 -> L3; the missing bridge is an explicit full-normalizer
  discriminant comparison. Equivalence wall: approaching, not reached.
NEXT TEST: compare (3) with the full common-model Jacobian divisor, retaining
  H_P, H_Q, all completion components, and the source Euler excess; test
  whether that comparison constrains the marked factor of B_p.
```

The detailed independent lanes are preserved in
`discriminant-approach/result.md` (complete-carrier slice and `Q`-action) and
`normalizer-divisor-approach/result.md` (residue/conductor discriminant
identity). Neither lane uses the component curve as a Keller realization.
The scoped source premises and closest controls are the reviewed G14 source
admission, singleton closure, source-Jacobian adapter, quartic-profile
admission, and G18 fold-value-erasure packets; their exact paths and content
hashes, together with the local carrier and G08 inputs, are recorded in
`freeze.json`. No authority files were changed.
