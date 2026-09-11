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

## Primitive 2:3 split and square core

For p=2d,q=3d:

1. primitive `lambda!=0`: OPEN; the A^(1/2) mode and later positive columns must
   be retained;
2. primitive `lambda=0`: globally `B=(A^(3/2))_+`;
3. nonprimitive `G=J^e`, e>1: OPEN.

In the lambda=0 branch write

    A=H^2+N,
    N^2=H Q+R,

then exactly

    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J !=0.                         (SQ)

In the first intermediate band:

- `R in C[t^beta]`;
- non-descent branches satisfy

      deg R<=3s-g,
      deg H_z<=3s-g-degR,
      H=P(t^beta)+U, deg U<=3s-g-degR;

- `Res_t(H,R)=Res_t(H,N)^2`;
- the beta-step integral ladder supplies beta-1 homogeneous equations per
  source-character block except for one allowed constant congruence.

The combined universal endpoint-window and scalar-descent argument is an
AUTHOR PROOF (independent review pending): the entire primitive lambda=0 band

    g/2 < s < 2g/3

is empty. It uses no squarefreeness, singularity or finite Cantor-class
assumption. The result is recorded in
`primitive-zero-lambda-first-intermediate-band-closure.md`; it does not close
the higher band `2g/3 <= s < g`.

For the higher band, the current AUTHOR-PROOF replacement is
`primitive-zero-lambda-higher-band-variable-tail.md`:

    R=P(t^beta)+R_var(z,t),  deg_t R_var <= 3s-2g.

If `r=deg_t R > 3s-2g`, it also gives

    deg_t H_var <= 3s-g-r.

These are confinement statements, not closure. At the first higher-band
slice, beta=5,d=4,g=20,s=14 has `deg R_var<=2`, while beta=7,d=3,g=21,s=14
has `deg R_var<=0`.

The next AUTHOR-PROOF refinement is
`primitive-zero-lambda-higher-band-top-two-integrals.md`. With
`h=3s-2g`, depressedness of H integrates the `j=0,1` scalar-bracket rows:

    (g/3) C_j + 2 sum_(l>h) l c_l h_(l-h+j) - 2g r_(h-j) = K_j.

Source character forces `K_j=0` unless `beta | (3s-j)`. Thus beta=5,s=14
(`h=2`) forces `r2` and `r1`, leaving only the invariant tail coefficient
`r0` free at this stage. Beta=7,s=15 (`h=3`) similarly forces `r3` and
`r2`. The `j=2` row has a genuine Wronskian term and is not integrated; these
identities do not close either higher-band slice and remain AUTHOR PROOF,
pending independent review.

The beta5 `s=14` endpoint-order refinement
`primitive-zero-lambda-beta5-s14-endpoint-orders.md` now reduces the
sub-scalar signed-strip orders. Apart from the exceptional `a=16` constant
leading tail, a primitive endpoint must balance at `a=3*rho`, hence only
`a=3,6,9,12,15,18` remain below scalar order. The `a>=20` delayed branch and
the exceptional next-jet problem remain open; this is not a closure.

The beta=7,d=3,g=21,s=14 slice has a further AUTHOR-PROOF reduction in
`primitive-zero-lambda-beta7-s14-plane-descent.md`: the fixed positive
`t^7` and `t^14` parts of R are excluded, negative Laurent powers of the
remaining coefficient are excluded, and quartic integrality gives

    H,N,Q in C[x,y],  R=r(x) in x C[x].

The follow-up AUTHOR-PROOF note
`primitive-zero-lambda-beta7-s14-closure.md` closes this remaining system.
It uses odd resultant parity to write `r=s^2`, a polynomial Catalan equation
for the top coefficient, Mason--Stothers to force its constant to zero, and an
endpoint UFD factorization to contradict primitive `G`. Independent review is
still pending; beta7 `s>=15` remains open.

## Scalar remainders — CLOSED

The former SCALAR-DESCENT / SCALAR-DEGREE split is no longer open.

`scalar-remainder-quartic-field.md` gives, for `R=c in C`, the monic quartic

    H^4-6 A H^2+8 B H-3 A^2+3c=0.                       (SC-Q)

Because `H in L=C(x,y)` and the coefficients lie in `C[A,B] subset C[x,y]`,
(SC-Q) makes H integral over the integrally closed source ring `C[x,y]`. Hence

    H in C[x,y].

Then

    N=A-H^2,
    Q=(8/3)(B-H^3-(3/2)HN)

are also original-plane polynomials, and the source-chart bracket relation
descends to an actual constant-Jacobian plane pair `(N,Q)`.

The square-core degrees give strict descent

    deg_y N=s<g<2g=deg_y A,
    deg_y Q=2s-g<s.

Therefore in the standing minimal-counterexample ordering `(N,Q)` must be a
polynomial automorphism. Now `H=h(N,Q)` with polynomial h, and
`scalar-remainder-lift-pde.md` gives

    h h_N+2N h_Q=0.

The only polynomial solutions are constants, contradicting `deg H=g>0`.
Therefore:

    **every scalar-R branch, including R=0, is impossible in a minimal
    counterexample.**

File: `scalar-remainder-complete-descent.md`.

The quartic intermediate-field theorem and its consequence `4|mu` remain valid
independent diagnostics, but they are no longer needed for scalar exclusion.

Hence every surviving lambda=0 intermediate branch has

    **deg R>0.**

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

- `(4,5,8,12)`: empty window, closing all beta=5 degree-ten perfect squares;
- `(5,7,6,9)`: empty window, closing all beta=7 degree-fourteen perfect squares;
- the other six tuples reduce to explicit finite endpoint-order sets.

## Uniform zero-root degree-2beta normalization

For odd beta and

    R=t^beta(c2 t^beta+c1), c2*c1!=0,

`primitive-zero-lambda-zero-root-degree2beta-normalization.md` removes the
forced square factor, passes to the smooth curve

    Y^2=t(c2 t^beta+c1),

and shows that in the frontier equality cases one Cantor reduction plus Picard
rigidity/source symmetry leaves only normalized `e=0` or `e=1`.

## Closed beta5,s=12 branches at (4,5,8,12)

- degree-five squarefree branch: Cantor e=1,e=2 closed with exact replay;
- degree-ten zero-root nonsquare: normalized e=0,e=1 closed by augmented-minor
  gcd certificates;
- degree-ten perfect-square: closed by PS-WINDOW.

Thus the entire beta5,s=12,r=10 branch is closed at the cheapest tuple.

## Closed beta7,s=13 branches at (5,7,6,9)

### Degree-seven branch — CLOSED

Cantor e=2/e=3 are both empty by source-invariant augmented-determinant gcd
certificates with exact replay. The reusable mechanism is: safe low-order
nonvanishing, monic high-row solution, forbidden high row plus homogeneous
beta-step rows linear in a short auxiliary-monomial vector, then two
parameter-free augmented determinants with gcd one.

### Degree-fourteen branch — CLOSED

- squarefree part: smooth spectral obstruction;
- perfect-square part: PS-WINDOW;
- zero-root nonsquare `R=t^7(c14 t^7+c7)`: normalized e=0/e=1, both empty by
  the last two homogeneous beta-step rows. Exact replay:
  `check_beta7_s13_r14_zero_root.py`.

Thus the entire beta7,s=13,r14 spectral branch is closed at the second-cheapest
tuple.

## Beta5,s=13,r=15 singular normalization — regression control

The squarefree degree-fifteen branch is already closed. For singular

    R=P(T),  T=t^5,  deg P=3,

`primitive-zero-lambda-beta5-s13-r15-singular-normalization.md` proves a finite
normalization classification.

If `D=t^5-a` is a repeated nonzero spectral factor, then `D` cannot divide U:
otherwise it divides Q,N and R_t, so both terms in the scalar bracket are
divisible by D. Likewise a zero spectral factor cannot divide U by the usual
`t=0` scalar-bracket evaluation. Hence the maximal polynomial square factor S
is invertible modulo U.

After writing

    R=S(t)^2 f(t)

and transporting the spectral congruence by `S^-1 mod U`, the squarefree odd
part is only

    f=t                       (genus 0),
    f=t^5-a, a!=0             (genus 2).

Therefore every singular r15 branch reduces to exactly four normalized divisor
classes:

1. genus-zero trivial class e=0;
2. genus-two e=0;
3. genus-two e=1;
4. genus-two e=2.

There is no arbitrary singular cubic divisor-class family left. The universal
first-intermediate-band closure now makes this packet a preserved regression
control rather than the next live allocation.

## Current first unresolved dependencies

### Cheap-discriminator lane

1. **beta=5,d=4,g=20,s=14 higher band**: substitute the forced `r2,r1`
   identities and eliminate or descend the remaining invariant `r0`; retain
   all zero strata and the fixed beta-step coefficients;
2. **beta=7,d=3,g=21,s>=15 higher band**: apply the forced top-two rows
   (starting with `r3,r2` at s=15), then identify the next exact descent or
   obstruction;
3. primitive `lambda!=0` at `(alpha,beta,p,q)=(4,5,8,12)`, alongside the
   nonprimitive proper-power endpoint branch.

The beta5 s12 and beta7 s13 r7/r14 packets, including the beta5 s13
normalization packet, are regression controls only. The endpoint-order
arithmetic over all eight recorded tuples is replayed by
`check_endpoint_quantization.py`.

### Terminal-leverage lane

A. use the top-two integral rows and the corrected `j=2` equation to close
   the beta5 s14 higher-band slice;
B. exploit higher-band variable-tail confinement beginning at beta7 s15,
   including its forced top-two coefficients;
C. extend singular normalization/generalized-Jacobian control beyond the
   classified degree-2beta/cubic cases;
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
