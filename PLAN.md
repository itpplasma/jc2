# JC2 — sole live dashboard

## Immutable target and status

Target: original unrestricted plane Jacobian Conjecture over C, with all four
polynomial inverse identities, or an exact genuine Keller counterexample.
Original unrestricted JC2 remains **OPEN**. New paper results below are AUTHOR
PROOFS unless an explicit independent review says otherwise. Self-checks,
finite-field searches and normalized-tail certificates are not terminal proof.

The preceding dashboard is preserved verbatim at
`docs/history/PLAN-before-forced-scalar-correction-20260911.md` (original blob
`ee6342a4198b1a38e9c13cbdde6c3e3a1e5567d4`). Earlier snapshots remain in
`docs/history/`.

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

2. universal generating function for all block numerators F_k;
3. differential chain

       partial_L F_k=partial_E F_(k+1);

4. exact boundary syzygy

       F_p=-(L/p)F_1;

5. mixed higher ladder operator relating differential/block shifts;
6. Euclidean quotient chain and Hankel-defect degree drop;
7. a safe actual-Laurent first-tail lower bound which explicitly avoids the
   retracted leading-degree proxy;
8. the post-scalar differential recursion

       n T'_(n+k-1)
       + sum_j ((n+k-j-1)u'_j T_(n+k-j-1)
                +(n-j)u_j T'_(n+k-j-1)) = 0,

   hence in particular T'_n=0.

These are structural inputs, not a universal JC2 obstruction yet.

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

## CORRECTION at the beta=9, deg R=16 frontier

The recent `next-69-remainder-20260911` continuation originally made one
incorrect inference: it called the sixth and seventh polynomial parts zero.
That crosses the prescribed nonzero scalar tail.

For n=6 beta the actual target is

    T_1=...=T_(n-2)=0,
    T_(n-1)=sigma !=0.

Therefore only

    [D^j S_-]_+=0, 1<=j<=5,

is available. At j=6,

    P6=[D^6 S_-]_+=sigma t+rho.

The correction is frozen in
`research/next-69-remainder-20260911/forced-scalar-correction.md`.
The former claimed `s-1` remainder degree drop is explicitly RETRACTED in
`degree-drop.md`. Do not use it.

## Correct current beta=9, deg R=16 frontier

For beta=9,s=7 the valid first-five equations give

    deg Pi=5, deg N=3, deg Q=1,
    E=A L+B Pi+C N+D0,
    H=alpha Pi+beta1 N+gamma Q,

with eta!=0 and C=1/(6 eta). Define

    R1=(3/8)L^2-D Pi,
    R2=L Pi-D N,
    R3=L N-D Q.

The valid prefix proves R1,R2 lie in the finite span of L,Pi,N,Q,1 and
expresses J linearly in R3. Thus R3 is the only new Euclidean remainder at
this stage.

The corrected sixth equation is the forced-scalar carrier

    E6=18 Omega D+LH+E Pi+X1+Y1-18Z7
      =-18(sigma t+rho).

Its degree-eight coefficient forces

    B != 0

and fixes the leading coefficient of R3. Euclidean long division then gives a
triangular recursion: coefficients r_8,...,r_2 of R3 are fixed successively by
the zero high-degree coefficients of E6, and r_1 is fixed by sigma. The only
remaining new coefficient-field carry is the constant term r_0.
See `top-remainder-constraints.md` and `triangular-r3.md`.

The universal post-scalar differential recursion further proves

    rho=T_(6 beta) in C

because A is depressed. Thus the final constant equation is driven by a fixed
complex integration constant, not an arbitrary rational function.

The beta=9,deg R=16 family is still OPEN: no theorem yet prevents the invariant
constant-in-t terms from absorbing a nonconstant r_0.

## Next mathematical task

Primary task:

    close the final scalar carry r_0 at beta=9,deg R=16

using only valid information. Preferred attacks are:

1. combine rho in C with the source-root character and original descent/support
   bounds on the constant-in-t terms of the triangular R3 equation;
2. derive a further differential equation for r_0 from the post-scalar tail
   recursion and the first-five quotient relations;
3. force exact composition/degree reduction before introducing another quotient.

Do not set tails after T_(n-1) to zero. In the canonical system they are
cancelled by deeper F coefficients; the Jacobian equation constrains their
z-derivatives instead.

Parallel p,q task: convert the universal block generating function, ladder,
actual-order theorem and Euclidean-Hankel chain into a block-indexed theorem
forcing composition or a source-character obstruction for arbitrary admissible
p,q. The p=8,q=12 data are controls, not yet such a theorem.

## Mandatory guardrails

- Do not aim at universal scalar-tail emptiness; abstract scalar solutions are
  known.
- Do not identify coefficient, source-root and Keller-sheet covers.
- Do not infer actual Laurent order from leading t-degree of a negative D-power.
- Do not call a partial/truncated tail solution a survivor.
- Do not reuse the retracted R3 `s-1` degree-drop claim.
- Preserve all zero-coefficient strata, fixed-Magnus hypotheses and original
  descent equations.
- Stop a route if its next statement merely renames the residual JC2 hard core.

The independent same-branch boundary-valuation route remains the second active
line. The universal original-coefficient radical certificate remains a valid
terminal consumer but still lacks a proved producer.
