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
- lower-degree Keller descent is not terminal merely from the coefficient-field
  pair. The lift half is now solved conditionally; the remaining gate is
  original-plane polynomial descent / coordinate recognition.

## Retained residual setting

The active reduction has primitive two-line top forms

    P_top=(x^alpha y^beta)^p,
    Q_top=(x^alpha y^beta)^q,
    0<alpha<beta, gcd(alpha,beta)=1,

with the recorded rectangle/strip, arithmetic, marked descent, two-endpoint and
full Jacobian constraints. All Magnus constants and zero-coefficient strata are
retained unless a proved equation removes them.

## Full D-adic finite state — universal framework

For the monic approximate p-th root D, deg D=beta,

    A=D^p+sum_(h=0)^(p-2) C_h D^h,  deg C_h<beta.

The complete approximate-root remainder is a finite state of p-1 digit
polynomials. The exact block calculus includes

    k=sum_h (p-h)nu_h-r,
    partial_(C_h)F_k=partial_(C_j)F_(k+h-j),

and

    F_p=-(1/p)sum_(h=1)^(p-2) h C_h F_h.

The canonical negative-tail expansion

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
globally, then A=G^2 globally and at a root of G one has A_z=A_t=0,
contradicting the nonzero scalar Jacobian.

**Universal producer target:** force all two-ended digit defects to vanish, or
force strict degree loss, from the canonical pre-scalar equations for arbitrary
admissible p,q.

## Primitive 2:3 split

For p=2d,q=3d and primitive endpoint root G:

1. `lambda!=0`: a genuine A^(1/2) mode appears; this finite D-adic branch is
   OPEN and later positive columns may receive nonlinear forcing;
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
- R=0 or t-constant R in the first intermediate band gives the strict
  lower-degree Keller pair `[N,Q]=(8/3)J`;
- for g/2<s<2g/3, `R in C[t^beta]`;
- in a non-descent branch with r=deg R>0,

      r<=3s-g,
      deg H_z<=3s-g-r,
      H=P(t^beta)+U,  deg U<=3s-g-r;

- square-resultant invariant

      Res_t(H,R)=Res_t(H,N)^2 in C(x)^2;

- beta-step top-integral ladder: with

      N=sum n_i t^(s-i),
      C_j=sum_(a+b+c=j)n_a n_b n_c,
      h=3s-g-r,
      M=3s-g-1,

  every 0<=j<beta with M-j>0 satisfies

      (g/3)C_j+2 r c [t^(h-j)]H=K_j in C,

  and source character forces K_j=0 unless `j == 3s (mod beta)`.

## Scalar-R terminal interfaces

Two new author proofs sharpen the old lower-degree warning.

### SCALAR-DESCENT: lift half is solved

`scalar-remainder-lift-pde.md` proves: if the scalar-R lower pair `(N,Q)` is
recognized as a polynomial coordinate pair in the same original polynomial
ring, then writing `H=h(N,Q)` gives

    h h_N+2N h_Q=0.

A degree-in-Q argument forces h constant, contradicting deg H>0. Therefore no
extra inverse-lifting theorem is needed after polynomial descent. The remaining
statement is exactly:

    prove original-plane polynomial descent / coordinate recognition of (N,Q).

Source-root invariance or coefficient-field invertibility alone is not enough.

### SCALAR-DEGREE: exact quartic intermediate field

`scalar-remainder-quartic-field.md` gives, without polynomial descent,

    H^4-6 A H^2+8 B H-3 A^2+3c=0

for R=c in C. This quartic is irreducible over C(A,B), and

    C(N,Q)=C(A,B,H),
    [C(N,Q):C(A,B)]=4.

Hence every scalar-R branch satisfies

    4 | mu,

where mu=[C(x,y):C(A,B)]. This does not yet exclude multiples of four, but it is
a second global interface to the finite-normalization/boundary route.

## Closed first-band strata before spectral compression

### beta=5,d=4,g=20

- s=10: impossible;
- s=11,r=10 and r=5: impossible;
- s=12,r=15: impossible.

### beta=7,d=3,g=21

- s=11,r=7: impossible;
- s=12,r=14 and r=7: impossible, including all audited zero strata.

Exact elimination used in these statements is retained in the corresponding
proof/check files under `research/general-pq-carry-20260911/`.

## Spectral / Picard rigidity

Put

    q=deg Q=2s-g,
    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,  deg V<deg U.

Then `U | V^2-R`. For squarefree fixed R this is a divisor on the fixed
hyperelliptic curve `y^2=R(t)`. Picard rigidity of a rational P^1_z-family and
uniqueness of reduced Mumford representatives make its reduced divisor class
constant. Source symmetry then constrains the reduced U-polynomial.

**Spectral residue obstruction.** If

    R squarefree,
    deg Q <= genus(y^2=R),
    beta does not divide deg Q,

then no branch exists. Hence the squarefree parts of

    beta=5,s=12,r=10,
    beta=7,s=13,r=14,
    beta=5,s=13,r=15

are closed; only singular R remains there.

## Linear spectral remainders and finite Cantor torsion

For odd beta and

    R=c t^beta+c0,  c*c0!=0,

the reduced class lies in the finite cyclic beta-torsion subgroup generated by
the branch point over t=0. One Cantor step plus degree comparison gives

    beta=5,s=12,r=5: e in {1,2},
    beta=7,s=13,r=7: e in {2,3}.

Each class satisfies

    R-V^2=lambda t^e U,
    N=K U+V,
    Q=u^2 U,

plus (SQ).

### Universal low-order bracket guardrail

For every such torsion class with 1<=e<beta, write

    V=v0+v1 t+v2 t^2+... .

Then

    v0^2=c0,
    v1=...=v_(e-1)=0,
    lambda U(0)=-2v0 v_e,
    v_e!=0,
    U(0)!=0.

Use this before any division or saturation.

## Complete beta=5,s=12,r=5 closure

The complete squarefree degree-five spectral branch is empty.

- Cantor e=1: closed with all zero strata audited in
  `primitive-zero-lambda-beta5-s12-r5-e1-v2zero.md`,
  `primitive-zero-lambda-beta5-s12-r5-e1.md`, and its exact checker.
- Cantor e=2: closed by the full resultant certificate in
  `primitive-zero-lambda-beta5-s12-r5-e2.md` and
  `check_beta5_s12_r5_e2_certificate.py`.

## Complete normalized zero-root beta=5,s=12,r=10 closure

For

    R=t^5(c10 t^5+c5),  c10*c5!=0,

the singular normalization reduces to genus two and Cantor e=0 or e=1. Both
classes are now closed.

### Normalized e=0 — CLOSED

`primitive-zero-lambda-beta5-s12-r10-e0.md` reduces four forbidden high rows to
a linear system in two auxiliary quantities. Two exact augmented minors have
degrees

    (deg_X,deg_Z)=(20,13), (21,14)

and gcd one over Q[X,Z]. The resulting finite invariant image contradicts the
nontrivial source character. Exact replay:
`check_beta5_s12_r10_e0_certificate.py`.

### Normalized e=1 — CLOSED

`primitive-zero-lambda-beta5-s12-r10-e1.md` gives the analogous exact
certificate with minor degrees

    (20,5), (21,5)

and gcd one. Again source covariance excludes the branch. Exact replay:
`check_beta5_s12_r10_e1_certificate.py`.

Therefore the entire zero-root non-square family `c10*c5!=0` is empty.

## Remaining beta=5,s=12,r=10 perfect-square overlaps

The only degree-ten survivors are

    R=c10 t^10,
    R=c (t^5-tau)^2.

`primitive-zero-lambda-perfect-square-split.md` proves a structural reduction.
Write R=S^2 with S=t^5 or S=t^5-tau. Then gcd(Q,S)=1 and there are canonical
coprime factors

    Q=Q_- Q_+,
    N-S=A Q_-,
    N+S=B Q_+,
    H=A B,
    B Q_+-A Q_-=2S.

If e=deg Q_-, sign exchange sends e to 4-e, so only

    e=0,1,2

remain for each square family. For e=0 one has the explicit parametrization

    N=TQ +/- S,
    H=T^2 Q +/- 2TS.

This finite factorization system, with the scalar bracket, degree collapse and
source characters retained, is the cheapest live discriminator. A large blind
Groebner elimination is not the preferred next move; seek a low-degree identity
or descent first.

## Current first unresolved dependencies

### Cheap-discriminator lane

1. **beta=5,s=12,r=10 perfect-square split e=0** for S=t^5 and
   S=t^5-tau;
2. the same perfect-square overlaps at split e=1;
3. the same perfect-square overlaps at split e=2;
4. beta=7,s=13,r=7 Cantor e=2 and e=3;
5. beta=7,s=13,r=14 singular branches;
6. beta=5,s=13,r=15 singular branches;
7. beta=5,s=13,r=5 torsion classes and r=10.

Closed beta=5,s=12,r=10 normalized e=0/e=1 cases are regression controls only.

### Terminal-leverage lane

Run in parallel with cheap closure:

A. extract an all-beta torsion/scalar-bracket obstruction from finite spectral
   classes;
B. replace singular-R casework by a uniform normalization/generalized-Jacobian
   theorem;
C. close scalar-R branches through either **SCALAR-DESCENT** (original-plane
   polynomial descent, after which the PDE kills the branch) or
   **SCALAR-DEGREE** (exclude the forced quartic intermediate field / 4|mu in
   the boundary-normalization data);
D. close primitive lambda!=0 and nonprimitive perfect-power endpoints while
   retaining all later positive-column data;
E. prove tail-to-digit-defect divisibility/degree loss for arbitrary p,q.

A local case has priority when it discriminates or generates one of A-E. A
universal producer supersedes remaining local casework immediately.

## Game and integration rules

`research/game/` is an executable projection, not a proof graph and not a
promotion mechanism. Start each cycle with `status`, `fast`, and `priorities`.
After every durable theorem/obstruction: refresh main, integrate, check,
commit/push, recompute the first gap, continue.

Mandatory:

- preserve all zero strata;
- exact modular reductions may certify characteristic-zero nondivisibility only
  when relevant degrees/leading coefficients survive;
- do not apply smooth Picard rigidity directly to singular spectral curves;
- do not treat a coefficient-field lower Keller pair as an original-plane pair;
- after two serious no-delta cycles on one mechanism, diversify;
- local closure is a checkpoint, never the terminal mission.

The finite-normalization/boundary route remains an independent second line. The
original-coefficient radical certificate remains a terminal consumer without a
proved universal producer.
