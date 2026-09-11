# JC2 — sole live dashboard

## Terminal target and status

Target: prove original unrestricted plane Jacobian Conjecture over C, including
all four polynomial inverse identities, or exhibit an exact genuine Keller
counterexample.

**Original unrestricted JC2 remains OPEN.** New mathematics below is AUTHOR
PROOF unless explicitly independently reviewed. Exact symbolic/modular
certificates are self-check evidence, not independent review.

Permanent guardrails:

- never restore the beta=9 `R3` `s-1` degree drop;
- never set post-scalar tail rows to zero beyond what is proved;
- never restore the immediate endpoint-linear transversality detector;
- never infer Laurent order from leading D-degree;
- never discard coefficient-zero strata by saturation;
- never identify coefficient, source-root and Keller-sheet covers;
- never infer global square-convolution from endpoint square-convolution;
- never use smooth Picard rigidity on a singular curve before normalization;
- never promote a coefficient-field lower Keller pair to an original-plane
  polynomial pair without explicit descent.

## Residual two-line setting

The active reduction has primitive two-line top forms

    P_top=(x^alpha y^beta)^p,
    Q_top=(x^alpha y^beta)^q,
    0<alpha<beta, gcd(alpha,beta)=1,

with rectangle/strip, marked descent, both proper-power endpoints and the full
Jacobian equation retained. The eight minimal total-degree tuples remain those
in `research/counterexample-target-20260910/TARGET.md`; the two cheapest are

    (alpha,beta,p,q)=(4,5,8,12),
    (alpha,beta,p,q)=(5,7,6,9).

## Universal D-adic framework

For the monic approximate p-th root D,

    A=D^p+sum_(h=0)^(p-2) C_h D^h,  deg C_h<beta.

The canonical negative tail is

    S_-=sum_(k>=1) R_k D^-k,
    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho,  rho in C,

and no later R_k is set to zero. Proper-power endpoints compress the digit
state to gcd-root digits. In the 2:3 branch the corresponding two-ended square
defects have strict loss at both endpoints; global vanishing of all defects
would force A=G^2 and contradict the nonzero scalar Jacobian.

**Universal digit producer target:** force all two-ended defects to vanish or
force strict degree loss from the canonical pre-scalar equations.

## Primitive 2:3 split

For p=2d,q=3d:

1. primitive `lambda!=0`: OPEN; the A^(1/2) mode and later positive columns must
   be retained;
2. primitive `lambda=0`: globally

       B=(A^(3/2))_+;

3. nonprimitive `G=J^e`, e>1: OPEN.

### Lambda=0 square core

Write

    A=H^2+N,
    N^2=H Q+R,

then exactly

    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J !=0.                         (SQ)

In the first intermediate band:

- `R in C[t^beta]`;
- scalar R gives the strict lower coefficient-field Keller pair
  `[N,Q]=(8/3)J`;
- non-descent branches satisfy

      deg R<=3s-g,
      deg H_z<=3s-g-degR,
      H=P(t^beta)+U, deg U<=3s-g-degR;

- `Res_t(H,R)=Res_t(H,N)^2`;
- the beta-step integral ladder supplies beta-1 homogeneous equations per
  source-character block except for one allowed constant congruence.

## Scalar-R terminal interfaces

### SCALAR-DESCENT

`scalar-remainder-lift-pde.md` proves that once `(N,Q)` is recognized as a
polynomial coordinate pair in the original polynomial ring, writing H=h(N,Q)
gives

    h h_N+2N h_Q=0,

and every polynomial solution h is constant. Thus the inverse/lift half is
solved; the missing theorem is **original-plane polynomial descent / coordinate
recognition of (N,Q)**.

### SCALAR-DEGREE

`scalar-remainder-quartic-field.md` proves for R=c in C that

    H^4-6AH^2+8BH-3A^2+3c=0

is irreducible over C(A,B), with

    C(N,Q)=C(A,B,H),
    [C(N,Q):C(A,B)]=4.

Hence every scalar-R branch forces `4 | mu`. Multiples of four are not yet
excluded by the retained boundary formulas.

## Spectral / Picard machinery

With

    U=Q/u^2,
    N=KU+V,

one has `U | V^2-R`. Smooth squarefree spectral branches with

    deg Q <= genus(y^2=R),
    beta does not divide deg Q

are impossible by Picard/Mumford rigidity plus source symmetry.

For `R=c t^beta+c0` with odd beta, reduced classes lie in a finite cyclic
beta-torsion subgroup. The universal low-order bracket theorem gives for

    R-V^2=lambda t^e U, 1<=e<beta:

    v1=...=v_(e-1)=0,
    v_e!=0,
    U(0)!=0.

## Perfect-square structural theorem

For every primitive 2:3 lambda=0 branch with d>=3 and

    R=gamma^2(t^beta-tau)^2,

put Delta=beta-alpha and r=ord_x Nhat in the actual signed-strip chart. Then

    **d Delta < r <= ((4d-2)/3) Delta.**                 (PS-WINDOW)

Consequences:

- `(4,5,8,12)`: `4<r<=14/3`, empty; all beta=5 degree-ten perfect-square
  branches are closed;
- `(5,7,6,9)`: `6<r<=20/3`, empty; all beta=7 degree-fourteen perfect-square
  branches are closed;
- the other six tuples reduce to explicit finite endpoint-order sets.

## Uniform zero-root degree-2beta normalization

`primitive-zero-lambda-zero-root-degree2beta-normalization.md` proves for odd
beta and

    R=t^beta(c2 t^beta+c1), c2*c1!=0,

with the frontier condition `deg Q >= (beta+3)/2`, that after removing the
forced square factor the fixed smooth curve is

    Y^2=t(c2 t^beta+c1).

One Cantor reduction reaches degree at most its genus, Picard rigidity makes the
reduced class constant, and source symmetry forces only

    normalized e=0 or e=1.

This recovers beta5 r10 and gives the beta7 r14 reduction used below.

## Closed beta5,s=12 branches at (4,5,8,12)

- degree-five squarefree branch: both Cantor e=1,e=2 closed with exact replay;
- degree-ten zero-root nonsquare: normalized e=0,e=1 closed by augmented-minor
  gcd certificates;
- degree-ten perfect-square: closed by PS-WINDOW.

Therefore the **entire beta=5,s=12,r=10 branch is closed** at the cheapest tuple.

## Closed beta7,s=13 branches at (5,7,6,9)

### Degree-seven squarefree branch — CLOSED

Finite torsion leaves Cantor e=2,e=3. Both are empty.

- e=2: after safe nonvanishing, invariants

      A=v2^3/v3^2, X=v2^2 v3/c7, Y=u v2 v3^2

  make four homogeneous beta-step rows linear in `(Y,Y*p14,Y^4)`. Their
  augmented determinant gives F of degrees `(13,15)`. A Cramer identity plus
  the forbidden t^12 row eliminates `Z=c7*p14` and gives G of degrees `(10,12)`.
  `gcd_Q[A,X](F,G)=1`.
- e=3: invariants

      A=v3^4/v4^3, X=v3 v4/c7, Y=u v4^2

  yield two parameter-free augmented determinants of degrees `(4,19)` and
  `(4,16)`, again with gcd one.

In both cases the invariant image is finite, forcing a nontrivial source
coefficient to be constant. Exact replay files:

- `check_beta7_s13_r7_e2_certificate.py`;
- `check_beta7_s13_r7_e3_certificate.py`.

Thus the complete squarefree degree-seven branch is closed.

### Degree-fourteen branch — CLOSED

Its three spectral pieces are all empty:

1. squarefree part: closed by the smooth spectral obstruction;
2. perfect-square part: closed by PS-WINDOW;
3. zero-root nonsquare

       R=t^7(c14 t^7+c7), c14*c7!=0

   reduces by the uniform normalization theorem to e=0/e=1 and both are empty
   by `primitive-zero-lambda-beta7-s13-r14-zero-root.md`.

For normalized e=0, the last two homogeneous beta-step equations reduce to

    X^4+32CZ-120XZ=0,
    7X^6+240X^3Z+96CX^2Z+96Z^2=0,

whose Z-resultant is

    32X^6(128C^2-1560CX+4053X^2).

For normalized e=1, the c=0 stratum is first excluded exactly; on c!=0 the last
two equations reduce to

    28A^2X-64A^2+20AX-X=0,
    8A^3X-420A^2X+384A^2+30AX-7X=0,

with X-resultant

    64A^2(2A-1)(4A^2-124A+13).

Each finite invariant image contradicts a nontrivial mu_7 source character.
Exact replay: `check_beta7_s13_r14_zero_root.py`.

Therefore the **entire beta=7,s=13,r=14 spectral branch is closed** at the
second-cheapest tuple.

### Mechanism extracted

The beta7 work reveals two reusable producers:

- finite torsion: forbidden high row + four homogeneous beta-step rows become
  linear in a short auxiliary-monomial vector; augmented determinants remove
  rank/constant parameters without saturation;
- zero-root degree-2beta: normalize first, then the late beta-step rows may by
  themselves force a finite source-invariant image.

## Current first unresolved dependencies

### Cheap-discriminator lane

The beta7 s13 r7/r14 priorities are retired. The next exact cases are:

1. **beta=5,s=13,r=15 singular branches**;
2. beta=5,s=13,r=5 finite torsion classes;
3. beta=5,s=13,r=10.

Closed beta5,s12 and beta7,s13 r7/r14 cases are regression controls only.

### Terminal-leverage lane

Run in parallel with cheap closure:

A. prove a uniform all-beta finite-torsion augmented-determinant theorem;
B. prove a uniform singular normalization/generalized-Jacobian theorem beyond
   the degree-2beta zero-root case;
C. close scalar-R via SCALAR-DESCENT or SCALAR-DEGREE;
D. close primitive lambda!=0 and nonprimitive perfect-power endpoints;
E. prove arbitrary-p,q tail-to-digit-defect divisibility/degree loss; the W4
   deep-tail dual-prime oracle is computational support only, not evidence;
F. combine PS-WINDOW with marked-factor/opposite-end data for the finite order
   sets at the other six tuples.

## Game and integration rules

`research/game/` is an executable projection, not a proof graph or promotion
mechanism. Start each cycle with `status`, `fast`, and `priorities`. After every
durable theorem/obstruction: refresh main, integrate, check, commit/push,
recompute the first gap, continue.

After two serious no-delta cycles on one mechanism, diversify. Local closure is
a checkpoint, never the terminal mission.
