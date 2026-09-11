# JC2 — sole live dashboard

## Immutable target and status

Target: original unrestricted plane Jacobian Conjecture over C, with all four
polynomial inverse identities, or an exact genuine Keller counterexample.
Original unrestricted JC2 remains **OPEN**. New paper results below are AUTHOR
PROOFS unless an explicit independent review says otherwise. Self-checks,
finite-field searches and normalized-tail certificates are not terminal proof.

The pre-correction dashboard is preserved verbatim at
`docs/history/PLAN-before-forced-scalar-correction-20260911.md` (original blob
`ee6342a4198b1a38e9c13cbdde6c3e3a1e5567d4`). Earlier snapshots remain in
`docs/history/`. The retracted beta=9 R3 degree-drop claim is historical only
and MUST NOT be reused.

## Retained residual setting

The active direct reduction has primitive two-line top forms

    P_top=(x^alpha y^beta)^p,
    Q_top=(x^alpha y^beta)^q,
    0<alpha<beta, gcd(alpha,beta)=1,

with the recorded rectangle/strip, arithmetic and endpoint conditions. Keep all
Magnus constants, every original descent condition, marked data and the full
Jacobian equations. The coefficient cover, source-root cover and actual Keller
extension remain distinct objects.

## Best current p,q-independent structure

The active reader map is `research/general-pq-carry-20260911/README.md`;
provenance and prior art are in `PROVENANCE.md` and `LITERATURE.md` there.
For

    A=D^p+LD+E,
    S=sum_r a_r A^(r/p),

the repository has exact author proofs for:

1. block rule

       k=(p-1)i+p j-r;

2. one generating function for all normalized block numerators F_k;
3. differential chain

       partial_L F_k=partial_E F_(k+1);

4. exact boundary syzygy

       F_p=-(L/p)F_1;

5. mixed higher ladder operator relating arbitrary differential/block shifts;
6. Euclidean quotient chain and Hankel-defect degree drop;
7. a safe actual-Laurent first-tail lower bound which explicitly avoids the
   retracted leading-degree proxy;
8. the post-scalar differential recursion

       n T'_(n+k-1)
       + sum_j ((n+k-j-1)u'_j T_(n+k-j-1)
                +(n-j)u_j T'_(n+k-j-1)) = 0,

   hence in particular T'_n=0;
9. the source-character constant ladder: only one new complex integration
   constant can enter per beta-block, and only in the constant-in-t carry;
10. the universal endpoint-mode theorem.  If A_0=H^p,B_0=H^q and r is the
    first non-compositional x-order before the forced Jacobian order, then

       r=k Delta,
       p b-q H^(q-p)a = c_k H^(q-k),

    for 1<=k<=q;
11. the nonlinear endpoint Magnus-jet recursion: the scalar c_k above is not a
    new local parameter.  After earlier columns are removed, the only new
    endpoint term at x^(k Delta) is the fixed global Magnus column

       a_(q-k) H^(q-k).

These are structural inputs, not a universal JC2 obstruction yet.

### Endpoint stop rule

The fixed mode

    x^(k Delta) H^(q-k)

contains exactly `(w-kappa)^(Delta(q-k))`, which is precisely the original
polynomial-descent requirement on the x^(k Delta) target slice.  Therefore
**local marked divisibility alone cannot eliminate fixed Magnus modes**.  Do
not repeat that lane.  A further obstruction must use relations among modes,
post-scalar tails, the opposite endpoint, or the actual finite normalization.
See `endpoint-mode-descent-saturation.md`.

## Massive p,q conjecture-mining campaign

The completed massive run contains 1,704 verified artifacts and 4,089,600
finite-field systems. Exactly two samples were modularly consistent. Both are
reductions of the same sparse p=6,q=9,beta=3,s=2 family

    D=t^3+c t, L=t^2+c, E=0.

Exact characteristic-zero replay shows 24 zero negative tails followed by

    [t^-25]S=-7/384,

so there is no genuine scalar survivor. The all-c explanation is proved in
`research/general-pq-carry-20260911/search/truncated-survivor-theorem.md`.
The finite campaign remains conjecture-mining evidence only.

## Retained p=6,q=9 exclusions

The earlier author proofs, at their recorded hypotheses, exclude successively
low approximate-sixth-root remainder bands. In particular, for odd beta>=5,
fixed Magnus constants and actual source-descending data, the combined proved
scope reaches

    deg R < 7 beta/4.

The exact 5 beta/3 boundary uses source-root character/descent; adjacent open
bands have stronger scalar exclusions. These are scoped p=6,q=9 results, not a
whole residual-sector theorem.

## CORRECTION at beta=9, deg R=16

The first continuation of `research/next-69-remainder-20260911` incorrectly
set the sixth and seventh polynomial parts to zero. That crosses the prescribed
nonzero scalar tail. The correction is frozen in
`forced-scalar-correction.md` and the old `s-1` R3 degree-drop is explicitly
RETRACTED in `degree-drop.md`.

For n=6 beta the actual target is

    T_1=...=T_(n-2)=0,
    T_(n-1)=sigma !=0.

Therefore only

    [D^j S_-]_+=0, 1<=j<=5,

is available. At j=6,

    P6=[D^6 S_-]_+=sigma t+rho,
    rho=T_n in C.

Do not use any post-scalar zero-tail equation.

## Correct beta=9, deg R=16 state

Put beta=9,s=7. The valid first-five equations give

    deg Pi=5, deg N=3, deg Q=1,
    E=A L+B Pi+C N+D0,
    H=alpha Pi+beta1 N+gamma Q,

with eta!=0, C=1/(6eta), and B!=0. Define

    R1=(3/8)L^2-D Pi,
    R2=L Pi-D N,
    R3=L N-D Q.

The valid prefix puts R1,R2 in the finite span of L,Pi,N,Q,1 and expresses J
linearly in R3. Thus R3 is the only new Euclidean remainder at this stage.

The corrected forced-scalar carrier is

    E6=18 Omega D+LH+E Pi+X1+Y1-18Z7
      =-18(sigma t+rho).

Its high-degree coefficients and monic Euclidean long division determine
r_8,...,r_2 of R3 successively; r_1 is determined by sigma. The only remaining
new coefficient-field carry is the constant term r_0.  The universal
post-scalar recursion proves rho in C, not an arbitrary rational function.

The beta=9,deg R=16 family remains OPEN.

## Zero-end reduction of the remaining carry

Use the signed-strip chart

    Delta=beta-alpha,
    x=z^beta,
    w=z^Delta t,

and hatted objects.  At x=0 the small remainder degree and the proper-power
leading locus force an exact sixth power:

    Ahat(0,w)=H(w)^6,
    Rhat(0,w)=0,
    H=(w-kappa)^Delta J(w),  deg H=9.

Consequences proved on main:

1. filtered monic division makes the complete quotient chain polynomial;
2. the first-five equation boosts divisibility to

       x^(4Delta+2) | Nhat,
       x^(4Delta+3) | Qhat,R3hat;

3. the invariant Laurent scalar satisfies

       ord_x r0 >= -14Delta+3;

4. let a=ord_x Lhat and U be its first nonzero x-slice.  Then

       either a>=ceil((3Delta+1)/2),
       or deg_w U<=5;

5. original marked multiplicity plus deg_w Rhat<=16 forces early remainder
   slices to vanish.  For beta=9 the baseline orders improve to

       Delta : 1 2 4 5 7 8
       ord_x Rhat,Lhat >= 1 1 3 4 4 5

   before using extra marked-root multiplicity;
6. in the shallow degree-five branch, if b=ord_x Pihat=2a, then

       ord_x Nhat=2a+4Delta,
       ord_x R3hat=3a+4Delta,

   and the first R3hat slice has w-degree six;
7. the highest quotient coefficients form a pure-power ladder.  Writing
   l7=[w^7]Lhat,

       [w^5]Pihat=(3/8)l7^2,
       [w^3]Nhat=(3/8)l7^3,
       [w^1]Qhat=(3/8)l7^4,

   and the first-five relation gives

       ord_x l7 >= ceil((3Delta+q(Delta))/2),

   with values 2,4,7,9,13,14 for Delta=1,2,4,5,7,8;
8. if Delta>=4 and H has EXACT marked multiplicity Delta, then no remainder
   can occur before x^Delta.  Hence every early correction forces

       ord_(w-kappa) H >= Delta+1.

   In particular an early Delta=8 branch forces H=(w-kappa)^9 and therefore
   kappa=0.

### Finite shallow endpoint shapes

Combining the root-correction and marked-slice constraints gives:

- Delta=8: first remainder order 4 is impossible; current bound is >=5, and
  any order <8 forces H to have multiplicity 9;
- Delta=7: at order a=4 the entire first remainder slice is

      R_4=c(w-kappa)^14;

  the first quotient slice is explicitly linear,

      Pi_8=(3/8)c^2(w-28kappa),

  Nhat first appears at x^36 and R3hat at x^40;
- Delta=5: order 3 is impossible, hence first order >=4; an order <5 forces
  extra marked-root multiplicity;
- Delta=4: order 2 is impossible; at order 3,

      R_3=(w-kappa)^12 K,  deg K<=2,

  and any order <4 forces extra marked-root multiplicity.

The universal endpoint-mode theorem says that the Delta=7 order-four target
correction is composition-tangent.  The first new non-compositional direction
is at x^7 and is exactly the fixed global Magnus mode a_8 H^8.  This mode
saturates original local descent, so that fact alone is NOT a contradiction.

## Infinity reduction of r0

Let

    delta=max_j deg_z(u_j)/j >0.

The existing infinity theorem gives the proper-power leading symbol

    A_*=G^2.

Let D_* be the leading symbol of the approximate sixth root.  Since

    R_*=G^2-D_*^6,
    deg_t R_*<=16,

factorization

    G^2-D_*^6=(G-D_*^3)(G+D_*^3)

forces

    G=D_*^3,
    R_*=0.

Monic division propagates this strict infinity-filtration drop through
L,Pi,N,Q,R3.  Therefore

    deg_z r0 <162 delta.

Since r0 is source-root invariant, r0 in C(x), x=z^9, and the signed strip has
delta<=alpha. Hence

    deg_x^+(r0)<=18alpha-1.

Together with the zero-end result,

    supp_x(r0) subset [-14Delta+3, 18alpha-1],

with a stronger lower bound `3a-14Delta` in a shallow degree-five branch.
This is the first valid two-sided strict support improvement on the same
remaining scalar carry.  It does not yet empty the band.

## Current primary mathematical task

The active p=6,beta=9 task is now finite-dimensional:

    close r0 and the finite endpoint slices without reintroducing
    arbitrary carry functions.

Highest-priority attacks:

1. propagate the FIRST nonzero infinity graded correction through the quotient
   chain and identify its fixed Magnus mode, not just its support bound;
2. use the finite shallow endpoint shapes above together with fixed Magnus
   coefficients and the next non-saturated tail relation;
3. combine the finite Laurent band for r0, rho in C, and the one-complex-
   constant-per-beta-block theorem to force composition or a source-character
   contradiction;
4. if a local endpoint mode merely saturates original descent, STOP that local
   lane and use global/tail information instead.

Parallel p,q task: upgrade the block generating function, differential/ladder
identities, endpoint-mode theorem and Euclidean-Hankel chain into a recursive
statement forcing either composition, a controlled fixed-Magnus mode, or a
source-character obstruction for arbitrary admissible p,q.

## Mandatory guardrails

- Do not aim at universal scalar-tail emptiness; abstract scalar solutions are
  known.
- Do not identify coefficient, source-root and Keller-sheet covers.
- Do not infer actual Laurent order from leading t-degree of a negative D-power.
- Do not call a partial/truncated tail solution a survivor.
- Do not reuse the retracted R3 `s-1` degree-drop claim.
- Do not set any tail after T_(n-1) to zero.
- Preserve all zero-coefficient strata, fixed-Magnus hypotheses and original
  descent equations.
- Fixed endpoint Magnus modes exactly saturate local marked descent; a repeated
  one-end divisibility check is not a producer.
- Stop a route if its next statement merely renames the residual JC2 hard core.

The independent same-branch boundary-valuation route remains the second active
line. The universal original-coefficient radical certificate remains a valid
terminal consumer but still lacks a proved producer.