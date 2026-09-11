# JC2 — sole live dashboard

## Terminal target and status

Target: original unrestricted plane Jacobian Conjecture over C, with all four
polynomial inverse identities, or an exact genuine Keller counterexample.

**Original unrestricted JC2 remains OPEN.** New arguments below are AUTHOR
PROOFS unless an explicit independent review says otherwise. Finite computation,
normalized-tail certificates, generic rank, formal/localized inversion, and
lower-degree pairs without a proved lift are not terminal proof.

Permanent negative controls remain binding: the old beta=9 `R3` `s-1`
degree-drop, zero sixth/seventh post-scalar polynomial parts, and the immediate
endpoint-linear transversality detector are RETRACTED and must not be reused.

## Retained residual setting

The direct reduction uses primitive two-line top forms

    P_top=(x^alpha y^beta)^p,
    Q_top=(x^alpha y^beta)^q,
    0<alpha<beta, gcd(alpha,beta)=1,

with the recorded rectangle/strip, arithmetic, two-endpoint, marked-descent and
full Jacobian constraints. Keep all Magnus constants and zero-coefficient
strata. Coefficient, source-root and Keller-sheet covers are distinct.

## Full D-adic finite state — current universal framework

Let D be the monic approximate p-th root, deg D=beta.  The full remainder has

    A=D^p+sum_(h=0)^(p-2) C_h D^h,
    deg C_h<beta.

Thus arbitrary remainder degree is replaced by p-1 finite digit polynomials.
The exact block calculus has

    k=sum_h (p-h)nu_h-r,
    partial_(C_h)F_k=partial_(C_j)F_(k+h-j),

and boundary syzygy

    F_p=-(1/p)sum_(h=1)^(p-2) h C_h F_h.

The canonical negative-tail expansion

    S_-=sum_(k>=1) R_k D^-k,   deg R_k<beta

turns the prescribed scalar boundary exactly into

    R_1=...=R_(p-1)=0,
    R_p=sigma t+rho,
    rho in C

on an actual depressed branch. No post-scalar R_k is zeroed.

The pre-scalar digit map is square and generically etale; at the monomial
control its Jacobian is

    +/- (a_1/p)^(beta(p-1)).

Hence a residual branch must lie in the digit discriminant/endpoint locus.

## Endpoint compression and global digit defects

Put d=gcd(p,q), p=d a, q=d b.  At either proper-power endpoint

    A_0=G^a, B_0=G^b.

The endpoint p-root is the d-th approximate root of G, so the p-1 digits collapse
to d-1 gcd-root digits.  For p:q=2:3 this is a square-convolution locus with
explicit homogeneous defects Psi (recorded for p=6 and p=8). Each defect loses
support at BOTH ends. If all square defects vanished globally then A=G^2,
forcing A_z=A_t=0 at a root of G and contradicting the nonzero scalar Jacobian.

**Universal producer target:** prove the canonical pre-scalar equations force
all two-ended digit defects to vanish, or classify an exact surviving defect.

## Primitive 2:3 split

For p=2d,q=3d and primitive endpoint common root G, after target shears

    B_positive=A^(3/2)+lambda A^(1/2), lambda=a_d.

Branches:

1. `lambda != 0`: one lower positive Magnus mode remains; finite D-adic, OPEN.
2. `lambda = 0`: all lower positive effective columns vanish globally and

       B=(A^(3/2))_+.

   This gives the finite square core below.
3. nonprimitive G=J^e, e>1: extra perfect-power structure, OPEN.

## Primitive lambda=0 finite square core

Let

    A=H^2+N,  deg H=g,  deg N=s<g,
    N^2=H Q+R, deg R<g.

Then exactly

    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J !=0.                         (SQ)

Established consequences:

- `s<g/2` is impossible;
- **new:** the lower boundary `s=g/2` is also impossible
  (`primitive-zero-lambda-half-boundary.md`);
- if R=0, or R is t-constant in the first intermediate band, then

      [N,Q]=(8/3)J

  is a strict lower-degree polynomial Keller pair;
- in `g/2<s<2g/3`, every coefficient of R is complex constant and

      R in C[t^beta];

- for nonconstant r=deg R, either descent already occurs or

      r<=3s-g,
      deg H_z<=3s-g-r,
      H=P(t^beta)+U, deg U<=3s-g-r;

- leading first integral:

      (g/3)u^3+2 r c v=C0 in C,

  with source character usually forcing C0=0;
- **new beta-step integral ladder:** if

      N=sum n_i t^(s-i),
      C_j=sum_(a+b+c=j)n_a n_b n_c,
      h=3s-g-r,

  then for every 0<=j<beta with 3s-g-1-j>0,

      (g/3)C_j+2 r c [t^(h-j)]H=K_j in C,

  and K_j=0 unless `j == 3s (mod beta)`. Thus at least beta-1 of a full
  top block are homogeneous;
- square-resultant invariant:

      Res_t(H,R)=Res_t(H,N)^2 in C(x)^2,

  so every x-valuation is even. Under `G(0)!=0`, `Res(H,R)!=0`,

      ord_x Res(H,R)=-d Delta deg R,

  hence odd d*Delta*degR is impossible.

## Game-closed first-intermediate strata — 11 September 2026

The updated frontier game has now produced exact paper exclusions beyond the
previous parity test:

### beta=5,d=4,g=20

- **s=10 is impossible in full** by the half-boundary theorem.
- **s=11, deg R=10 is impossible.** Exact Euclidean elimination gives a
  constant invariant `X=a^2/b` and then `Y=a*b^2` constant, hence

      a^5=X^2 Y in C*,

  contradicting the nontrivial mu_5 source character.
- **s=11, deg R=5 is impossible.** The beta-step integral ladder plus exact
  Euclidean rows again forces `X=a^2/b in C*` and `Y=a*b^2 in C`, hence the
  same source-character contradiction.

Therefore **beta=5,s=11 has no nonconstant R branch.** A scalar R remains only
in the already identified lower-degree Keller-descent branch.

### beta=7,d=3,g=21

- **s=11, deg R=7 is impossible without endpoint nonvanishing assumptions.**
  Since Q is linear, the zero Euclidean rows force two incompatible values of
  the constant t^14 coefficient of H unless the next normalized N coefficient
  vanishes; that exceptional stratum then forces `[t^7]R=0`.

Thus the earlier parity theorem is superseded on this entire degree-7 stratum.

Files:
`primitive-zero-lambda-half-boundary.md`,
`primitive-zero-lambda-beta5-s11-r10.md`,
`primitive-zero-lambda-beta5-s11-r5.md`,
`primitive-zero-lambda-beta7-s11-r7.md`,
`primitive-zero-lambda-top-beta-integrals.md`.

## Cheapest remaining finite square cases

Nonconstant first-intermediate cases now begin at:

- beta=5,d=4,g=20:
  - s=12 with deg R in {5,10,15};
  - s=13 with deg R in {5,10,15};
- beta=7,d=3,g=21:
  - s=12 with deg R in {7,14};
  - s=13 with deg R in {7,14}.

All are finite algebraic coefficient systems with low-degree variable part U.
The next game discriminator is beta=5,s=12, comparing the beta-step integral
recursion against resultant/shared-factor and digit-defect mechanisms.

## Other open branches

- primitive `lambda!=0`: derive the exact finite deformation of (SQ);
- nonprimitive endpoint G=J^e: exploit perfect-power digit relations;
- `Res(H,R)=0`: H shares a fixed factor with constant R; seek strict
  composition/degree descent;
- marked `G(0)=0`: compute the corrected square-resultant endpoint valuation;
- universal two-ended digit defects: prove tail-to-defect divisibility/degree
  loss for arbitrary admissible p,q.

## Legacy and guardrails

The older p=6,q=9 low-remainder results remain valid at their recorded scope and
serve as controls, but the full D-adic framework now supersedes remainder-degree
campaigning as the primary architecture.

Mandatory:
- do not set post-scalar tails to zero;
- do not restore the retracted R3 degree drop;
- do not identify the three covers;
- do not infer Laurent order from leading D-degree;
- do not promote exact finite computations to universal proof;
- local marked divisibility alone cannot kill fixed Magnus modes;
- after two no-delta cycles on one mechanism, diversify.

The finite-normalization/boundary route remains independent. The
original-coefficient radical certificate remains a valid terminal consumer but
still lacks a universal producer.
