# m=3: a uniform collapsed endgame and author proofs of the (3,4) and (3,5) exclusions

14 September 2026. **AUTHOR PROOF, pending independent mathematical review.**
Base: `chris@346ddefdde8552e91e1eab9a2a103d274eaa80d5`.

Results:
1. Under r-collapse and the recorded descended root shape, the d=4 system at
   m=3 is empty for EVERY n>3 coprime to 3, not just n=4.
2. For n=4 a two-digit principal-pole argument and a finite list of weighted
   face cuts prove r-collapse from the full 57-parameter form, using the
   existing nonzero-scalar consequence W(0)!=0.
3. For n=5 a second two-digit lemma proves the same collapse WITHOUT that
   n=4-only scalar input. Thus the full (3,4) AND (3,5) chart systems have
   complete author-proof exclusions, subject to independent review.

This is not a proof of r-collapse for n>=7, general m, B>20, or JC2. The
upstream exhaustive parameterization and W(0) implication are identified
below; the new principal-pole lemma is the principal review target.

## Working packet and hypotheses

TARGET: replace the unresolved 84-equation (3,4) elimination by a proof and
separate what works for all n from what is specific to n=4.
INPUT: the audited high-row normal form and the literal d=4 descent/support
conditions; the full m=3 parameterization in `chart-system-m3-reduction.md`.
PREDICTION: the first proper remainder can vanish while a double pole survives;
after r-collapse, finite moments force a rational pole contradiction.
FALSIFIER: a retained lower mode canceling that principal pole, an omitted
zero stratum, or an admissible polynomial solution of the final two equations.

Normalize c=lambda=1 by the recorded invertible diagonal changes. Shift
w_old=w+r. The Jacobian is -kappa(r+w), not -kappa*w. The complete root form is

    A=-r w^3+(a r-1)w^2+(b r^2+d r+a)w+e r^3+f r^2+g r+h,
    B=r W(r)w^2+(r Y(r)-(a r-1)W(r))w+U(r),
    C=r Z(r)w^2+(r X(r)-(a r-1)Z(r))w+V(r),
    F=A^3+A B+C,
    deg(W,Y,U,Z,X,V)<=(4,5,7,8,9,11).

The 57 coefficients and all their zero strata are retained. For n=4, after
a lawful constant translation of F and removal of polynomials in F,

    G=[F^(4/3)]_+ + lambda_2 [F^(2/3)]_+.

The projections are in w at infinity. The translation removing lambda_1 A
is stated in the upstream note, P3; it changes only the constant part of C.

## 1. The W(0)!=0 input does not discard a branch

The scalar-row identity in `chart-system-m3-reduction.md`, P11, is used only
for n=4. Write N_i=[w^(6-i)]A^2 T for the full retained tail. With all letters
on the right evaluated at r=0, define

    E=18UZ+18VW+2W^3+18aWZ+27lambda_2 Z.

The numerator equations give E=0, nu_1=-N_4(0),
kappa=3N_7(0)+N_4(0)W, and the exact identity is

    81 kappa = W[W^2(4U+2aW+3lambda_2)-18Z^2]+(2U+4aW)E.

Consequently W(0)!=0. The identity holds before assuming individual factors
nonzero; it is not saturation by an arbitrary coefficient. This input is
independently reconstructible by the finite binomial coefficient recipe
recorded in the companion scalar checker. Its necessity is a proved part
of the upstream reduction, not an assumption justified by generic rank.

## 2. A two-digit principal-pole lemma for n=4

Give r,w positive integer weights a_w,b_w. Suppose A has weight
D=a_w+3b_w and leading form M(v) under r=s^a_w, w=s^b_w v, with M a
squarefree cubic. Let B have weight L>0 and leading polynomial B_*(v),
deg B_*<3, and let C have weight K and leading C_*(v), deg C_*<3 (C=0 is
allowed, in which case ignore its terms). Assume L<2D and K<3D. Put

    q_0=max(3L-2D,2K-2D)>0.

If 3D+q_0-a_w-b_w exceeds the prescribed Jacobian weight, the displayed
high-row solution cannot satisfy that Jacobian, for any lambda_2.

Proof. The first nonpolynomial terms of F^(4/3) are

    (4/9) BC/A -(4/81) B^3/A^2 +(2/9) C^2/A^2,

of weights L+K-D, 3L-2D, and 2K-2D. All later terms lie below q_0:
the four minimal omitted types have weights 2L+K-3D, L+2K-4D,
4L-4D, 3K-5D; the strict inequalities follow from L<2D, K<3D.
Every further type adds one of the positive deficits 2D-L, 3D-K.
The lower fractional mode has tail weight at most max(K-D,2L-2D)<q_0.

If BC/A has greater weight, its proper coefficients above q_0 must first
vanish. The first nonzero proper coefficient R(v) at such a weight q>0
would have leading Jacobian proportional to

    M^2(D M R'-q M'R).

Its vanishing would give R=c M^(q/D), impossible for a nonzero proper
rational function. Crucially, divide by the COMPLETE A before extracting
the next weight: after the earlier numerator layers vanish, the first
remaining coefficient of the proper remainder of BC/A has at most a
simple pole. Expanding a moving denominator before this division would
not justify this claim.

At weight q_0 the terms B^3/A^2 and C^2/A^2 supply a double pole. If their
weights are unequal, its sole leading numerator cannot vanish at every
root of M. If they tie, 3L=2K and L+K-D>q_0; the preceding simple-pole
condition gives B_* C_*=0 at each root. Double-pole cancellation requires
9 C_*^2-2 B_*^3=0 there. These imply both values are zero: with E=bc and
H=9c^2-2b^3, the exact identities are

    b^4=(9cE-bH)/2,       c^4=(c^2H+2bE^2)/9.

A nonzero polynomial of degree below three cannot vanish at all three
roots. Finally the operator D M d/dv-q_0 M' multiplies the highest
principal part at a pole of order two by -(2D+q_0)M', which is nonzero.
A simple pole cannot cancel it. Multiplication by M^2 makes this a
nonzero polynomial Jacobian coefficient of excessive weight. Contradiction.

This argument includes complementary zero sets of the two digits and all
lambda_2 values. It is an argument about finitely many weighted layers.

## 3. Finite weighted cuts give A linear in r, then deg_r F=3

At a supporting weight with F weight 3D and G weight 4D, the top
Jacobian must vanish. Thus their angular polynomials satisfy K^3=cH^4,
so H is a cube. If M is a monic-normalized cubic and H-M^3 has degree at
most five, the cube root is M: two distinct cubic cubes differ in degree
at least six. If H=M^3+M B_*+C_* with both digits of degree below three,
this further forces B_*=C_*=0.

Use the following weights in the stated order. An index means a coefficient
of r of the indicated digit polynomial. The checker constructs EVERY face
from the full 57-parameter form before making each substitution.

| weights | forced coefficients |
|---|---|
| (9,8), (8,7), (7,6), (6,5), (5,4), (9,7) | V11, X9, Z8, U7, Y5, V10 |
| (4,3), (7,5), (3,2) | W4=X8=0; Z7=0; U6=V9=0 |

If e!=0, at (3,2) the root face is e-v^3, squarefree. Now L<18, K<27.
Since W(0)!=0, L>=3+2*2=7, so q_0>=3>0. Section 2 excludes e!=0.

| weights | forced coefficients |
|---|---|
| (8,5), (5,3), (7,4), (9,5), (2,1) | X7, Y4, Z6, V8; W3=U5=X6=0 |

If b!=0, at (2,1) the root face is bv-v^3, squarefree; L<10, K<15,
L>=4. Section 2 excludes b!=0.

| weights | forced coefficients |
|---|---|
| (9,4), (7,3), (5,2), (8,3), (3,1) | V7, Z5, Y3, X5; U4=V6=0 |

If f!=0, at (3,1) the root face is f-v^3, squarefree; L<12, K<18,
L>=5. Section 2 excludes f!=0. All three zero branches have been retained.
We obtain A=rM(w)+N(w), with

    M=-w^3+a w^2+d w+g,       N=-w^2+a w+h.

The remaining F has r-degree at most five and fixed vertex (3,9). If a
term of r-degree four or five survived, the first exposed upper Newton edge
from (3,9) toward it would have an endpoint of r-degree four or five.
The high-row formula gives the 3:4 degree ratio on that edge; its face is
a cube, whose vertices have both coordinates divisible by three. Impossible.
Thus deg_r F=3. The highest-r Jacobian equation and total-degree bound give
deg_r G=4 and F_3=M_tilde^3. Since deg_w(F_3-M^3)<=5, M_tilde=M.
Also F_2=3M^2N+E_2 with deg_w E_2<=5.

This proves r-collapse for (3,4) without assuming the 27 recorded zero
substitutions or finishing the saved 84-equation Groebner computation.


## 3b. The n=5 pole lemma closes the same collapse without W(0)!=0

Use the complete n=5 high-row form, retaining every lower mode. A target
translation removes P_2 at the price of changing the retained P_1 coefficient,
so the relevant combination is P_5+lambda_4 P_4+lambda_1 P_1 modulo C[F].
The first negative terms of the highest mode are

    (5/9) C^2/A -(5/81) B^3/A -(5/27) B^2 C/A^2.              (N5)

For a squarefree cubic face of A of weight D, let L,K be the weights of B,C.
Both constants give F in C[A] and J=0. Otherwise max(L,K)>0; a zero digit
is omitted. As before L<2D, K<3D. If 3L!=2K, the highest proper simple-pole
term in (N5) is unique. Its weight is max(3L,2K)-D>-D, and its numerator
cannot vanish at all three roots. Lower modes have strictly smaller weight.
Its Jacobian has weight 2D+max(3L,2K)-a_w-b_w, exceeding the source at each
of the three listed weights. Thus only the tied case 3L=2K, L>0, needs work.

In that case the first proper coefficient forces 9 C_*^2-B_*^3=0 at
each root. The next potentially decisive double pole is B^2 C/A^2 at
weight q=7L/2-2D. All other non-simple terms of the highest and lower
modes have smaller weight. Combine EVERY simple-denominator term before
exact division by A. In the actual descended shape a nonconstant B has
L>=a_w; at the three weights (3,2),(2,1),(3,1), 5a_w>6b_w, hence q>-D.
All proper coefficients above q therefore vanish by the same angular
operator: its only proper-rational simple-pole kernel has weight -D,
strictly below this window. No resonant constant is deleted.

At weight q the double-pole numerator forces B_*^2 C_*=0 at every root,
since the multiplier 2D+q=7L/2 is nonzero. Together with the first condition
this forces both values zero. Explicitly, with E=b^2 c and H=9c^2-b^3,

    b^7=9E^2-b^4H,
    c^6=(b^2 E^2+H(9c^4+c^2 b^3))/81.

Again degree below three makes this impossible for a nonzero leading digit.
The decisive Jacobian weight is D+7L/2-a_w-b_w=2b_w+7L/2, greater than
the source. This proves the needed squarefree-face exclusion even on W(0)=0.

All ordinary cube-face cuts of section 3 are independent of n because
3 and n are coprime. Apply the n=5 lemma instead of the n=4 lemma at the
three nonzero e,b,f branches; the same cuts then give A linear in r,
deg_r F=3, and the same N and M. The uniform endgame below excludes n=5.
This is a full (3,5) author proof, not an extrapolation of its saved equations.

## 4. What r-collapse implies uniformly at m=3

For ANY n>3 coprime to 3, assume r-collapse in the actual descended chart.
The top r equation gives F_3=M^3 and deg_r G=n. The positive-w cube root
A has r-degree at most one: in its finite expansion each normalized
F-row has r-degree at most zero, so every root coefficient has degree
at most one. Thus A=rM+N with the same recorded N, and the previous
F_2=3M^2N+E_2 bound holds.

The all-m finite moment theorem forces M=-(w-alpha)^3. Put v=w-alpha,
T=F_2/(3M^2), and complete the cubic over C(v):

    s=Mr+T,     F=s^3+b(v)s+c(v),
    b=R-3T^2,  c=F_0-TR+2T^3,   R=F_1/M.

Here R has a pole of order at most three at v=0 and no other finite pole;
F_0 is polynomial. The polynomial part of T at infinity is
-v^2+alpha*v+H. For the complete high-row combination, let tau_1,tau_2 be
the first two negative s-coefficients. The full equations give

    tau_1'=kappa/(3v^6),
    tau_2'=-(kappa/3)(T/v^6+(v+alpha)/v^3).                    (7)

In particular tau_1 has pole order EXACTLY five.

### Finite no-gap lemma

For a monic polynomial f of degree d and gcd(d,n)=1, if the first d-1
negative coefficients of f^(n/d) vanish, then f is a d-th power of a
linear polynomial. Indeed let p=[f^(n/d)]_+. The polynomial
W=d f p'-n f'p is also of negative degree, since the tail starts at
z^-d. Hence W=0, p^d=f^n, and the multiplicities force the claim. For a
depressed cubic the conclusion is f=z^3. This lemma is applied below
ONLY to the leading local cubic of the highest mode; strict pole orders
separate every lower mode.

### Pole cases, uniform in n

If T has pole order k>=2, then b,c have leading orders 2k,3k, with local
cubic f(z)=(z-t)^2(z+2t), t!=0. The highest mode contributes to tau_i at
order k(n+i); all lower modes have strictly smaller bounds. These orders
exceed the bounds 5 and k+5 from (7). Both leading coefficients must vanish,
so the no-gap lemma makes f a cube, contradiction.

If T is regular, either b,c are regular (impossible for tau_1) or b has
pole order l in {1,2,3} and c has order at most l. A monomial in the i-th
tail of mode j satisfies 2a+3b=j+i. For odd n the unique largest pole in
tau_1 is the nonzero pure b^(n+1)/2 term, of order l(n+1)/2; all lower
modes have strictly smaller order. Equality to five would require n=9,
l=1, contrary to gcd(3,n)=1. For even n, tau_1 has order at most ln/2;
if it can reach five, tau_2 has a unique pure b^(n+2)/2 pole of order
l(n+2)/2>5, contrary to (7). Thus T has a simple pole.

If R had pole order three, b,c would have orders three,four. For odd n
the unique pure-b pole of tau_1 exceeds five; for even n the unique
pure-b pole of tau_2 exceeds six. Hence R has order at most two.
Therefore b,c have pole bounds two,three. Their leading coefficients
b_2,c_3 cannot both vanish: polynomiality of
F_0=c+Tb+T^3 gives c_3+t b_2+t^3=0 with t!=0.

For n>=5 the highest mode's first two leading local tail orders n+1,n+2
exceed the bounds 5,6 in (7). Lower modes have strictly smaller bounds.
The no-gap lemma applied to z^3+b_2 z+c_3 therefore forces b_2=c_3=0,
contradiction. This covers ALL n>=5 coprime to three, with every lower
constant retained. Only n=4 needs the following equality-order endgame.

## 5. The n=4 equality-order endgame

Retain lambda_1,lambda_2 until a constant translation absorbs lambda_1.
Put beta=3lambda_2/2, U=b+beta, V=c. The two exact invariants are

    I_1=4bc/3+lambda_1 b+2lambda_2 c,
    I_2=4b^3/27+lambda_2 b^2/3-2c^2/3-lambda_1 c,
    J_(s,v)(F,G)=-I_1' s+I_2'.

The source identity implies

    UV=A_0-3kappa/(20v^5),
    I_2'=kappa(T/v^6+(v+alpha)/v^3).

The pole argument of section 4 also holds for n=4. Consequently
T=-v^2+alpha v+H+t/v, t!=0. Both invariants are bounded at infinity;
if U or V grew there, its cube or square in I_2 would grow while the
other decayed by the product identity. Hence in z=1/v,

    U=u_2 z^2+u_1 z+u_0,   V=v_3 z^3+v_2 z^2+v_1 z+v_0,
    u_2 v_3=-3kappa/20 !=0.

If A_0=0, U,V are monomials and I_2 has no z coefficient, contradicting
its primitive's coefficient -kappa. If A_0!=0, u_1!=0: otherwise the z^4
and z^2 product equations force v_2=v_0=0. Both constant-product strata
are thus treated without discarding a factor.

Polynomiality of F_0=V+T(U-beta)+T^3 gives

    v_3+t u_2+t^3=0,
    v_2+H u_2+t u_1+3H t^2=0.

Let X=u_2/t^2; then v_3=-t^3(1+X) and the z^4 product equation gives
v_2=u_1 t(1+X)/X. The z^6 and z^5 coefficients of the integrated I_2
identity give, after the displayed polynomiality equations,

    E(X)=(X+3)(2X^2-3)=0,
    u_1 P(X)=0,  P=X^4+6X^2+18X+9.

No division by X+3 is used. Since u_1!=0, both E and P vanish, but

    (-89X^3/1350+107X^2/1350-X/2-259/450) E
      +(89X^2/675+32X/135-209/450) P = 1.

This is the final contradiction. All divisions were by nonzero rational
constants or quantities proved nonzero; all other strata were retained.

## 6. Verification, scope, and the next dependency

The standalone checker `check_m3n4_weighted_certificate.py` verifies all
listed weighted faces from the FULL parameterization, support bounds, the
principal-pole identities, finite no-gap examples with a separate Groebner
oracle, every rational endgame identity, and the final Bezout certificate.
The scalar W(0) input is also reconstructed by the independent finite
binomial extraction in `check_m3n4_scalar_input.py` (it uses only the finite
coefficient engine from `check_finite_moment_coordinates.py`).

No external result is needed for the new local algebra. Upstream scope is
`uniform-chart-reduction-and-n5-witness.md` (audited high-row normal form),
`chart-system-m3-reduction.md` (full parameterization and scalar input), and
`finite-moment-coordinates-all-m.md` (the all-m moment identity).

The result is an author proof, not an independent review or a Lean proof.
H2 now has: complete author-proof (3,4) and (3,5) exclusions; a uniform
endgame for all (3,n) CONDITIONAL on r-collapse; and the exact remaining
requirement of r-collapse for n>=7 and for larger m. No claim of B>20 or JC2 follows
from this checkpoint alone.
