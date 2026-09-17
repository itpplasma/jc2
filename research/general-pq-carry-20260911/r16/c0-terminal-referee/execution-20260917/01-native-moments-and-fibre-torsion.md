# C0: native weighted moments, exact fibre torsion and Faber transport

17 September 2026. AUTHOR-PROOF for the elementary all-index statements below;
independent review required. Computations are separately EXACT-COMPUTATION.
No unrestricted JC2 proof or polynomial counterexample is claimed. No novelty
priority is asserted for relative exactness, Faber compression or residue methods.

## 0. Input and branch boundary

The complete open-branch collection was refreshed. Initial pins:

- main: 141035be8ee2376c9f41092c1af44c4d947ddaad;
- existing C0: 09dcc70e983fb167fe07fa1a8fafcea75458cf8d;
- repeated-face: 1afa70ee6d6764a73ba34166e136114c2f07492d;
- CAS: a8497ced793c21d9f5c37d587e5977171020cb11;
- slope-one: 05df3daa7dd2f2b37cb4be01e38fe02b22686b43.

Initial comparisons establish that repeated-face and CAS are ancestors of the observed
main. The slope-one branch has seven commits beyond its common base and C0 one;
the current files on each were read rather than treating their absent integrations
as absent mathematics. Main's new Kaliman programme is retained as an alternative
normalization, not silently combined with degree-minimal RNS. The slope-one
packet already proves the unweighted native functional. This note extends the
functional, proves its exact moving-input law, and identifies the global
polynomial obstruction removed by integral fibres.

A later refresh observed main b0a2a84b425aea1a269a9e94a2414a60df9cf380, containing
both C0 checkpoint 13 and the complete slope-one packet. The CAS and slope-one
refs were subsequently retired after integration. The repeated-face worker
advanced to 5f677251c07b499b87a66c1139d180082a07ed33 and independently registered
the SAME integral-fibre primitive theorem and the earlier native staircase as
proof targets. Its prediction was read. This is overlapping mathematical work,
not a claim of novelty or an independent review of this note. The explicit
fibre-torsion sequence, weighted moving-input law, and tested native/Faber
transport remain the distinguishing contributions of this packet.

The final pre-write refresh found a concurrent controller checkpoint 14 at
387d3453c83afe9a001f51610177f8728b943557. Its four records were fully re-read,
preserved verbatim under checkpoint-14-preserved/, and retained as the first
parent of this checkpoint's merge with main. Repeated-face advanced to
 a51e3c0e5526c5805f81f8bcf9c9ae4a566dbacf by merging main; no new completed
primitive theorem is claimed from that merge. Our publication is checkpoint 15.

Only the assigned controller directory/ref is written. Shell Git DNS failed;
there was no successful shell fetch/checkout or repository-wide gate. Remote
reads/writes use the authorized GitHub API. The complete local checker is
reproducible by `python verify_native_moments.py` in this packet's directory.

## 1. Native weighted functional, all polynomial mate degrees

Let A=C[x,y], P nonconstant, delta=J(P,-), and let gamma be any place on the
normalization of an irreducible component of the actual reduced fibre P=c.
For F in A define

    A_F(x,y)=integral_0^x F(u,y) du,
    Lambda_gamma(F)=Res_gamma(A_F dy).

Coefficientwise integration makes A_F polynomial. For every polynomial Q,

    R=integral_0^x Q(u,y)P_x(u,y)du
           +integral_0^y Q(0,v)P_y(0,v)dv

satisfies the literal identity

    dR=Q dP+A_(delta Q) dy.                         (1)

This is the slope-one packet's native primitive and applies to any actual
fibre place, with no slope, square-free face or projection-rank restriction.
Restriction to P=c proves Lambda_gamma(delta Q)=0. For h in C[T],

    h(P) delta Q=delta(h(P)Q),

hence

    Lambda_(gamma,h)(F):=Lambda_gamma(h(P)F)
    satisfies Lambda_(gamma,h)(delta Q)=0.          (2)

Thus Lambda_gamma(h(P))!=0 certifies that delta Q=1 has NO polynomial solution,
with unrestricted Q degree. There is no assertion that such a witness exists
for every noncoordinate P. The functional depends on the complete P and the
chosen component/place, not just on its first face.

### Coordinate transport without changing the original ring

Let sigma:(X,Y)->(x,y) be a polynomial source automorphism of determinant d!=0.
Set P_sigma=P composed with sigma, F_sigma=F composed with sigma, and choose
corresponding normalized places gamma_sigma and gamma. Then

    Lambda_(P_sigma,gamma_sigma,h)(F_sigma)
       = d^(-1) Lambda_(P,gamma,h)(F).              (3)

Indeed d(sigma^*(A_(h(P)F)dy))=d*h(P_sigma)F_sigma dX wedge dY. Its difference
from d times the new native primitive is closed polynomial, hence polynomial
exact by coefficientwise integration. Its residue is zero. Thus the zero or
nonzero witness property is invariant under every legal polynomial source
change. No birational blowup is asserted to be an automorphism.

## 2. Exact moving-input formula: no fixed-P linearization

Consider an algebraic/analytic parameter epsilon on a locus where a chosen
normalized branch can be written x=X(y,epsilon), with a fixed ramified y
parameter and P_epsilon(X(y,epsilon),y)=c_epsilon. A coefficient-field extension
needed to follow a branch is used only to compute its residue. The identity
below is asserted on such a simultaneous normalization stratum; no passage
through a branch collision or change of ramification is hidden.

For m>=1 and polynomial F_epsilon put

    L_m(epsilon)=Res integral_0^X
             (P_epsilon(u,y)-c_epsilon)^m F_epsilon(u,y)du dy.

Differentiation gives EXACTLY

    dL_m/depsilon = Lambda_gamma(
       m(P-c)^(m-1)(Pdot-cdot)F+(P-c)^m Fdot).      (4)

The moving endpoint term is zero because (P(X,y)-c)^m=0. But Pdot in the
integrand is NOT zero and cannot be discarded. For m=0 the result is Lambda_gamma(Fdot) plus the additional term

    Res_gamma( F*(cdot-Pdot)/P_x * dy),            (5)

where this expression is taken in the branch function field. If this x-over-y
presentation is degenerate, use another local projection; no division by a
vanishing initial face derivative is licensed.

Equation (4) is an all-index transport law, not a native-divisibility theorem.
Repeated differentiation lowers m and ultimately reaches (5). Consequently
positive weight does not justify an infinite fixed-P induction. This directly
retains the moving-input coupling missing from the historical digit argument.

A second useful specialization holds on a moving smooth fibre P=c, for fixed
P and F=1. On a local parameter cover following a place, write
R_m(c)=Lambda_gamma(P^m). Then

    R_m'(c)=c^m Res_gamma(dy/P_x)=c^m R_0'(c).      (6)

When R_0 is identically zero, the higher R_m can be NONZERO constants. They
cannot be discarded by inferring C[P]-linearity of Lambda.

## 3. Exact fibre-torsion sequence

Let M_P=A/delta(A), a C[P]-module. For f=P-c the following elementary exact
sequence holds without any finite-generation assumption:

    0 -> ker(delta)/f ker(delta)
      -> ker(delta_bar : A/(f)->A/(f))
      -> M_P[f] -> 0.                              (7)

The final map is explicit:

    [G] modulo f -> [delta G/f] in M_P.            (8)

If delta G is divisible by f, the quotient is polynomial. Changing the lift
by fH changes the image by delta H. Every f-torsion class [F] has fF=delta G,
so (8) is onto. Its kernel consists precisely of G=fH+K with delta K=0,
which proves (7), including injectivity of the first arrow.

If P has no critical points and ker(delta)=C[P], its smooth fibre P=c is a
disjoint union of n_c smooth irreducible curves. A nonzero derivation on the
function field of one such curve has constant field C; hence
ker(delta_bar)=C^(n_c). The image of ker(delta) is the diagonal C, so

    M_P[P-c] is canonically C^(n_c)/C,
    dim_C M_P[P-c]=n_c-1.                          (9)

For Keller components ker(delta)=C[P] follows from the usual polynomial
common-generator lemma: a polynomial invariant K shares a polynomial generator
T with P; writing P=p(T), any nonlinear p has a derivative root, producing a
critical point of P. Thus p is linear. This invokes only the common-generator
lemma already reconstructed in controller checkpoint 11, not JC2.

Equation (9) describes the first torsion layer, NOT its exponent. The D1
family in section 5 has one-dimensional first layer but arbitrarily long
higher torsion. No semisimplicity or finite module coherence follows.

## 4. Integral fibres give constructive rational-to-polynomial descent

### Theorem

Assume P-c is irreducible (and hence prime) for EVERY c in C. If F is polynomial
and R is rational with delta R=F, then there exist Q in A and rho in C(T) with

    R=Q+rho(P),  delta Q=F.                         (10)

In particular

    delta(C(x,y)) intersection A = delta(A),
    M_P -> M_P tensor_(C[P]) C(P) is injective.     (11)

This removes the rational-to-native primitive obstruction under the stated
all-integral-fibres hypothesis. It proves neither existence of a rational
primitive nor generic degree one.

### Proof: remove a polynomial denominator

First suppose fF=delta G with G polynomial and f=P-c. On the integral curve
f=0 the induced derivation is nonzero. Otherwise both P_x and P_y vanish at
its generic point, forcing a repeated factor in P-c. Its function-field
constants are C, so G mod f is a scalar a. Write G=a+fG_1. Then

    F=delta G_1.                                   (12)

Factoring a nonzero b(P) into its linear factors and repeating (12) proves
C[P]-saturation of delta(A), hence the second assertion in (11). The procedure
is finite: degree b decreases by one at each step.

### Proof: every rational pole is vertical

Suppose R has pole order k>0 at an irreducible polynomial h. If h does not
divide delta h, differentiating its leading h-adic term gives a nonzero pole
of order k+1 in delta R. This contradicts F in A. Thus h divides delta h.
The induced derivation on the function field of h=0 is nonzero unless h
annihilates both P_x and P_y. In that exceptional case P is constant there
and h occurs multiply in a fibre, again contradicting the hypothesis.
Since delta P=0, P is constant on h=0. Thus h divides P-c for some c, and
irreducibility makes h associated to P-c. All denominator factors therefore
lie in C[P], so R=G/b(P).

Now delta G=b(P)F. Choose a factor f=P-c of b. As above G=a+fG_1, hence

    R=G_1/(b/f)+a/b(P),  delta G_1=(b/f)F.          (13)

The last summand is a rational function of P. Iterating (13) yields (10),
with strict termination measured by degree b. This is an actual polynomial
division procedure; no normality shortcut or finite-jet assumption is used.
The executable `descend_vertical_primitive` verifies the input identity and
each scalar remainder, handles repeated denominator factors, and refuses the
D1 control instead of silently assuming integral fibres. It is also checked on
the noncoordinate pencil P=x^2+y^3 with R=y+1/(P-1)^2, recovering the polynomial
primitive y for F=2x. No submersion or Keller assumption is used in (10).

### Relation to updated main

Main's Kaliman reduction makes all-integral fibres a legitimate hypothesis
on an appropriately transformed Keller pair. It does NOT establish that the
same representative is also degree-minimal RNS. Source automorphisms and
(P,Q)->(aP+b,dQ+h(P)) preserve the all-integral-fibre property; a general target
change or exchange need not be assumed to do so at an unresolved input.
Therefore this theorem is available immediately on the Kaliman lane, but is
not a proved Kaliman-to-RNS compatibility bridge.

Prior-art context: Bonnet, *Relative exactness modulo a polynomial map and
algebraic (C^p,+)-actions*, Bull. SMF 131 (2003), 373--398,
DOI 10.24033/bsmf.2447, Proposition 1.2 and Theorem 1.5; primary text arXiv:
math/0602223, printed p.2, was read and rendered. It explicitly credits
Gavrilov for connected/reduced-fibre relative exactness and Bonnet--Dimca for
torsion analysis. M_P and Bonnet's differential-form quotient are NOT silently
identified as C[P]-modules. The native proof (7)--(13) stands independently;
no novelty claim is made. The new citation is recorded here for canonical
main-bibliography integration by the main controller.

## 5. Two discriminating exact calibrations

### 5.1 Steep branch with zero unweighted but nonzero weighted residue

P=x^4 y^6+x-y; x=tau^5 X(tau^9), y=tau^-4, where

    X(z)^4+zX(z)-1=0, X(0)=1.

The unweighted residue is zero. Direct scaling gives

    Lambda(P^7)=-4 [z^3] integral_0^X (u^4-1+zu)^7 du.

Replacing X by 1 changes the integral only in order >=8. Therefore

    Lambda(P^7)=-4 binom(7,3) integral_0^1 u^3(u^4-1)^4 du
               =-7.                               (14)

For EVERY native monomial x^i y^j, put k=(4(j+1)-5(i+1))/9. Its residue is zero
unless k is a nonnegative integer. Otherwise, with n=i+1,

    Lambda(x^i y^j)=-4/n * a_(n,k),
    a_(n,0)=1,
    a_(n,k)=(-1)^k n/(n+k) binom((n+k)/4,k), k>0.  (15)

This is Lagrange inversion with Z=zX and Z=z(1-Z)^(1/4), not a finite extrapolation.
It gives an exact, complete coefficient-dependent oracle. Equation (2) turns
(14) into an unrestricted-mate certificate. This is a calibration input,
not a new numerically surviving RNS family or a counterexample search result.

### 5.2 The original D1 torsion ladder, now detected natively

For e>=1 let P_e=x+x^(e+1)y. On the component 1+x^e y=0 at
x=tau,y=-tau^-e,

    Lambda(P_e^(e-1))
       = e integral_0^1 v^(e-1)(1-v^e)^(e-1)dv
       =1/e !=0.                                  (16)

On the other hand the literal polynomial

    q_e=((1+x^e y)^e-1)/e

satisfies delta_(P_e) q_e=P_e^e. Consequently

    Ann_(C[P_e])([1])=(P_e^e).                     (17)

Indeed (16) proves [P_e^(e-1)]!=0, while q_e proves [P_e^e]=0; the annihilator
is an ideal of the PID C[P_e] whose generator divides P_e^e, so it is exactly
(P_e^e). This is a native proof of the previously recorded D1 annihilator,
not a claim of a new family. It shows precisely why the integral-fibre
hypothesis in section 4 eliminates this kind of torsion.

The preregistered expression had an extra x^e denominator in q_e. Its first
replay failed at e=1. The expression above is the corrected polynomial,
independently derived from P_e^e/(e*x^e)=(1+x^e y)^e/e. The failure is retained
in 00-prediction.md, not relabeled as a passing computation.

## 6. Faber compression and the exact high-channel obligation

Use the actual legal linear source map x=X+Y,y=Y on an RNS pair. The monic
Y-degree of P_hat is D=r(u+v), NOT rv. Let g=u+v and E=sg.
All original support restrictions are transported by

    x^i y^j -> sum_(h=0)^i binom(i,h) X^h Y^(i+j-h).

Put S=P_hat^(1/D), Phi_m=(S^m)_+, and D_g=Phi_g. The existing Faber theorem
is briefly reconstructed to make the adapter complete: the negative tail
S^m-Phi_m is O(Y^-1), so deg_Y J(P_hat,Phi_m)<=D-2 for every m. In the unique
triangular expansion Q_hat=sum a_m(X)Phi_m, a nonzero highest a_m' would make
-P_Y sum a_m'Phi_m have Y-degree >=D-1, while every other term has degree
<=D-2. The constant Jacobian therefore forces all a_m to be scalars c_m.

There is an EXACT equivalent of the proposed Y-degree remainder gap:

    deg_Y(Q_hat-beta D_g^s)<=E-g
       iff c_m=0 for every E-g<m<E,                 (18)

where c_E=beta. Indeed S^g-D_g=O(Y^-1), whence

    deg_Y(Phi_E-D_g^s)<=E-g-1.                     (19)

Thus every coefficient in the forbidden band is exactly a scalar high Faber
channel; no unspecified denominator remains in this obligation. Equations
(18)--(19) are not a proof that these channels vanish.

The coefficient recursion requires division by r. Characteristic zero alone
in an arbitrary coefficient ring is not enough: over Z, P=Y^2+Y would need the
nonintegral root coefficient 1/2. The valid coefficient ring here is C[X], so
this qualification repairs the broad checkpoint-14 wording without changing
its complex application.

They are also NOT total-degree bounds. The actual Keller pair

    H=x+y^2, P=H^3+y, Q=H, J(P,Q)=-1

has square approximate root D_3=y^3+(3/2)xy, and

    P-D_3^2=(3/4)x^2 y^2+x^3+y.

Its Y-degree is 2<3 but total degree is 4>6-3. Thus a total-degree inequality
requires its own native argument even after the monic frame is corrected.

The software implements Phi_m for arbitrary input monic P and expands Q
triangularly without prematurely assuming scalar coefficients. On calibration
(14), the transported rank is 10 and the RNS mate degree is 15: all 16 Faber
columns pass the weighted annihilator, independently of the 70 full native
rectangle columns. This checks coordinate/basis transport, not a degree-bound
replacement or an arbitrary-RNS exclusion.

## 7. Residues are not complete: an exact boundary, not a stopping rule

P=x^2+y^3 has every fibre irreducible. Every normalized fibre has one place at
infinity (for c!=0 it is the smooth cubic with unique infinity point; for c=0
use x=it^3,y=t^2). Polynomial one-forms have no finite poles on the normalization,
so their sole possible residue vanishes. ALL the weighted place-residue
functionals above vanish on every polynomial F. Nevertheless delta F vanishes
at (0,0), so [1]!=0 in M_P. This example has an affine critical point and is
NOT a Keller survivor. It refutes only the unrestricted completeness of the
residue-only certificate family, even under integral fibres.

The next generic witness may therefore require a nonzero compact-cycle
period/relative de Rham class, not an invented higher local residue. On the
Kaliman lane section 4 removes fibre torsion but not that class. On the RNS
lane all original fibre components must still be retained. No finite module
coherence, universal moment bound or arbitrary-block transport is asserted.

## 8. Exact remaining producer and acceptance boundary

At fixed monic RNS input P_hat, a polynomial Keller mate of total degree E has
scalar Faber vector c=(c_0,...,c_E), with transported native support constraints
and the complete equation

    sum_(m=0)^E c_m J(P_hat,Phi_m)=kappa.           (20)

The weighted native functionals give exact left annihilators of (20). A
nonzero value on 1 is an immediate contradiction. Missing is a universal
producer of a nonzero witness (residue or full relative de Rham/gluing class)
for every remaining RNS input, OR an exact finite solution and independently
verified noninvertibility. The Kaliman hypothesis cannot be inserted into
(20) without its compatibility proof.

There is no claim of exhaustive terminal success. The new reusable
mathematical output is the explicit native moment transport, the exact
fibre-torsion/denominator-descent theorem and the scalar high-channel adapter.
The evidence labels remain AUTHOR-PROOF / EXACT-COMPUTATION. All four inverse
identities are tested only on the stated automorphism control, not on arbitrary
input. The terminal verdict is OPEN.
