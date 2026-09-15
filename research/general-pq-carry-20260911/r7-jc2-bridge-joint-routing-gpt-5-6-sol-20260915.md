# R7 universal bridge continuation: exhaustive H9/H10 root routing

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r7-jc2-bridge-joint-routing-gpt-5-6-sol-20260915-final`.

This note continues the independently reviewed universal bridge
`docs/jc2-universal-bridge.md`. It does not claim universal residual emptiness
or unrestricted JC2. Its purpose is narrower and exact: remove the old
conditional `AS(c;E_-)` statement from the *applicability bridge* by routing
every finite root of the actual common top either into the reviewed R7-H9
positive-defect continuation or directly into H10's complete raw-atlas local
consumer, while proving that every H9 adapter transports the same global pair
and all source marks exactly.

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
- reviewed H10 raw-atlas top moments and finite-place alternatives. H10's
  positive-pole alternatives remain available when their guard holds, and
  its regular `lambda<=0` branch is explicitly retained when `a*alpha<1`.

FIRST GAP after this note: solve the resulting globally marked terminal
contact/H10 compatibility systems. That is a downstream theorem, not a
missing applicability arrow.

FALSIFIER: a root with `a E = W`; an H9 adapter that loses injectivity or
turns one global pair into independently assignable germs; a supercritical
root not covered by the reviewed positive-defect theorem; or a subcritical
root outside H10's complete local-alternative interface.

FORBIDDEN: identify H9 terminal contact classification with emptiness; infer
source descent from deck invariance; treat formal recentering as a plane
automorphism; use the old H5 polygon as a universal input; delete negative
rows or endpoint constants; infer `lambda<=0` merely from `a*E/W<1`.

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
    A(u)=u^r0 product_i (u^h-lambda_i)^e_i,
    W=rho*r0-h*s0>0,
    rho>h>=1, r0>s0>=0.                                  (2)

All face scalars can be restored. The bridge translation additionally
supplies the exact constant polar endpoint and the inverse binomial source
marks.

The H6 auxiliary face gives a polynomial

    C(u)=u*f(u^h)

satisfying the reviewed identity

    W*C' - a*(A'/A)*C = -h,                              (3)

and H6 gives `f(0)=1/(s0-r0) != 0`.

For a finite root `beta` of `A`, put

    E_beta=ord_beta A,
    Z_beta=a*E_beta-W,
    alpha_beta=E_beta/W.                                  (4)

## 2. Resonance exclusion at every starting root

**Theorem 1 (no critical starting root).** For every finite root `beta` of
`A`,

    a*E_beta != W.                                        (5)

Moreover `C` has a simple zero at every root of `A`, and

    (W-a*E_beta) C_1 = -h                                (6)

where `C_1` is the coefficient of `(u-beta)` in `C`.

*Proof.* Let `z=u-beta`, `A=z^E U` with `U(0)!=0`. Then

    A'/A=E/z + U'/U.

Because the right side of (3) is regular and nonzero, the pole from
`(A'/A)C` forces `C(beta)=0`. If `ord_beta C=q>=2`, both `W C'` and
`(A'/A)C` vanish at `z=0`, contradicting the constant `-h`. Hence `q=1`.
Writing `C=C_1 z+O(z^2)` and taking the constant term of (3) gives (6).
Since `h!=0`, its factor `W-aE` cannot vanish.

At `beta=0`, H6 already gives `C=u f(u^h)` with `f(0)!=0`. In fact

    W-a*r0
      = rho*r0-h*s0-(rho-h)r0
      = h*(r0-s0) > 0,                                   (7)

so the toric-zero root is always strictly subcritical. QED.

This uses the actual GGV/H6 auxiliary eigenpolynomial and the nonzero
monomial Keller source; it is not a genericity assumption.

## 3. Exhaustive joint routing

Equation (5) gives the disjoint exhaustive dichotomy

    Z_beta>0    or    Z_beta<0                             (8)

at every finite top root.

**Theorem 2 (universal H9/H10 root routing).** Every finite root of the actual
common top is covered by exactly one of the following *routing conditions*.
The H10 consumer itself may contain several local alternatives; this theorem
does not select one of them without its own `lambda` guard.

### (H9+) Supercritical root

If `Z_beta>0`, then `a*E_beta>W`. The complete translated pair (1) satisfies
the hypotheses of the independently reviewed R7-H9 positive-defect
termination theorem with source degree `p=a-1` and constant nonzero source
coefficient `-h*kappa`. Therefore, without any slope restriction and without
the old conditional `AS(c;E_-)`, the SAME complete pair admits a finite
sequence of exact joint Newton slides/nonzero-root adapters ending at a
classified noncommuting source contact. Every negative row and every original
source/image/endpoint mark is carried through the composite map.

This invokes the reviewed theorem; it does not assert that the terminal
contact is impossible.

### (H10) Subcritical root

If `Z_beta<0`, then

    a*alpha_beta=a*E_beta/W < 1.                          (9)

The reviewed raw H10 top moments, automatic primitive and finite-place local
analysis apply to the same pair (1) with its U1/bridge endpoint data and
exact source membership. H10 Theorem 3 says that under (9) the regular
`lambda<=0` branch must be retained. If the actual local pole parameter is
positive instead, H10's critical/common-power positive-pole alternatives
apply according to their own guards. Thus (9) proves *coverage by H10*, not
that the actual solution necessarily has `lambda<=0`.

No adapted H9 collapse is needed as a bridge hypothesis at a subcritical
root: H10 already supplies the exhaustive local consumer there.

There is no equality sector by Theorem 1. Hence (H9+) plus (H10) covers every
finite root of every actual H6 corner. QED.

**Architectural consequence.** The old H9 statement `AS(c;E_-)` is not a
load-bearing *applicability* hypothesis in the joint route. Positive-defect
roots use the reviewed constructive R7-H9 continuation; subcritical roots
are sent directly to H10's full local-alternative theorem. The legacy
all-roots H9 collapse claim may remain open without leaving a hole in the
H9/H10 bridge.

## 4. Exact transport through one H9 adapter

The preceding routing is useful only if a terminal H9 contact still belongs
to the same original global pair. The existing R7-H9 notes record this; the
following gives an explicit invertible coefficient contract.

Fix integers `a0,b0>=1`, a center `beta`, and set

    delta = beta + v*tau^(-a0),
    t     = tau^b0.                                       (10)

Let `Phi` be substitution by (10).

**Theorem 3 (one-step exact marked-image transport).** `Phi` is injective.
Its image and inverse are obtained in two exact stages:

1. translate `delta=beta+w`, an automorphism with inverse `w=delta-beta`;
2. substitute `w=v*tau^(-a0), t=tau^b0`; on exponent pairs

       (k,j) -> (k, b0*j-a0*k).                           (11)

This map is injective. A terminal monomial `v^k tau^ell` is in the monomial
image exactly when

       ell+a0*k is divisible by b0,                       (12)

and then its unique preimage is

       w^k t^((ell+a0*k)/b0).                             (13)

Consequently any finite list of original coefficient/support/face equations
has an equivalent finite list after the adapter, obtained by triangular
binomial translation followed by (12). No deck-invariance shortcut is used.
QED.

The coordinate Jacobian is

    det d(delta,t)/d(v,tau)=b0*tau^(b0-a0-1).             (14)

Thus an exact source `J(F,G)=K*t^p` transforms into

    J(F o Phi,G o Phi)=b0*K*tau^(b0*(p+1)-a0-1),          (15)

and its coefficient remains constant and nonzero.

## 5. Composite adapter theorem

Apply (10) successively, with data `(a_i,b_i,beta_i)`, `i=1..s`, to BOTH
components. Write `p_0=a-1`, `K_0=-h*kappa` and

    p_i+1 = b_i*(p_(i-1)+1)-a_i,
    K_i   = b_i*K_(i-1).                                  (16)

Then

    p_s+1 = (product_(j=1)^s b_j)*(p_0+1)
            - sum_(i=1)^s a_i*product_(j=i+1)^s b_j,      (17)
    K_s   = (product_(j=1)^s b_j)*K_0 != 0.               (18)

**Theorem 4 (same-global-pair composite transport).** A finite H9 adapter
chain is injective on the original finite Laurent coefficient space. Every
terminal coefficient array satisfying the transported image conditions
reconstructs one unique pre-chain pair, and iterating the inverse reconstructs
the unique original translated pair and hence, by the reviewed bridge
binomial inverse, the unique original polynomial pair `P,Q`.

Therefore all of the following are equations on one coefficient array, not
independently assignable germs:

- the original H6 rectangle, strict-strip and every face mark;
- the bridge's translated constant polar endpoint and both root projections;
- all negative Laurent rows and all resonant constants;
- every intermediate common-power face;
- terminal source-contact equations;
- raw H10 moment and endpoint equations of the original pair.

*Proof.* Each step is injective with explicit inverse on its image by Theorem
3. Composition stays injective. Equations (16)-(18) follow from (15), and the
same coordinate map is applied to both F and G. QED.

This permits exact intersection of a terminal H9 contact catalogue with
H10/global endpoint conditions: pull terminal equations back through the
inverse image map, or push original marks forward. The procedures are
equivalent.

## 6. What is closed, and what is downstream

The applicability chain is now

    hypothetical JC2 counterexample
      -> reviewed B-minimal standard pair / actual H6 corner
      -> reviewed translated two-ended global pair (F,G)
      -> for every top root beta:
           Z_beta>0 -> reviewed finite H9 positive-defect continuation
                        -> classified contact on SAME global pair,
           Z_beta<0 -> complete H10 local-alternative consumer on SAME raw pair,
           Z_beta=0 -> impossible by Theorem 1
      -> one exact global compatibility system retaining all original marks.

Thus the formerly separate gaps

- derive an opposite endpoint,
- cover slopes <=1 in the positive-defect sector,
- cover subcritical roots,
- show both endpoint/local descriptions come from the same global F,G,
- preserve polynomial-image marks through H9 adapters

are not open applicability arrows in this replacement route.

**Still downstream OPEN:** prove emptiness of every globally marked terminal
contact/H10 compatibility system. The reviewed R7 H9 contact catalogue
classifies genuine local sourced contacts rather than excluding them, and
H10's local alternatives are necessary branches, not universal
contradictions.

This is the bridge packet's terminal deliverable: the bridge into exact
consumers is complete; their universal terminal residual theorem is separate.

## 7. Hostile controls

1. A synthetic datum can have `aE=W`, but then (3) cannot have nonzero
   constant right side. Resonance exclusion genuinely uses H6/source data.
2. Formula (7) makes the toric-zero root subcritical; it is not falsely sent
   to positive-defect H9.
3. Local positive-defect contacts with nonzero source remain allowed and are
   routed to the terminal compatibility system, not called contradictions.
4. K1/K2 have zero Jacobian and remain endpoint controls only.
5. Completion, finite-row, near-Keller and extreme-row controls cannot exploit
   a lost mark or truncated row because Theorems 3-4 are exact on the full
   coefficient array.
6. Abhyankar has variable source; no perfect-power inference is made from one
   face.
7. A subcritical fixture with positive local `lambda` is not excluded: it is
   handled by H10's positive-pole alternatives. This explicitly guards the
   repaired scope of Theorem 2.

## Checkpoint status

- Theorems 1, 3, 4: **AUTHOR PROOF** in this note.
- Theorem 2: new exhaustive composition of Theorem 1 with reviewed R7-H9
  positive-defect termination and reviewed H10's complete local alternatives.
- Universal bridge/applicability: **AUTHOR PROOF**, pending independent review.
- Universal terminal emptiness / JC2: **OPEN and not claimed**.
