# E-GENERIC 08: one integral source coordinate forces constant primitive zero-weight residue

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-5.6 Sol. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, repository gate, Lean run, or independent review is asserted.

Continuation initial main: `26b2c3c3e69a4560995b68b7e88d1c18ba0a80b7`.
Pre-write main after dependency refresh: `3de7743abd70eda22bc4ce5b51d4d85ffc218209`.
The new E-GENERIC/07 projective-branch-motion packet, its current review
record, PLAN, and the clean-room source-to-SV controls were read. This file
does not overwrite those packets or any shared dashboard.

## 0. Exact advance and scope

Let
[
F=(P,Q)in mathbf C[x,y]^2,qquad J(P,Q)=kappainmathbf C^*,
]
and let (X) be the finite normalization of
(mathbf C[P,Q]) in (mathbf C(x,y)), with the actual open immersion
(mathbf A^2hookrightarrow X). Let (Esubset Xsetminusmathbf A^2)
be one missing prime. All statements below are at the generic smooth point
of (E), so singular points of (X) away from that generic point are not
silently removed.

Assume that one nonconstant affine-linear source form is regular at (E).
After an invertible affine source change and a scalar normalization of the
Jacobian, write that form as (y). Then:

**Theorem IR (integral-direction rigidity).**

1. The restriction (y|_E) is constant, say (cinmathbf C).
2. Put (widetilde y=y-c). Write
   [
   v_E(x)=-a<0,qquad v_E(widetilde y)=k>0,
   qquad g=gcd(a,k),
   ]
   and define the primitive weight-zero Laurent monomial
   [
   	au=x^{k/g}widetilde y^{a/g}.
   ]
   Its residue (	au_0inmathbf C(E)^*) is necessarily constant.

Equivalently, under the stated one-integral-source-direction hypothesis,
a polynomial Keller pair cannot realize a missing divisor with nonconstant
primitive zero-weight residue.

This is a genuine whole-polynomial-ring statement. It is stronger than the
previous leading-two-form dichotomy in the clean-room packet, but it does
**not** prove that every missing divisor admits a regular affine-linear source
form, and it does not prove the source-velocity equation (SV) after
(	au_0) becomes constant.

The first remaining bridge is therefore explicit:

[
	ext{actual Keller missing divisor}
Longrightarrow
	ext{one regular affine-linear source direction},
]
or a replacement theorem handling the no-common-regular-direction sector.

## 1. A regular affine source coordinate is constant on the missing line

At the generic point of (E), (X) is regular in codimension one. Choose
a uniformizer (s) normal to (E) and a separating tangential parameter
(w) in (mathbf C(E)). Since (E) is missing, (x,y) cannot both be
regular there: if they were, the original coordinate morphism would extend
at the generic point into (mathbf A^2), contradicting that (E) is a
boundary prime. Thus, after exchanging the two affine coordinates if
necessary,
[
x=s^{-a}(X_0(w)+O(s)),qquad a>0,quad X_0
e0,
]
while regularity of (y) gives
[
y=y_0(w)+O(s).
]

The target coordinates (P,Q) are regular on the finite normalization.
Hence (dPwedge dQ) has no pole at the generic point of (E). The rational
two-form identity on the common function field is
[
dPwedge dQ=kappa,dxwedge dy.
]
The coefficient of (s^{-a-1}dswedge dw) on the right is
[
-a,X_0(w)y_0'(w).
]
It must vanish. Characteristic zero and (X_0
e0) give
(y_0'(w)=0), hence (y_0=cinmathbf C).

Because (y-c) vanishes at the generic point of (E), its divisorial
valuation is some integer (k>0). Thus
[
widetilde y
=s^k(Y_0(w)+O(s)),qquad Y_0
e0.
]

This proves part 1 without assuming that the normalization surface is smooth
everywhere, that (E	opi(E)) is unramified, or that either target
restriction is a coordinate.

## 2. The valuation weight and its primitive zero-weight element

Define a weight on source monomials by
[
omega(x)=-a,qquad omega(widetilde y)=k.
]
For
[
g=gcd(a,k),qquad K=k/g,qquad A=a/g,
]
the primitive integral solution of
(-ai+kj=0) is ((i,j)=(K,A)). Hence every weight-zero
source monomial is a power of
[
	au=x^Kwidetilde y^A.
]

Its leading residue is
[
	au_0=X_0(w)^K Y_0(w)^Ainmathbf C(E)^*.
]

Assume for contradiction that (	au_0) is nonconstant. Since
(mathbf C) is algebraically closed and (mathbf C(E)) has transcendence
degree one, (	au_0) is transcendental over (mathbf C).

## 3. No negative-weight face can occur in a regular source polynomial

Let (Hinmathbf C[x,widetilde y]) be nonzero. Group its monomials by
weight. Fix one weight (lambda). The exponent pairs on that weight line
differ by integer multiples of ((K,A)). Factoring one endpoint monomial,
the weight-(lambda) face has the form
[
x^{i_0}widetilde y^{j_0} f(	au)
]
for a nonzero polynomial (finmathbf C[T]), after choosing
(i_0,j_0ge0) from the finite face support.

Its leading coefficient along (E) is
[
X_0(w)^{i_0}Y_0(w)^{j_0} f(	au_0(w)).
]
The first two factors are nonzero in (mathbf C(E)), and the last factor
cannot vanish because (	au_0) is transcendental and (f
e0).
Consequently the divisorial valuation of (H) is exactly the least weight
of a monomial occurring in (H):
[
v_E(H)=min{omega(x^iwidetilde y^j):
[x^iwidetilde y^j]H
e0}.                 	ag{3.1}
]

In particular, if (H) is regular at (E), every monomial in its support
has nonnegative weight. A negative-weight face cannot be hidden by
cancellation.

Apply this to (P) and (Q). They are elements of the normalization and
hence regular at (E), while they are literal polynomials in the original
source coordinates. Therefore **neither (P) nor (Q) contains any
negative-weight source monomial**.

In particular the monomial (x), of weight (-a), occurs in neither
polynomial.

## 4. A nonzero constant Jacobian requires the forbidden (x,y) pair

Consider two source monomials
[
M=x^iwidetilde y^j,qquad N=x^pwidetilde y^q.
]
Their Jacobian is
[
J(M,N)=(iq-jp),
x^{i+p-1}widetilde y^{j+q-1}.            	ag{4.1}
]

For a **constant** monomial to occur with nonzero coefficient in (4.1), one
must have
[
i+p=1,qquad j+q=1,qquad iq-jp
e0.
]
With nonnegative integer exponents, this forces exactly the ordered pair
[
(M,N)=(x,widetilde y)
quad	ext{or}quad
(M,N)=(widetilde y,x).
]

There is no other source of the constant coefficient of a polynomial
Jacobian: differentiation of a constant monomial contributes zero, and every
other exponent pair leaves a positive exponent of (x) or (widetilde y).

But Section 3 proves that the negative-weight monomial (x) occurs in
neither (P) nor (Q). Therefore the constant coefficient of
(J(P,Q)), expressed in the polynomial variables (x,widetilde y), is
zero. This contradicts
[
J(P,Q)=kappainmathbf C^*.
]

The contradiction proves that (	au_0) must be constant. QED.

Notice that no comparison of total weights in the Jacobian was needed. In
particular the proof covers (k<a), (k=a), and (k>a) uniformly, and
does not assume a finite truncation of either polynomial.

## 5. Coordinate invariance and the exact source hypothesis

Suppose the regular source direction is an affine-linear form
[
ell=alpha x+eta y+gamma
]
with ((alpha,eta)
e(0,0)). Complete (ell) to an invertible affine
source coordinate system ((x',y')) with (y'=ell). The transformation
has constant nonzero determinant, so a constant nonzero Jacobian remains a
constant nonzero Jacobian after scalar renormalization. The theorem applies
to ((x',y')).

Thus the hypothesis is precisely
[
R_E:={(alpha,eta)inmathbf C^2:
v_E(alpha x+eta y)ge0}
e{0}.        	ag{5.1}
]

For one-polar places (R_E) is normally a line; for a genuinely both-polar
place it can be zero. Different missing components may have different
regular directions. This note proves a **componentwise** theorem and does
not assume
[
igcap_E R_E
e{0}.
]

If a single common affine direction is regular on every missing component,
one affine source change simultaneously puts every component in the
constant-(	au_0) sector. The theorem does not claim such a common
direction always exists.

## 6. Controls

### 6.1 The clean-room local volume control lands in the allowed constant sector

For
[
x=w/s,qquad y=s/w+s^2,
]
one has (a=k=1),
[
	au=xy=1+s w,qquad 	au_0=1.
]
The exact identity
[
dxwedge dy=-2,dswedge dw
]
is therefore consistent with the theorem. This control refuted the false
claim (kge a+1); it does not refute integral-direction rigidity.

### 6.2 Why local exact volume without whole-plane polynomiality is insufficient

The clean-room formal target pair
[
P=w^3-rac{2s}{1+2w},qquad Q=w+w^2
]
has the same regular volume form and non-SV boundary motion, but solving for
the source chart gives
[
w^2=x(xy-1).
]
Thus (P,Q) are not polynomials in the global source variables (x,y).
Section 4 uses exactly the missing whole-plane fact: the constant term of a
**polynomial** Jacobian can only come from literal source monomials (x)
and (y). A formal/ramified source algebra can evade that support argument.

### 6.3 The constant-(	au_0) restriction algebra is still nontrivial

For the recorded example
[
a=2,quad k=3,quad
x=s^{-2}w^2,qquad
widetilde y=s^3w^{-3}(1+s/2),
]
one has (	au_0=1). The earlier proposed single generator
(x(	au-1)^2) has boundary class proportional to (w^2), while
(x^2widetilde y(	au-1)) has class proportional to (w).
Thus this theorem deliberately stops before claiming a one-generator
degree-zero restriction algebra.

## 7. Corrected next object in the constant-residue sector

The natural continuation is not the refuted generator. Choose integers
(r,s) with
[
K s-A r=1
]
and put the Laurent companion
[
ho=x^rwidetilde y^s.
]
Then
[
v_E(ho)=g.
]
If
[
sigma=v_E(	au-C)>0,qquad d=gcd(g,sigma),
]
the valuation-zero Laurent ratio
[
z_E=rac{(	au-C)^{g/d}}{ho^{sigma/d}}              	ag{7.1}
]
has a well-defined nonzero residue in (mathbf C(E)).

Every Laurent monomial in (	au-C,ho) of valuation zero has exponent
vector an integer multiple of
[
(g/d,-sigma/d),
]
so its leading boundary class is a Laurent power of the residue of (z_E).
This observation repairs the specific generator mistake recorded in the
clean-room packet: in its ((a,k)=(2,3)) example, the residue of (z_E)
is proportional to (w), not (w^2).

This does **not** yet prove that the full polynomial restriction algebra
[
mathcal R_E=
operatorname{im}{Hinmathbf C[x,y]:v_E(H)ge0}
longrightarrow mathbf C(E)
]
equals a polynomial ring in that residue. Polynomial support constraints can
select a proper numerical-semigroup subalgebra of
(mathbf C[z_E,z_E^{-1}]capmathbf C(E)), and poles/zeros of the residue
must be retained. The exact next task is to compute that semigroup and couple
its first transverse layer to (J(P,Q)=1).

## 8. Dependency and review contract

The proof uses only:

* the literal original polynomial source;
* regularity of (P,Q) on the finite normalization;
* equality (dPwedge dQ=kappa dxwedge dy);
* one regular affine-linear source direction at one missing divisor;
* characteristic zero.

It does not use E-GENERIC/01--07, the trace-image conjectural adapter, a
compactified horizontal lift, symmetry production, or a special-value
extension theorem. Those lanes remain independent.

Fresh Luna obligations:

1. Rebuild Section 1 in a DVR at the generic point of a possibly singular
   normal surface and check that no hidden smooth-surface hypothesis enters.
2. Check the weight-face factorization for all finite source supports,
   including tied endpoints and (C=0) mutations.
3. Verify that nonconstant (	au_0) is enough to prevent every negative
   face cancellation and that no completion/convergence assumption is used.
4. Rebuild the constant-Jacobian support argument and verify that only the
   literal (x,widetilde y) monomial pair can produce the constant term.
5. Test affine source-coordinate changes and the both-polar/no-common-direction
   scope.
6. Check the clean-room controls and the corrected Laurent ratio (7.1);
   do not promote the unproved restriction-algebra equality.

**Proposed narrowing after review:** in the source-to-SV branch, every missing
component with (R_E
e0) is forced into the constant primitive zero-weight
sector. The surviving source problem is therefore the union of:

* components with (R_E=0) (both source directions polar), and
* the constant-(	au_0) restriction-algebra / first-transverse-layer problem.

Neither surviving sector is closed here, and unrestricted JC2 remains open.
