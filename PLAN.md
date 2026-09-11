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
- `s=g/2` is impossible (`primitive-zero-lambda-half-boundary.md`);
- if R=0, or R is t-constant in the first intermediate band, then

      [N,Q]=(8/3)J

  is a strict lower-degree polynomial Keller pair (lifting/minimality remains a
  separate terminal obligation);
- in `g/2<s<2g/3`, every coefficient of R is complex constant and

      R in C[t^beta];

- for nonconstant r=deg R, either descent already occurs or

      r<=3s-g,
      deg H_z<=3s-g-r,
      H=P(t^beta)+U,  deg U<=3s-g-r;

- square-resultant invariant

      Res_t(H,R)=Res_t(H,N)^2 in C(x)^2,

  so all x-valuations are even.

### Beta-step top-integral ladder

Write

    N=sum_(i>=0) n_i t^(s-i),
    C_j=sum_(a+b+c=j)n_a n_b n_c,
    h=3s-g-r,
    M=3s-g-1.

For every 0<=j<beta with M-j>0,

    (g/3)C_j+2 r c [t^(h-j)]H=K_j in C,

where c=lc_t(R). Source-root symmetry forces

    K_j=0 unless j == 3s (mod beta).

Thus at least beta-1 equations in every top source-character block are
homogeneous. This is the main finite-recursion producer currently winning the
game.

## Game-closed first-intermediate strata — current state

### beta=5,d=4,g=20

- `s=10`: impossible in full by the half-boundary theorem.
- `s=11, deg R=10`: impossible by exact Euclidean elimination plus source
  character.
- `s=11, deg R=5`: impossible by the beta-step integrals plus exact Euclidean
  elimination.
- `s=12, deg R=15`: impossible. The top integrals force

      b=-a^2,
      c=(5/3)a^3,
      d=-(10/3)a^4,

  and the remaining zero rows give a nonzero multiple of a^18; the a=0
  stratum forces the degree-15 leading remainder coefficient to vanish.

Therefore the remaining nonconstant beta=5 first-band strata are

    s=12: deg R in {5,10},
    s=13: deg R in {5,10,15}.

The active exact attack is `s=12,deg R=10`; after the top-integral
substitutions it reduces to a finite invariant system. A direct Groebner basis
was rejected as an unnecessarily expensive discriminator; the current route is
linear auxiliary elimination / exact minors with zero-strata kept separately.

### beta=7,d=3,g=21

- `s=11, deg R=7`: impossible by exact Euclidean rows.
- `s=12, deg R=14`: impossible. The top integrals force the first correction
  parameter a=0; exact sparsity then gives

      N=u(t^12+(p14/2)t^5+m t^2),
      Q=u^2 t^3,
      u+8m^3=0,

  while the degree-14 leading remainder is 128m^7 in C*, contradicting the
  nontrivial mu_7 source character.
- `s=12, deg R=7`: impossible. For a!=0, exact resultant/Groebner elimination
  makes the normalized invariants constant and the j=0 integral forces a^7 in
  C*, contradicting source character. The a=0 stratum was audited separately
  without saturation: three exact quartics in c^2/b^3 have gcd 1.

Therefore **beta=7,s=12 has no nonconstant R branch.** Remaining nonconstant
beta=7 first-band strata are

    s=13: deg R in {7,14}.

Files for these closures:

- `primitive-zero-lambda-half-boundary.md`
- `primitive-zero-lambda-top-beta-integrals.md`
- `primitive-zero-lambda-beta5-s11-r10.md`
- `primitive-zero-lambda-beta5-s11-r5.md`
- `primitive-zero-lambda-beta7-s11-r7.md`
- `primitive-zero-lambda-beta5-s12-r15.md`
- `primitive-zero-lambda-beta7-s12-r14.md`
- `primitive-zero-lambda-beta7-s12-r7.md`

## Current first unresolved dependencies

Priority A — finish primitive lambda=0 first band:

1. beta=5,s=12,r=10 (active exact-minor elimination);
2. beta=5,s=12,r=5;
3. beta=5,s=13,r=15,10,5;
4. beta=7,s=13,r=14,7;
5. convert every scalar-R/lower-degree Keller descent into a rigorously terminal
   minimality/lift statement or record the exact missing lift.

Priority B — complementary square-core branches:

6. `Res(H,R)=0`: exploit the fixed common factor for strict
   composition/degree descent;
7. marked `G(0)=0`: compute the corrected endpoint valuation in the
   resultant-square identity.

Priority C — other endpoint branches:

8. primitive `lambda!=0`: derive the finite D-adic deformation while retaining
   possible later nonlinear positive columns;
9. nonprimitive G=J^e: exploit perfect-power digit relations.

Priority D — universal termination:

10. prove tail-to-digit-defect divisibility/degree loss for arbitrary admissible
    p,q. Global square-defect vanishing is already terminal for the 2:3 branch.

## Game state and guardrails

The executable game snapshot/controls were refreshed to the full D-adic
frontier. They must be refreshed again whenever this dashboard advances.
Square-recursion is currently the winning mechanism on the cheap primitive
lambda=0 cases; resultant-square and digit-defect remain independent
countermechanisms/discriminators.

Mandatory:
- never set post-scalar tails to zero;
- never restore the retracted R3 degree drop;
- never identify coefficient/source/Keller covers;
- never infer Laurent order from leading D-degree;
- never discard coefficient-zero strata by saturation;
- exact finite elimination is a theorem input only when its characteristic-zero
  identity/certificate is retained; random modular survival is not proof;
- local marked divisibility alone cannot kill fixed Magnus modes;
- after two no-delta cycles on one mechanism, diversify.

The finite-normalization/boundary route remains independent. The
original-coefficient radical certificate remains a valid terminal consumer but
still lacks a universal producer.
