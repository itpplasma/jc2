# JC2 — sole live dashboard

## Terminal target and status

Target: original unrestricted plane Jacobian Conjecture over C, with all four
polynomial inverse identities, or an exact genuine Keller counterexample.

**Original unrestricted JC2 remains OPEN.** New arguments below are AUTHOR
PROOFS unless an explicit independent review says otherwise. Exact finite
elimination/checkers are self-check evidence, not independent review or a
terminal proof.

Permanent negative controls remain binding: never restore the beta=9 `R3`
`s-1` degree drop, zero sixth/seventh post-scalar polynomial parts, or the
retracted immediate endpoint-linear transversality detector.

## Retained residual setting

The direct reduction uses primitive two-line top forms

    P_top=(x^alpha y^beta)^p,
    Q_top=(x^alpha y^beta)^q,
    0<alpha<beta, gcd(alpha,beta)=1,

with the recorded rectangle/strip, arithmetic, two-endpoint, marked-descent and
full Jacobian constraints. Keep all Magnus constants and zero-coefficient
strata. Coefficient, source-root and Keller-sheet covers remain distinct.

## Full D-adic finite state — universal framework

For the monic approximate p-th root D, deg D=beta,

    A=D^p+sum_(h=0)^(p-2) C_h D^h,
    deg C_h<beta.

Thus the complete approximate-root remainder is a finite state of p-1 digit
polynomials. The universal block calculus has

    k=sum_h (p-h)nu_h-r,
    partial_(C_h)F_k=partial_(C_j)F_(k+h-j),

and the exact boundary syzygy

    F_p=-(1/p)sum_(h=1)^(p-2) h C_h F_h.

The canonical negative-tail expansion

    S_-=sum_(k>=1) R_k D^-k,  deg R_k<beta

turns the prescribed scalar boundary exactly into

    R_1=...=R_(p-1)=0,
    R_p=sigma t+rho,
    rho in C

on an actual depressed branch. No post-scalar R_k is set to zero.

The pre-scalar digit map is square and generically etale; at the monomial
control its Jacobian is

    +/- (a_1/p)^(beta(p-1)).

Hence any residual branch lies in the digit-discriminant/endpoint locus.

## Endpoint compression and global digit defects

Put d=gcd(p,q), p=d a, q=d b. At either proper-power endpoint

    A_0=G^a,  B_0=G^b.

The endpoint p-root is the d-th approximate root of G, so the p-1 digits
collapse to d-1 gcd-root digits. For p:q=2:3 this is the square-convolution
locus. Explicit homogeneous defects Psi are recorded for p=6 and p=8. Every
hatted defect loses support at both ends. If all square defects vanished
globally then A=G^2, forcing A_z=A_t=0 at a root of G and contradicting the
nonzero scalar Jacobian.

**Universal producer target:** prove the canonical pre-scalar equations force
all two-ended digit defects to vanish, or classify an exact surviving defect.

## Primitive 2:3 endpoint split

For p=2d,q=3d and primitive endpoint root G, after target shears the first
possible genuine lower positive mode is

    lambda A^(1/2),  lambda=a_d.

Branches:

1. `lambda!=0`: finite D-adic, still OPEN; later positive columns may receive
   nonlinear forcing after the first genuine mode, so do not silently truncate
   them.
2. `lambda=0`: every lower positive effective column vanishes globally and

       B=(A^(3/2))_+.

   This gives the finite square core below.
3. nonprimitive G=J^e, e>1: extra perfect-power structure, OPEN.

## Primitive lambda=0 square core

Let

    A=H^2+N,  deg H=g,  deg N=s<g,
    N^2=H Q+R,  deg R<g.

Then exactly

    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J !=0.                         (SQ)

Established all-degree consequences:

- `s<g/2` is impossible;
- `s=g/2` is impossible;
- if R=0, or R is t-constant in the first intermediate band, then

      [N,Q]=(8/3)J

  is a strict lower-degree polynomial Keller pair; the terminal lift/minimality
  step remains separate;
- in `g/2<s<2g/3`, every coefficient of R is complex constant and

      R in C[t^beta];

- for nonconstant r=deg R, either descent already occurs or

      r<=3s-g,
      deg H_z<=3s-g-r,
      H=P(t^beta)+U,  deg U<=3s-g-r;

- square-resultant invariant

      Res_t(H,R)=Res_t(H,N)^2 in C(x)^2,

  so all x-valuations are even;
- beta-step top-integral ladder: for

      N=sum n_i t^(s-i),
      C_j=sum_(a+b+c=j)n_a n_b n_c,
      h=3s-g-r,
      M=3s-g-1,

  every 0<=j<beta with M-j>0 satisfies

      (g/3)C_j+2 r c [t^(h-j)]H=K_j in C,

  and source character forces K_j=0 unless j==3s mod beta.

## Closed first-intermediate strata

### beta=5,d=4,g=20

- s=10: impossible in full;
- s=11,r=10 and s=11,r=5: impossible;
- s=12,r=15: impossible;
- the remaining nonconstant s=12 branches are r=5 and singular parts of r=10;
- s=13 retains r=5, r=10, and singular parts of r=15.

### beta=7,d=3,g=21

- s=11,r=7: impossible;
- s=12,r=14 and s=12,r=7: impossible;
- s=13 retains r=7 and singular parts of r=14.

All zero-coefficient strata used in the exact eliminations were audited
separately; no saturation-based branch deletion is allowed.

## Spectral / Picard rigidity — current winning abstraction

Put

    q=deg Q=2s-g,
    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,  deg V<deg U.

Then

    U | V^2-R.

For squarefree fixed R, `(U,V)` defines a divisor on the fixed hyperelliptic
curve `y^2=R(t)`. If `deg U<=genus`, its divisor class gives a rational map
`P^1_z -> Pic^0`, hence is constant; uniqueness of reduced Mumford
representatives makes the reduced coefficients constant. Source symmetry then
forces the reduced U-polynomial into one residue class modulo beta.

**Spectral residue obstruction.** If R is squarefree,

    deg Q <= genus(y^2=R),
    beta does not divide deg Q,

then no branch exists. This closes the squarefree parts of

    beta=5,s=12,r=10,
    beta=7,s=13,r=14,
    beta=5,s=13,r=15.

Only singular R remains in those strata.

## Linear spectral remainders: finite torsion classification

For odd beta and

    R=c t^beta+c0,  c*c0!=0,

the reduced spectral class lies in the cyclic beta-torsion subgroup generated
by the branch point over t=0. The possible reduced representatives are finite:

    (1,0), or (t^e,+sqrt(c0)), (t^e,-sqrt(c0)),
    1<=e<=(beta-1)/2.

One Cantor step plus degree comparison sharpens the active cheap frontiers to
only four squarefree torsion cases:

    beta=5,s=12,r=5: e in {1,2},
    beta=7,s=13,r=7: e in {2,3}.

Each case is governed by

    R-V^2=lambda t^e U,
    N=K U+V,
    Q=u^2 U,

plus the scalar bracket. There is no remaining functional spectral parameter.

### Cheapest e=1 branch: zero strata now closed

For beta=5,s=12,r=5,e=1 write

    V=v2 t^2+v1 t+v0,   v0^2=c0.

The scalar bracket first forces `v1!=0`. The beta-step top-integral equations
then exclude the entire `v2=0` stratum without saturation. Hence every surviving
e=1 branch satisfies

    v1*v2!=0.

The next exact form is the weighted normalization

    X=v2/v1^2,   Y=u/v1^2,   Z=v1^5.

The immediate task is to derive a finite algebraic contradiction or an exact
survivor in `(X,Y,Z)` while retaining the original coefficient/source-character
constraints. The zero-stratum result is recorded in
`primitive-zero-lambda-beta5-s12-r5-e1-v2zero.md`.

## Singular beta=5,s=12,r=10 branch

For

    R=t^5(c10 t^5+c5),  c10*c5!=0,

Q(0) is forced nonzero. Removing the square factor t^4 gives the smooth genus-2
curve

    Y^2=t(c10 t^5+c5).

One Cantor reduction reduces the divisor to only

    e=0 or e=1,

represented by a constant or by t. Thus this singular branch is also finite.
The overlaps

    R=c10 t^10,
    R=c(t^5-tau)^2

are perfect-square spectral branches and remain separate.

## Current first unresolved dependencies

### Cheap-discriminator lane

1. beta=5,s=12,r=5,e=1 with `v1*v2!=0`: weighted normalization
   `X=v2/v1^2`, `Y=u/v1^2`, `Z=v1^5`;
2. beta=5,s=12,r=5,e=2;
3. beta=5,s=12,r=10 zero-root normalized e=0;
4. beta=5,s=12,r=10 zero-root normalized e=1;
5. beta=5,s=12,r=10 perfect-square branch;
6. beta=7,s=13,r=7,e=2 and e=3;
7. beta=7,s=13,r=14 singular branches;
8. beta=5,s=13,r=15 singular branches;
9. beta=5,s=13,r=5 torsion classes and r=10.

These cases are exact discriminators and finite frontier closures. They are not
by themselves the terminal strategy.

### Terminal-leverage lane

Run this lane in parallel with cheap case closure:

A. extract an **all-beta torsion/scalar-bracket obstruction** from the finite
   spectral classes, rather than proving beta=5 and beta=7 independently;
B. replace repeated singular casework by a **uniform normalization/generalized-
   Jacobian argument** for singular `R in C[t^beta]`;
C. convert scalar-R/lower-degree Keller pairs into a **terminal descent/lift
   theorem** or isolate the precise lift obstruction;
D. close primitive `lambda!=0` and nonprimitive `G=J^e` endpoint branches by
   mechanisms that preserve all later positive columns and perfect-power data;
E. prove **tail-to-digit-defect divisibility/degree loss for arbitrary admissible
   p,q**. Global square-defect vanishing is already terminal for the 2:3 branch.

A cheap case has highest research value when it tests, falsifies, or generates
one of A-E. If several local cases remain but a universal mechanism becomes
available, the universal mechanism has priority.

## Independent routes

The finite-normalization/boundary route remains an independent second line. Its
unresolved issue is simultaneous control of the actual retained boundary;
coefficient-cover cyclicity is not Keller-sheet monodromy.

The universal original-coefficient radical certificate remains a valid terminal
consumer but still lacks a general producer. Closed CX/property-mining,
resultant-squeeze and vacuous Hilbert lanes should not be reopened without a new
theorem or exact falsifier.

## Game state and guardrails

`research/game/` is a generated/executable projection of this dashboard and the
frozen theorem controls. It is compatible with the project-local
DISCOVER/FALSIFY/REPAIR/REVIEW/INTEGRATE workflow; it is not a second proof graph
or a source of mathematical promotion.

The cheapest exact discriminator is still `beta5-s12-r5-cantor-e1`, but its
registered hypotheses must now include `v1*v2!=0`. The game also exposes the
terminal-leverage lane above so cost ordering cannot silently redefine the
mission.

Mandatory:
- never set post-scalar tails to zero;
- never restore the retracted R3 degree drop;
- never identify coefficient/source/Keller covers;
- never infer Laurent order from leading D-degree;
- never discard coefficient-zero strata by saturation;
- exact finite elimination is a theorem input only when its characteristic-zero
  identity/certificate is retained;
- do not use smooth Picard rigidity on singular spectral curves without first
  normalizing/desingularizing them or using the appropriate generalized
  Jacobian;
- lower-degree Keller descent is not terminal until its lift/minimality step is
  proved;
- after two serious no-delta cycles on one mechanism, diversify;
- a local case closure is not terminal progress unless it closes the first gap
  or tests a named universal mechanism.
