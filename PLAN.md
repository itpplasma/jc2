# JC2 — sole live dashboard

## Terminal target and status

Target: prove original unrestricted plane Jacobian Conjecture over C, including
all four polynomial inverse identities, or exhibit an exact genuine Keller
counterexample.

**Original unrestricted JC2 remains OPEN.** New mathematics below is AUTHOR
PROOF unless explicitly independently reviewed. Exact symbolic/modular
certificates are self-check evidence, not independent review. Historical
snapshots remain in `docs/history/`.

Permanent negative controls:

- never restore the beta=9 `R3` `s-1` degree drop;
- never set post-scalar tail/polynomial-part rows to zero beyond what is proved;
- never restore the immediate endpoint-linear transversality detector;
- never infer Laurent order from leading D-degree;
- never discard coefficient-zero strata by saturation;
- never identify coefficient, source-root and Keller-sheet covers;
- never infer global square-convolution from endpoint square-convolution without
  a producer;
- never apply smooth Picard rigidity directly to a singular spectral curve;
- never promote a coefficient-field lower Keller pair to an original-plane
  polynomial pair without explicit descent.

## Retained residual setting

The active reduction has primitive two-line top forms

    P_top=(x^alpha y^beta)^p,
    Q_top=(x^alpha y^beta)^q,
    0<alpha<beta, gcd(alpha,beta)=1,

with the recorded rectangle/strip, arithmetic, marked descent, both proper-power
endpoints and the full Jacobian constraints. All Magnus constants and
zero-coefficient strata are retained unless a proved equation removes them.

The eight recorded tuples realizing the minimal surviving total-degree pair
(72,108) remain those in `research/counterexample-target-20260910/TARGET.md`.
The two computationally cheapest are

    (alpha,beta,p,q)=(4,5,8,12),
    (alpha,beta,p,q)=(5,7,6,9).

## Full D-adic finite state — universal framework

For the monic approximate p-th root D, deg D=beta,

    A=D^p+sum_(h=0)^(p-2) C_h D^h,  deg C_h<beta.

The complete approximate-root remainder is a finite state of p-1 digit
polynomials. The exact block calculus and differential/mixed ladders are
retained. The canonical negative-tail expansion

    S_-=sum_(k>=1) R_k D^-k,  deg R_k<beta

turns the prescribed scalar boundary exactly into

    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho,  rho in C.

No later R_k is set to zero. The pre-scalar digit map is square and generically
etale; at the monomial control its Jacobian is

    +/- (a_1/p)^(beta(p-1)).

Thus any residual branch lies in a genuine digit-discriminant/endpoint locus.

## Endpoint compression and universal digit-defect target

Let d=gcd(p,q), p=d a, q=d b. At either proper-power endpoint

    A_0=G^a,  B_0=G^b.

The endpoint p-root is the d-th approximate root of G, so p-1 digits collapse
to d-1 gcd-root digits. For p:q=2:3 this is a square-convolution locus with
explicit homogeneous two-ended defects. If all square defects vanished
globally, then A=G^2 globally and a root of G would have A_z=A_t=0,
contradicting the nonzero scalar Jacobian.

**Universal producer target:** force all two-ended digit defects to vanish, or
force strict degree loss, from the canonical pre-scalar equations for arbitrary
admissible p,q.

## Primitive 2:3 split

For p=2d,q=3d and primitive endpoint root G:

1. `lambda!=0`: a genuine A^(1/2) mode appears; OPEN, with later positive
   columns retained;
2. `lambda=0`: all lower positive effective columns vanish globally and

       B=(A^(3/2))_+;

3. nonprimitive `G=J^e`, e>1: extra perfect-power structure; OPEN.

## Primitive lambda=0 square core

Write

    A=H^2+N,  deg H=g,  deg N=s<g,
    N^2=H Q+R,  deg R<g.

Then exactly

    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J !=0.                         (SQ)

Retained all-degree consequences:

- s<g/2 and s=g/2 are impossible;
- scalar R gives the strict lower coefficient-field Keller pair
  `[N,Q]=(8/3)J`;
- for g/2<s<2g/3, `R in C[t^beta]`;
- in a non-descent branch with r=deg R>0,

      r<=3s-g,
      deg H_z<=3s-g-r,
      H=P(t^beta)+U,  deg U<=3s-g-r;

- `Res_t(H,R)=Res_t(H,N)^2 in C(x)^2`;
- the beta-step top-integral ladder supplies beta-1 homogeneous equations per
  source-character block, except for the one congruence where a constant is
  allowed.

## Scalar-R terminal interfaces

### SCALAR-DESCENT: lift half solved

`scalar-remainder-lift-pde.md` proves that if the scalar-R lower pair `(N,Q)` is
recognized as polynomial coordinates in the same original polynomial ring, then
`H=h(N,Q)` obeys

    h h_N+2N h_Q=0.

A degree-in-Q argument forces h constant, contradicting deg H>0. Thus there is
no remaining inverse-lift problem after polynomial descent. The exact missing
statement is original-plane polynomial descent / coordinate recognition of
`(N,Q)`.

### SCALAR-DEGREE: exact quartic intermediate field

`scalar-remainder-quartic-field.md` proves for R=c in C

    H^4-6 A H^2+8 B H-3 A^2+3c=0,

irreducibly over C(A,B), with

    C(N,Q)=C(A,B,H),
    [C(N,Q):C(A,B)]=4.

Hence every scalar-R branch forces `4 | mu`. This is a second global interface
to the finite-normalization/boundary route; multiples of four are not yet
excluded.

## Spectral / Picard rigidity

Put

    q=deg Q=2s-g,
    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,  deg V<deg U.

Then `U | V^2-R`. For squarefree fixed R this gives a divisor on the fixed
hyperelliptic curve `y^2=R(t)`. Picard rigidity and uniqueness of reduced
Mumford representatives make its reduced class constant. Source symmetry then
constrains U.

**Spectral residue obstruction.** If

    R squarefree,
    deg Q <= genus(y^2=R),
    beta does not divide deg Q,

then no branch exists. In particular the squarefree parts of

    beta=5,s=12,r=10,
    beta=7,s=13,r=14,
    beta=5,s=13,r=15

are closed.

For odd beta and `R=c t^beta+c0`, the reduced class lies in the finite cyclic
beta-torsion group generated by the branch point over t=0. The permanent
low-order bracket guardrail is

    v1=...=v_(e-1)=0,
    v_e!=0,
    U(0)!=0.

## Closed beta=5,s=12 spectral branches

### Degree-five remainder — CLOSED

Both Cantor torsion classes e=1 and e=2 are closed, with all zero strata
retained. Exact proof/check files:

- `primitive-zero-lambda-beta5-s12-r5-e1-v2zero.md`;
- `primitive-zero-lambda-beta5-s12-r5-e1.md`;
- `check_beta5_s12_r5_e1_certificate.py`;
- `primitive-zero-lambda-beta5-s12-r5-e2.md`;
- `check_beta5_s12_r5_e2_certificate.py`.

### Degree-ten zero-root nonsquare branch — CLOSED

For `R=t^5(c10*t^5+c5)`, `c10*c5!=0`, normalization gives genus two and Cantor
e=0/e=1. Both are empty by exact characteristic-zero augmented-minor gcd
certificates:

    e=0 minor degrees (20,13), (21,14), gcd 1;
    e=1 minor degrees (20,5),  (21,5),  gcd 1.

Files: `primitive-zero-lambda-beta5-s12-r10-e0.md`,
`primitive-zero-lambda-beta5-s12-r10-e1.md` and their exact checkers.

## Perfect-square spectral branches: universal valuation obstruction

`primitive-zero-lambda-perfect-square-split.md` first factors a beta=5 degree-ten
square remainder into canonical plus/minus factors. The stronger
`primitive-zero-lambda-perfect-square-valuation-window.md` removes the need for
split-degree casework.

For every primitive 2:3 lambda=0 branch with d>=3 and

    R=gamma^2 (t^beta-tau)^2,

put `Delta=beta-alpha` and let `r=ord_x Nhat` be the first normal-defect order
in the actual signed-strip square decomposition. Then

    **d Delta < r <= ((4d-2)/3) Delta.**                 (PS-WINDOW)

The lower bound comes from the leading N,Q log-bracket plus
`n^2=G q0`; the upper bound comes from the H,R log-bracket and primitivity of
G. No spectral split degree is used.

Consequences for the two cheapest genuine tuples:

- `(alpha,beta,p,q)=(4,5,8,12)`: `4<r<=14/3`, no integer. Therefore **all
  beta=5,s=12,r=10 perfect-square overlaps are empty**, for every split e.
- `(5,7,6,9)`: `6<r<=20/3`, no integer. Therefore the **beta=7 degree-14
  perfect-square overlap is empty** at the next tuple.

For the other six recorded tuples PS-WINDOW leaves only the finite order sets
listed in the theorem. The earlier e=0-specific valuation note is retained as a
special-case derivation but is superseded for frontier allocation by the
universal theorem.

Thus, for the cheapest `(4,5,8,12)` tuple, the entire beta=5,s=12,r=10 branch
(squarefree, zero-root nonsquare, and perfect-square singular parts) is closed.

## Other closed first-band strata

- beta=5,d=4,g=20: s=10 impossible; s=11,r=10 and r=5 impossible;
  s=12,r=15 impossible.
- beta=7,d=3,g=21: s=11,r=7 impossible; s=12,r=14 and r=7 impossible,
  including audited zero strata.

## Current first unresolved dependencies

### Cheap-discriminator lane

The previous beta=5,s=12,r=10 priority is retired for the cheapest genuine
tuple. The next exact cases are:

1. **beta=7,s=13,r=7 Cantor e=2** at the next genuine tuple;
2. beta=7,s=13,r=7 Cantor e=3;
3. beta=7,s=13,r=14 singular zero-root nonsquare branch (its perfect-square
   subbranch is closed by PS-WINDOW at `(5,7,6,9)`);
4. beta=5,s=13,r=15 singular branches;
5. beta=5,s=13,r=5 torsion classes and r=10.

Closed beta=5,s=12 cases remain regression controls only.

### Terminal-leverage lane

Run in parallel with cheap closure:

A. extend the low-order Cantor bracket to an all-beta torsion/scalar-bracket
   obstruction;
B. replace singular-R casework by a uniform normalization/generalized-Jacobian
   theorem;
C. close scalar-R through **SCALAR-DESCENT** or **SCALAR-DEGREE**;
D. close primitive lambda!=0 and nonprimitive perfect-power endpoints while
   retaining later positive-column data;
E. prove tail-to-digit-defect divisibility/degree loss for arbitrary p,q;
F. extend PS-WINDOW with marked-factor/opposite-end data to delete the finite
   perfect-square order sets at the other six tuples.

A universal producer supersedes remaining local casework immediately.

## Game and integration rules

`research/game/` is an executable projection, not a proof graph or promotion
mechanism. Start each cycle with `status`, `fast`, and `priorities`. After every
durable theorem/obstruction: refresh main, integrate, check, commit/push,
recompute the first gap, continue.

Mandatory:

- preserve all zero strata;
- exact modular reductions certify characteristic-zero nondivisibility only when
  relevant degrees/leading coefficients survive;
- do not use smooth Picard rigidity on singular curves before normalization;
- do not treat coefficient-field descent as original-plane polynomial descent;
- after two serious no-delta cycles on one mechanism, diversify;
- local closure is a checkpoint, never the terminal mission.

The finite-normalization/boundary route remains an independent second line. The
original-coefficient radical certificate remains a terminal consumer without a
proved universal producer.
