# Scalar passport, both opposite faces, and the original U1 moment

Status: AUTHOR PROOF, independent review pending; universal H9 OPEN.
Decision: FOLLOW THROUGH. This independently reconstructs the elementary
load-bearing transport statements rather than promoting unreviewed R8 notes.
Main remains 2eee20e8262c66033c8242ba76061f175d71436d.

## 1. Scalar passport through every strict continuation type

Freeze the original COMPLETE pair P,Q and its exact source chart. At an
incoming common-power vertex write its coefficients as

    c_F*a^m, c_G*a^n, a!=0,
    Lambda=c_G^m/c_F^n.

Suppose a strict face has actual commuting forms

    H=lambda*R^m, K=mu*R^n,

with R a genuine polynomial common root and the incoming vertex retained.
If r0!=0 is R's coefficient at that vertex, coefficient matching gives

    lambda*r0^m=c_F*a^m,
    mu*r0^n=c_G*a^n,
    mu^m/lambda^n=c_G^m/c_F^n=Lambda.                   (1)

This argument requires a common incoming vertex of the complete two
faces; it does not infer one from matching degree numbers alone.

The actual radial adapter delta=z*tau^-a,t=tau^b sends R to tau^D*r(z).
The angular adapter delta=tau^-a,t=tau^b*(gamma+z) sends R to tau^D*s(z),
with s regular at the actual nonzero chosen angular root. At a selected
root of multiplicity e, the new common leading coefficient has a nonzero
factor v in BOTH components, to powers m and n. The successor scalars are
lambda*v^m and mu*v^n, so their ratio of powers is still Lambda. This
retains the FULL e, even if R itself is a power. No primitive-root quotient
or character averaging is permitted or needed.

A lower-vertex slide similarly selects one nonzero monomial coefficient
v of R and changes the component scalars to lambda*v^m,mu*v^n. Equation
(1) again applies. Root switches within an already common top and the
preliminary source translation use the same argument. Any additional
coordinate-unit rescaling multiplies a common-root monomial by one unit
whose m-th/n-th powers occur in the two faces, so it cancels in the ratio.

Therefore Lambda is invariant under ALL these actual source-coordinate
transitions. This reconstructs the passport at both the radial and angular
scope used in the read R9/R10 boundary arguments. Existence of the strict
faces and their common-root representation is a separate boundary input;
(1) does not prove boundary termination.

If someone independently rescales the TARGET components, F->aF,G->bG,
then Lambda instead transforms to b^m*a^-n*Lambda and the defect to b^m
Delta. Such a target operation must be recorded, not called a source
adapter with unchanged Lambda. The actual continuing marked pair in the
cited boundary route is never replaced by the auxiliary source-extraction
remainder obtained by subtracting commuting series from G.

## 2. ONE global binomial, without an unproved filtration inference

For every exact pullback Phi,

    Phi(Q^m-Lambda*P^n)=Phi(Q)^m-Lambda*Phi(P)^n.        (2)

This is an identity of the complete elements, including their negative
and zero rows. After every strict adapter the SAME Lambda of section 1
is used, hence (2) is the same global polynomial all along the chain.
Every deck transformation fixing the original source X,Y fixes (2);
selecting a place does not remove its conjugates or project characters.

Equation (2) by itself says NOTHING about associated-graded strictness.
Translations can change a leading filtration. The stronger statement
actually proved in 002 Theorem 5 is confined to pairs with the SAME
complete source and the SAME fixed contact, where the explicit operator
T_r proves the first-row assertion. It must not be extended to an
unrestricted polynomial-support image by ring injectivity.

## 3. Both opposite-face strata

For the original upper-y marks

    [y^(mV)]P=tau_m*x^(mU),
    [y^(nV)]Q=tau_n*x^(nU),

write beta=tau_n^m-Lambda*tau_m^n. The exact upper-y coefficient of the
same global defect is

    [y^(mnV)](Q^m-Lambda*P^n)=beta*x^(mnU).             (3)

In the translated source X=1+u*t^rho,Y=t^-h its complete contribution is
beta*(1+u*t^rho)^(mnU)*t^(-h*mnV). If beta!=0, it is present with all
binomial coefficients. If beta=0, the ENTIRE specified highest-y face
cancels, while lower faces remain undetermined. Neither case is deleted.
A chain from the upper original vertex to H6 could force beta=0, but
existence of such an additional chain must be proved; section 1 only
transports the chain actually present.

The global product rules, with J(A,B)=A_x B_y-A_y B_x, are

    J(P,Delta)=m*Q^(m-1)*J(P,Q),
    J(Q,Delta)=Lambda*n*P^(n-1)*J(P,Q).                 (4)

The second sign is PLUS. These hold in both beta strata. If kappa is a
unit, the original gradient ideal additionally satisfies

    (Delta_x,Delta_y)=(P^(n-1),Q^(m-1)).                (5)

Indeed the derivative vector is the invertible transpose Jacobian matrix
of (P,Q) applied to (-Lambda*n*P^(n-1),m*Q^(m-1)); all scalar multipliers
are units. This elementary global identity must not be transferred as an
ordinary gradient-ideal equality across a ramified chart, whose coordinate
Jacobian is not a unit in its unlocalized polynomial ring. It does not
by itself exclude a contact and is not used as such.

## 4. Exact relationship of 006 to the translated U1 source moment

Read original `docs/jc2-universal-bridge.md` at the frozen main, equation
(B6), and its scoped review
`research/general-pq-carry-20260911/controller-uniform/reviews/r7-jc2-universal-bridge-opus.md`.
The bridge defines

    I_j=[t^-1](G*F_t*F^(-j/S_top)).

For j=0 the fractional factor is 1. Since the residue of d_t(FG) is zero,

    I_0=[t^-1](G*F_t)=-[t^-1](F*G_t).                  (6)

Thus 006's global primitive identity is exactly the value refinement

    I_0=-kappa*[t^-1](X*Y_t),                           (7)

of this zero-index source moment, with its sign fixed. In the translated
initial H6 chart X=1+u*t^rho,Y=t^-h and rho>h>=1 the right side is zero;
it is likewise zero throughout an actual positive radial polynomial-center
chain. For a different adapter use its literal right side in (7).

The U1 source equation alone gives I_0'=0 on a positive monomial source;
it says I_0 is a constant, not that the constant is zero. The latter follows
from the original polynomial primitive P*dQ-kappa*x*dy=dR proved in 006.
The finite shear control of 006 satisfies the exact local source while
having I_0=-C*c!=0, so this distinction has an exact falsifier.

This is the ZERO-INDEX U1 moment. We do not relabel it as the universal
bottom affine moment at another index. The higher and lower U1 modes,
endpoint kernel constants and full inverse-binomial equations remain
required. No count of endpoint constants is interpreted as a dimension
or a proof of residual-system emptiness.

## First gap retained

Sections 1--4 fix the global object, its scalar passport, its opposite
face alternatives and one exact global source moment. The finite defect
presentation of 008 and the marked resonant condition of 006 now use
those SAME data. What remains unproved is that their complete marked
solution scheme is empty for every actually entered positive contact.
No PROVED-HERE promotion or unconditional UniversalCollapse follows yet.
