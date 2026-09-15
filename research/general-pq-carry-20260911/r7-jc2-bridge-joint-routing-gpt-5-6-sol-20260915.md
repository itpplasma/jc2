# R7 universal bridge continuation: exhaustive H9/H10 root routing

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r7-jc2-bridge-joint-routing-gpt-5-6-sol-20260915-final`.

This note continues the independently reviewed universal bridge
`docs/jc2-universal-bridge.md`. It does not claim universal residual emptiness
or unrestricted JC2. Its purpose is narrower and exact: remove the old
conditional `AS(c;E_-)` statement from the *applicability bridge* by routing
every finite root of the actual common top either into the reviewed R7-H9
positive-defect continuation or into H10's retained regular branch, while
proving that every H9 adapter transports the same global pair and all source
marks exactly.

## Working packet

TERMINAL CLAIM: every B-attaining standard counterexample corner gives one
same global marked Laurent pair to which the reviewed general H9/H10
machinery applies with no unproved endpoint or root-sector coverage
hypothesis. Downstream contact-system emptiness is not part of this bridge.

ESTABLISHED:

- reviewed H6 standard-pair/corner atlas and its exact auxiliary-face equation;
- reviewed U1 full all-strata Laurent normal form;
- independently reviewed R7 JC2 bridge, including the fixed source translation
  giving a constant polar endpoint and exact inverse source marks;
- reviewed R7-H9 positive-defect termination (Sol Theorem A / Astra Theorem 3),
  which has no slope-greater-than-one assumption and transports the complete
  pair to a classified source contact;
- reviewed H10 raw-atlas top moments and finite-place alternatives, including
  its explicitly retained regular branch when `a*alpha < 1`.

FIRST GAP after this note: solve the resulting globally marked terminal
contact/H10 compatibility systems. That is a downstream theorem, not a
missing applicability arrow.

FALSIFIER: a root with `a E = W`; an H9 adapter that loses injectivity or
turns one global pair into independently assignable germs; a supercritical
root not covered by the reviewed positive-defect theorem; a subcritical root
outside H10's regular branch.

FORBIDDEN: identify H9 terminal contact classification with emptiness; infer
source descent from deck invariance; treat formal recentering as a plane
automorphism; use the old H5 polygon as a universal input; delete negative
rows or endpoint constants.

CHECK: `check_r7_jc2_bridge_joint_routing.py` checks the new algebra from
first principles. Reviewed H9/H10 theorems are quoted, not re-proved by the
checker.

## 1. Frozen notation

Use the reviewed H6 spectral chart after the bridge translation. Thus

    F,G in C[u,t,t^-1],
    deg_t F=mW, deg_t G=nW,
    [t^(mW)]F=A(u)^m, [t^(nW)]G=A(u)^n,
    J_(u,t)(F,G)=-h*kappa*t^(a-1),                       (1)

where `1<m<n`, `gcd(m,n)=1`, `kappa != 0`,

    a=rho-h>0,
    A(u)=R(u)=u^r0 product_i (u^h-lambda_i)^e_i,
    W=rho*r0-h*s0>0,
    rho>h>=1, r0>s0>=0.                                  (2)

All face scalars can be restored; they do not affect any argument below.
The bridge translation additionally supplies the exact constant polar
endpoint and the inverse binomial source marks, but section 2 does not need
that extra endpoint structure.

The H6 auxiliary face gives a polynomial

    C(u)=u*f(u^h)

satisfying the reviewed identity

    W*C' - a*(A'/A)*C = -h,                              (3)

and H6 gives `f(0)=1/(s0-r0) != 0`.

For a finite root `beta` of `A`, put

    E_beta=ord_beta A,
    Z_beta=a*E_beta-W.                                    (4)

H10's local Kummer exponent at that root is

    alpha_beta=E_beta/W.                                  (5)

## 2. Resonance exclusion at every starting root

**Theorem 1 (no critical starting root).** For every finite root `beta` of
`A`,

    a*E_beta != W.                                        (6)

Moreover `C` has a simple zero at every root of `A`, and

    (W-a*E_beta) C_1 = -h                                (7)

where `C_1` is the coefficient of `(u-beta)` in `C`.

*Proof.* Let `z=u-beta`, `A=z^E U` with `U(0)!=0`. Then

    A'/A=E/z + U'/U.

Because the right side of (3) is regular and nonzero, the pole from
`(A'/A)C` forces `C(beta)=0`. If `ord_beta C=q>=2`, both `W C'` and
`(A'/A)C` vanish at `z=0`, contradicting the constant `-h`. Hence `q=1`.
Writing `C=C_1 z+O(z^2)` and taking the constant term of (3) gives (7).
Since `h!=0`, its factor `W-aE` cannot vanish.

At `beta=0` this argument is completely literal: H6 already gives
`C=u f(u^h)` with `f(0)!=0`, hence `C_1=f(0)`. In fact

    W-a*r0
      = rho*r0-h*s0-(rho-h)r0
      = h*(r0-s0) > 0,                                   (8)

so the toric-zero root is always strictly subcritical. QED.

This is stronger than a generic nonresonance statement: it uses the actual
GGV/H6 auxiliary eigenpolynomial and the nonzero monomial Keller source.
No endpoint hypothesis is used.

## 3. Exhaustive joint routing

Equation (6) gives the disjoint exhaustive dichotomy

    Z_beta>0    or    Z_beta<0                             (9)

at every finite top root.

**Theorem 2 (universal H9/H10 root routing).** Every finite root of the actual
common top belongs to exactly one of the following two reviewed consumers.

### (H9+) Supercritical root

If `Z_beta>0`, then

    a*E_beta>W.                                           (10)

The complete translated pair (1) satisfies the hypotheses of the reviewed
R7-H9 positive-defect termination theorem with source degree `p=a-1` and
constant nonzero source coefficient `-h*kappa`. Therefore, without any
slope restriction and without the old conditional `AS(c;E_-)`, the SAME
complete pair admits a finite sequence of exact joint Newton
slides/nonzero-root adapters ending at a classified noncommuting source
contact. Every negative row and every original source/image/endpoint mark is
carried through the composite map.

This invokes the reviewed theorem; it does not assert that the terminal
contact is impossible.

### (H10-reg) Subcritical root

If `Z_beta<0`, then by (5)

    a*alpha_beta=a*E_beta/W < 1.                          (11)

This is exactly the inequality under which H10 Theorem 3 says that the
regular branch `lambda<=0` must be retained. The raw H10 top moments,
automatic primitive and finite-place analysis already apply to the same
pair (1), with its U1/bridge endpoint data and exact source membership.
No adapted H9 collapse is required at this root.

There is no third equality sector by Theorem 1. Hence the union (H9+) plus
(H10-reg) covers every finite root of every actual H6 corner. QED.

**Architectural consequence.** The old H9 statement `AS(c;E_-)` is not a
load-bearing *applicability* hypothesis in the joint route. Positive-defect
roots use the reviewed constructive R7-H9 continuation; nonpositive roots
are not fed to that continuation but to H10. The legacy all-roots H9 collapse
claim may remain open without leaving a hole in the H9/H10 bridge.

## 4. Exact transport through one H9 adapter

The preceding routing is useful only if a terminal H9 contact still belongs
to the same original global pair. The existing R7-H9 notes record this; the
following gives an explicit invertible coefficient contract.

Fix integers `a0,b0>=1`, a center `beta`, and set

    delta = beta + v*tau^(-a0),
    t     = tau^b0.                                       (12)

Let

    Phi_(a0,b0,beta): C[delta,t,t^-1] -> C[v,tau,tau^-1]

be substitution by (12).

**Theorem 3 (one-step exact marked-image transport).** `Phi` is injective.
Its image and inverse are obtained in two exact stages:

1. translate `delta=beta+w`; this is a polynomial automorphism with inverse
   `w=delta-beta`;
2. substitute `w=v*tau^(-a0), t=tau^b0`; on exponent pairs

       (k,j) -> (k, b0*j-a0*k).                           (13)

   This map is injective, and a terminal monomial `v^k tau^ell` is in the
   monomial image exactly when

       ell+a0*k is divisible by b0,                       (14)

   in which case its unique preimage is

       w^k t^((ell+a0*k)/b0).                             (15)

Consequently any finite list of original coefficient/support/face equations
has an equivalent finite list after the adapter, obtained by triangular
binomial translation followed by the congruence (14). No deck-invariance
shortcut is involved.

*Proof.* Translation is invertible. The matrix of (13) is triangular with
nonzero determinant `b0` on the exponent lattice and keeps the first
coordinate `k`; thus it is injective and (14)-(15) give the inverse on its
image. Composition proves the claim. QED.

The Jacobian of the coordinate change is

    det d(delta,t)/d(v,tau)=b0*tau^(b0-a0-1).             (16)

Hence an exact monomial source transforms by

    J_(delta,t)(F,G)=K*t^p

into

    J_(v,tau)(F o Phi,G o Phi)
       = b0*K*tau^(b0*(p+1)-a0-1).                        (17)

The new source coefficient is still constant and nonzero.

## 5. Composite adapter theorem

Apply steps (12) successively, with data `(a_i,b_i,beta_i)`, `i=1..s`, to
BOTH components. Write `p_0=a-1`, `K_0=-h*kappa` and

    p_i+1 = b_i*(p_(i-1)+1)-a_i,
    K_i   = b_i*K_(i-1).                                  (18)

Then

    p_s+1 = (product_(j=1)^s b_j)*(p_0+1)
            - sum_(i=1)^s a_i*product_(j=i+1)^s b_j,      (19)
    K_s   = (product_(j=1)^s b_j)*K_0 != 0.               (20)

**Theorem 4 (same-global-pair composite transport).** A finite H9 adapter
chain is an injective homomorphism on the original finite Laurent coefficient
space. Every terminal coefficient array satisfying the transported image
conditions reconstructs one unique pre-chain pair, and iterating the inverse
reconstructs the unique original translated pair and hence, by the reviewed
bridge binomial inverse, the unique original polynomial pair `P,Q`.

All of the following are therefore equations on one coefficient array, not
independent germs:

- the original H6 rectangle, strict-strip and every face mark;
- the bridge's translated constant polar endpoint and both root projections;
- all negative Laurent rows and all resonant constants;
- every intermediate common-power face;
- the terminal source-contact equations;
- the raw H10 moment and endpoint equations of the original pair.

*Proof.* Each step is injective with explicit inverse on its image by Theorem
3. Their composition is injective and has the composed inverse. Formulae
(18)-(20) follow inductively from (17). Since the same coordinate map is
applied to `F` and `G`, no gluing operation occurs. QED.

This is the precise bridge needed to intersect a terminal H9 contact catalogue
with H10/global endpoint conditions: pull all terminal equations back through
the inverse image map, or push all original marks forward. The two procedures
are equivalent.

## 6. What is closed, and what is downstream

The universal applicability chain is now:

    hypothetical JC2 counterexample
      -> reviewed B-minimal standard pair / actual H6 corner
      -> reviewed translated two-ended global pair (F,G)
      -> for every top root beta:
           Z_beta>0  -> reviewed finite H9 positive-defect continuation
                         -> classified contact on the SAME global pair,
           Z_beta<0  -> H10 regular branch on the SAME raw global pair;
         equality is impossible by Theorem 1
      -> one exact global compatibility system retaining all original marks.

Thus the formerly separate gaps

- "derive an opposite endpoint",
- "cover slopes <=1",
- "cover subcritical roots",
- "show both endpoint/local descriptions come from the same global F,G",
- "preserve polynomial-image marks through the H9 adapters"

are not open applicability arrows in this replacement route.

**Still downstream OPEN:** prove emptiness of every globally marked terminal
contact/H10 compatibility system. In particular the reviewed R7 H9 contact
catalogue classifies genuine local sourced contacts rather than excluding
them. Calling those systems empty here would be a proof of mathematics not
contained in this note.

This distinction is the terminal deliverable requested by the bridge packet:
the bridge into the exact consumers is complete; the consumers' terminal
residual theorem remains a separate research target.

## 7. Hostile controls

1. **Critical synthetic root.** Taking arbitrary polynomials `A,C` can make
   `aE=W`; Theorem 1 does not apply to arbitrary data. Substituting such data
   into (3) shows the constant term cannot equal `-h`. Thus the exclusion is
   genuinely an H6/source consequence, not arithmetic tautology.
2. **Toric zero.** Formula (8) makes `Z_0<0` directly, so the bridge never
   falsely sends the zero root into positive-defect H9.
3. **Local positive-defect contacts.** The R7-H9 controls with nonzero source
   remain allowed; this note routes them to the terminal compatibility system
   and does not call them contradictions.
4. **K1/K2.** Their zero Jacobian keeps them outside (1) with `kappa!=0`; the
   reviewed bridge still uses them only to test endpoint transport.
5. **Completion / finite-row / near-Keller / extreme-row controls.** Exact
   source membership and every row are retained by Theorems 3-4, so no finite
   prefix or invariant-field membership is promoted to descent.
6. **Abhyankar.** Its source is variable rather than the exact constant
   coefficient in (1); no perfect-power inference is made from one face.

## Checkpoint status

- Theorems 1, 3, 4: **AUTHOR PROOF** in this note.
- Theorem 2: new exhaustive composition of Theorem 1 with reviewed R7-H9
  positive-defect termination and reviewed H10's retained regular branch.
- Universal bridge/applicability: **AUTHOR PROOF**, pending independent review.
- Universal terminal emptiness / JC2: **OPEN and not claimed**.
