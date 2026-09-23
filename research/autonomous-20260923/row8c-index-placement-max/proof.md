# Leading-root multiplicity on the actual finite normalizer

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: row8c_index_placement_max. The applications are separately stated
in `application.md`. No authority, index, or Git state is changed.

## 1. Exact carrier and statement

Let F=(P,Q):X=A2_C -> A2_C be an ORIGINAL polynomial Keller map,
J_xy(P,Q)=kappa in C*. Let Y be the normalization of the target in
C(x,y), with its actual open immersion X into Y. Use a smooth boundary
model S0 of this same X, and a point p on a smooth boundary component,
away from the other boundary components. Choose regular local parameters
(t,u) at p, with that boundary given by t=0, and suppose

    dx wedge dy = t^k U(t,u) dt wedge du,   k>=0, U a unit.       (1)

All output poles near p are therefore on t=0. Suppose P has exact
generic pole r>0 there. Write

    H=t^r P regular near p, H(0,u)=u^h A(u), A(0)!=0, h>0.       (2)

Here h is the multiplicity of THIS leading root, not a ramification
index or a number of distinct roots.

Let Z_p be the set of ALL missing prime divisors Z of Y whose normalized
divisorial valuations have center p on S0. For each one set

    a_Z=v_Z(t), e_Z=normal ramification index of Y -> A2 at Z,
    W_Z=image(Z), f_Z=[C(Z):C(W_Z)].

For a target coordinate T=P or Q define

    n_T(W)= [C(W):C(T)] if T|W is nonconstant; 0 otherwise,
    delta_T(Z)=f_Z n_T(W_Z).

Thus delta_T is the degree of the rational map from the smooth projective
model of Z to P1 induced by T, with degree zero for a constant map. It
is not e_Z. The degrees are function-field degrees; no smoothness or
residue-degree-one hypothesis on the missing curve is imposed.

**Theorem RM.** On this same actual normalizer,

    h = sum_(Z in Z_p) a_Z delta_P(Z)
      = sum_(Z in Z_p) a_Z f_Z n_P(W_Z).                       (RM)

Every Z in Z_p has e_Z>=k+2. More precisely, if b_Z=v_Z(u),

    e_Z >= (k+1)a_Z+b_Z.                                     (RB)

Consequently Z_p is nonempty, and different leading roots on the same
boundary component yield disjoint nonempty sets of actual ramified
missing primes. Components with P constant contribute ZERO in (RM);
they are neither discarded from Y nor counted as P-dicriticals.

If Q also has positive pole and root multiplicity h_Q at p, the same
argument gives the simultaneous identity

    (h,h_Q)=sum_(Z in Z_p) a_Z f_Z
                              (n_P(W_Z),n_Q(W_Z)).            (VRM)

Every prime in the sum has at least one nonzero coordinate degree,
because a finite map cannot contract a prime divisor to a point.

Original-polynomial specializations include the reviewed toric chart
t=xy, B=x^(m+1)y^m at B=d!=0, where u=B-d and k=0. At its first free
blowup B=c+ts, the chart near a finite s-value has k=1. This extends
the existing one-prime-per-root producer by retaining the complete
multiplicity and the higher index forced at the next boundary level.

The first consumer is the actual complete prime budget or target
projection degrees. No arbitrary row-8c source is admitted to this
boundary chart by the theorem.

## 2. A P-dicritical cannot have a Q pole

Resolve the maps to BOTH P1 coordinates on a smooth projective boundary
completion of X, using only boundary point blowups. Denote the resulting
morphism by g:S -> P1 x P1. It dominates S0 near p. This choice also
resolves the P-pencil; resolving only a map to P2 would not automatically
resolve the projection to P1 at [0:1:0].

Every exceptional curve C above p has positive order for the pulled-back
original two-form. Indeed (1) pulls back to the sum of the effective
relative canonical divisor of the point blowups and k times the
effective pullback of t=0. The first order is k+1, and later point
blowups preserve positivity. Equivalently, each ordinary blowup adds
one plus the orders of the form divisors through its center.

Suppose P|C is nonconstant. At its generic point take a local equation
z for C and a tangential parameter w. If Q has a pole of order b>0,
write Q=z^-b q with q a unit. The residue p0(w) of P is nonconstant,
so its derivative is nonzero in characteristic zero. The leading term
of dP wedge dQ then has order exactly -b-1: its coefficient is a
nonzero multiple of b q|C dp0. This contradicts the positive form
order and the exact identity dP wedge dQ=kappa dx wedge dy.

Thus every P-dicritical above p has Q finite at its generic point.
It maps to a curve meeting the affine target, rather than to an
infinity point of the projective P-pencil.

The Stein factorization of g has finite normal middle surface equal
to the normalization of P1 x P1 in C(x,y). Its restriction to the
affine target is exactly Y. A P-dicritical cannot be contracted in
the birational factor S -> Y: its composite image is a curve and
Y -> A2 is finite. It therefore gives a prime Z of Y. Normality makes
the birational factor an isomorphism at the generic point of this
prime, so the valuation, residue field, and all degrees are unchanged.
Its center is outside X, hence this is an actual missing prime.

Conversely, any Z in Z_p with delta_P(Z)>0 has a strict transform that
is an exceptional P-dicritical above p. There are no extra
P-dicritical contributions from curves contracted in Y.

## 3. The exact multiplicity identity

Choose a generic finite scalar lambda and consider the local curve

    Gamma_lambda: H-lambda t^r=0.

It has no component t=0 and its local intersection multiplicity with
t=0 at p is h, since reduction modulo t gives u^h A(u). The curve
is reduced for generic lambda: on t!=0 the Keller condition makes
P a submersion, and no component can be supported on t=0.

Normalize the curve germ. The elementary local intersection formula
gives

    h=sum_(branches gamma through p) ord_gamma(t).             (3)

On the resolved surface choose lambda outside the finite set of
constant P-values of exceptional components, values of crossings,
and critical values of the nonconstant P-restrictions. The strict
transform of Gamma_lambda then meets the exceptional fibre above p
only at smooth general points of P-dicritical components, transversely.
For a component corresponding to Z there are exactly delta_P(Z)
such points. At each of them, t is a local equation for that component
to the power a_Z times a unit, so the branch contributes a_Z to (3).

Section 2 identifies precisely these components with the same Y-primes.
Substitution into (3) proves (RM), including the residue factor f_Z.
Applying the argument to Q proves (VRM). Primes on which P is constant
do not meet a generic P-fibre; their zero contribution is necessary.

## 4. Index bound and scope

At a prime Z centered at p write t=z^a A, u=z^b C, with A,C units.
Direct differentiation gives ord_Z(dt wedge du)>=a+b-1. Hence (1)
has order at least ka+a+b-1. At a generic finite target image curve,
separability and the normalized ramification index give order e_Z-1
for the pullback of the affine target volume form. This is the same
generic calculation used in the reviewed root-extraction budget.
The full Keller identity proves (RB), and a,b>=1 gives e_Z>=k+2.

Thus a root on a volume-order-one boundary yields e>=3, even though a
root on the toric predecessor yields only e>=2. Neither inequality
alone gives an upper index bound or a cable-piece attachment.

For sole-active W, (RM) in particular makes h divisible by n_P(W)
whenever P is nonconstant on W. This is a same-coordinate condition:
an arbitrary target change can alter n_P and the output leading face.
It is not permission to substitute a target normalization parameter
for an original source coordinate.

The surface-specific step is the generic P-pencil, a CURVE whose
boundary branches are counted by the local intersection in (3),
together with the two-form pole test at a P-dicritical curve. No
higher-dimensional inversion principle is inferred. In particular
the C3 normalization control is not excluded or inverted.

The proof does not use a finite coefficient search, termination of
the inverse-Z expansion, a short-stub hypothesis, or a guessed
normalizer. Local rational maps can satisfy its local premises; their
prime degrees and ramification must obey the same identities. What
is additional in an actual-source application is the identification
with the complete global Y and its independently supplied budgets.

## 5. Checks and first gap

`check.py` calibrates (RM) by counting the roots of explicit generic
fibres and by directly resolving rational maps, rather than checking
that symbolic repository data reproduce this statement. It checks
arbitrary-index local volume controls, a constant-coordinate case,
a local nodal degree-(2,3) example, and a Q-pole mutation that fails
the required volume order. These checks do not replace Sections 2-4.

The general theorem is a positive actual-source producer, with no gap
claimed in its stated implication. The open universal producer is
admission of an arbitrary row-8c source to the split face analyzed in
`application.md`, or a different complete global budget contradicting
the actual contributions in (RM).
