# Marked ramification forced by a (2,3) Darboux pair

16 September 2026. AUTHOR-PROOF; independent review pending. This is an
unbounded necessary-condition theorem, not unrestricted JC2 or exclusion
of every Danielewski producer.

## Inputs and scope

Refreshed main: 9da00616268507be84b6c548bdf1ef222c43dde5. U2 is unchanged
at 041f533d5d13027f2395a35e04ce250125de9e8d. The new boundary-cokernel
head is 22d4f70d076d5e85e0618c957a982adfb118cffd; the Pluecker/Newton head
is 7574fda5ad0636b89e988bd2ee53bc2959aa42d2. The latter's note 04 provides
the polynomial-coefficient formal-square-root mechanism reconstructed
below. The former's notes 05 and 08 provide new polynomial Poisson lifts
and all-Hamiltonian primitive descent.

## 1. The theorem

Let T in C[w] be square-free of degree v>=2. Define

    B_T=C[q,w,r]/(q^2 r-T(w)),
    {q,w}=q^2, {q,r}=T'(w), {w,r}=2qr,
    wt(q,w,r)=(1,0,-2).

Suppose F,G in B_T have nonzero constant bracket and maximal weights 2,3.
The leading equation allows constant rescaling to

    F_2=q^2 R(w)^2, G_3=q^3 R(w)^3, R!=0.

R is allowed to be constant. After further legal affine target changes,
there is a polynomial D and a nonzero rescaled bracket kappa such that

    D'=-4 kappa R,
    gcd(R,T)=1,
    D(sigma) in {+1,-1} at every root sigma of T R.           (1)

In particular every root of T is an UNRAMIFIED preimage of these two
values. Put N=deg D=deg R+1, and let s count the distinct roots of R,
with s=0 when R is constant. Then

    v <= N+1-s = 2 + sum_alpha(ord_alpha R-1).              (2)

The sum is over the distinct roots of R. There is no degree bound on
R, coefficient polynomials, or the finite negative tails of F,G.
For v>=3, R is neither constant nor square-free. For the newly constructed
surfaces T=w(w^d+c^d), d>=2,c!=0, its excess root multiplicity is at least
d-1. No normalization of arbitrary Keller pairs to this sector is claimed.

## 2. Literal surface and plane chart

In C[q,q^-1,w], an element sum q^j H_j(w) belongs to B_T exactly when

    T^ceil(k/2) divides H_-k for every k>=1.                (3)

This follows from r=T/q^2 by reducing monomials. The bracket is
q^2(F_q G_w-F_w G_q). The surface is smooth, and the bracket nondegenerate:
at q=0, T'(w)!=0; at q!=0 use coordinates q,w.

For any root a of T there is a LITERAL polynomial plane chart

    q=X, w=a+X^2 Y, r=T(a+X^2Y)/X^2.                       (4)

The quotient is polynomial since T(a)=0. Its three Jacobians are q^2,
T'(w),2qr. Thus an actual surface Darboux pair pulls back to a plane
Keller pair. The chart need not be surjective and is not called a source
automorphism.

## 3. Leading-square saturation, all repeated roots retained

Write F=q^2R^2+q A_1+H with maxwt(H)<=0. Suppose R does not divide A_1.
Choose alpha with ell=ord_alpha R>h=ord_alpha A_1; write R=(w-alpha)^ell U
and A_1=(w-alpha)^h V. Put t=1/q, e=2ell-h. The exact fibre equation is

    t^2(F-p)=R^2+t A_1+t^2(H-p)=0.

Substituting t=tau^e,w=alpha+tau Z and dividing by tau^(2ell) produces
initial polynomial

    Z^h(U(alpha)^2 Z^e+V(alpha)).

Its nonzero roots are simple. All other rows, including p, enter strictly
later; the parameter excess is 2(ell-h)>0. The implicit recursion divides
only by a nonzero constant, yielding Z(tau,p) in C[p][[tau]], convergent
for each fixed p. The mate equation on the actual fibre is

    dG=kappa dt/F_w,
    ord_tau(dG)=3e-2ell=4ell-3h>0.

An actual finite Laurent polynomial G has no negative Laurent term on
this branch. Its constant coefficient g_0(p) is polynomial in p.
Under (4), X=tau^-e tends to infinity and
Y=(alpha-a+tau Z)tau^(2e). The whole graph (p,g_0(p)) is in the ACTUAL
nonproper-value set of a polynomial plane Keller map. This closed graph
is an irreducible component, because the nonproper set is an algebraic
curve. Chau's no-affine-line-component theorem below gives a contradiction.
Hence R|A_1; write A_1=2RA.

At a root alpha of R of multiplicity ell use q=t^-ell,w=alpha+t z.
F is polynomial in t,z, with nonconstant initial polynomial

    U(alpha)^2 z^(2ell)+2U(alpha)A(alpha)z^ell+H_0(alpha).

The bracket equation becomes J_(t,z)(F,G)=-kappa ell t^ell. If G had a
pole t^-M g(z), M>0, the UNIQUE most negative determinant term would be
M F_z(0,z)g(z)t^(-M-1), nonzero. Thus G has no pole. Expanding q^kG_k(w)
yields t^(j-ell k)z^j; different (k,j) have different bidegrees, so negative
t-powers cannot cancel. Therefore R^k|G_k for every positive k.

If alpha were also a root of T, both F,G would have zero q-derivative at
the smooth point (q,r,w)=(0,0,alpha). Positive coefficients vanish by
R-divisibility; negative terms have an r-factor; weight-zero terms have
zero q-derivative since w_q=0 there. Their differentials in coordinates
q,r would be dependent, contradicting the bracket. Thus gcd(R,T)=1.

External theorem: Nguyen Van Chau, "Plane Jacobian conjecture for simple
polynomials", arXiv:0711.3894v1, Theorem 4, PDF p.3: a polynomial plane map
with an affine-line irreducible component of its nonproper set has a
critical point. The primary PDF and its theorem page were visually checked
in this run: https://arxiv.org/pdf/0711.3894 . The actual polynomial map
and actual closed graph above supply the hypotheses. No assumption that
P is simple or has rational generic fibre is imported.

## 4. Polynomial formal coefficients, not localization at R

Successive high bracket rows and G -> G-c_2 F give exact notation

    S=qR+A,
    F=S^2+C+sum_(j>=1) q^-j D_j,
    G=S^3+(3C/2+lambda)S+mu+3RD_1/2
                                  +sum_(j>=1)q^-j E_j.   (5)

lambda,mu are constants and (3) holds for D_j,E_j. Explicitly the integrated
rows are G_2=3R^2A+c_2R^2; after removing c_2F,
G_1=3RA^2+(3C/2+lambda)R and
G_0=A^3+(3C/2+lambda)A+3RD_1/2+mu.

Introduce H=sqrt(F) ONLY as a formal parameter. Solving S=H h(H^-1) gives

    h^2+C t^2+sum R^j D_j t^(j+2)/(h-A t)^j=1, h(0)=1.

The recursion divides by 2, never by R. Every coefficient is in C[w].
Write

    Ghat=H^3+lambda H+mu+g_1 H^-1+g_2 H^-2+g_3 H^-3+... .

The full bracket at fixed H implies

    partial_w Ghat=kappa R/((S-A)^2 F_S)
                 =(kappa R/2)H^-3+O(H^-4).

Hence g_1,g_2 are constants and g_3'=kappa R/2. At any root sigma of
T OR R all R^jD_j,R^jE_j vanish. Polynomial coefficients allow actual
specialization at R=0, giving, with c=C(sigma),

    Ghat(H,sigma)=sqrt(H^2-c)(H^2+c/2+lambda)+mu,
    g_1(sigma)=-(3c^2+4lambda c)/8,
    g_2(sigma)=0,
    g_3(sigma)=-(c^3+lambda c^2)/8.                        (6)

Every marked c is a root of 3c^2+4lambda c+8g_1=0. At a root a of T,
restrict the actual map to the COMPLETE line w=a,r=0. S=qR(a)+A(a) is
linear since R(a)!=0. Both tangential derivatives would vanish at S=0
if 3C(a)/2+lambda=0. The nonzero bracket forbids this. Thus the quadratic
has two distinct roots.

Translate F by 2lambda/3, then scale F,G by nonzero constants and S
accordingly, and translate G by -mu. These legal affine operations set
lambda=mu=0 and the two roots to +1,-1. Now

    g_1=-3/8, g_2=0, g_3(sigma)=-C(sigma)/8.

Defining D=-8g_3 proves (1), also for constant R.

## 5. Exact all-degree ramification count

At a root alpha of R of multiplicity m, D-D(alpha) has exact order m+1.
Since D(alpha)=+1 or -1, ord_alpha(D^2-1)=m+1. Every other root of
D^2-1 is simple. Consequently, with rad(R) the monic distinct-root product,

    L=(D^2-1)/(R rad(R))                                 (7)

is a nonzero square-free polynomial, coprime to R; T divides L. Its degree
is exactly 2N-((N-1)+s)=N+1-s. This proves (2). L lists ALL unramified
preimages of the two values; no marked point is merged with a critical one.

## 6. Square-free R forces the Chebyshev scalar stratum

If R is square-free, v=2 by (2). Write the roots of T as a,b. All simple
roots of D^2-1 are precisely a,b. Leading coefficient comparison gives

    D^2-1=(w-a)(w-b)(D')^2/N^2.                           (8)

Differentiate and cancel D'. With z=(2w-a-b)/(b-a),

    (z^2-1)D_zz+z D_z=N^2D.

Coefficient comparison gives one polynomial solution of degree N up to
scale; (8) fixes the scale to +/-1. Thus

    D(w)=+/-T_N((2w-a-b)/(b-a)).                          (9)

This includes N=1. It classifies the scalar invariant, NOT a Darboux pair.

## 7. Consequence for the new plane lifts

At 22d4f70d076d5e85e0618c957a982adfb118cffd the boundary branch's
08-all-hamiltonian-primitive-descent.md proves that EVERY plane polynomial
mate of phi^*F for its lift phi:A^2 -> {q^k r=w(w^d+c^d)} descends to the
surface. Its normalized-trace and codimension-one-saturation hypotheses
are explicit. For k=2 the present result therefore eliminates the
constant/square-free-R (2,3) sector even when a mate was originally sought
in the whole polynomial plane. No claim covers other maximal mate weights.

## 8. Sharp scalar controls and the exact remaining equation

Chebyshev D=T_N(2w-1), R=D' satisfies the scalar conditions for T=w(w-1),
with exactly two unramified marked points. For a different surface take

    D=2w^3(4-3w)-1, D'=24w^2(1-w).

Its simple preimages of +/-1 are the three roots of
(3w-4)(3w^2+2w+1), none critical. Thus equality in v=3 and excess=1 is
attainable for scalar data; counting alone cannot exclude all surfaces.

Even the most natural finite lift of the Chebyshev data fails. Put R=D',

    F=q^2R^2+D,
    G=q^3R^3+(3/2)DqR+(3/8)(D^2-1)/(qR).

The last term is a legitimate B_T term, but exact differentiation gives

    {F,G}=(3/8)(D^2-1),

not a constant. Top rows and marked values do not solve the lower rows.

In the auxiliary notation Atilde=qR+S0/2, F=Atilde^2+B,
G=Atilde^3+(3/2)Atilde B+Ctail, the unresolved full equation is

    {F,Ctail}-(3/2)B{Atilde,B}=kappa,

with FINITE negative tails, every T^ceil(k/2) divisibility, and all the
marked constraints above. No termination theorem and no reduction of
arbitrary plane Keller pairs to this sector has been established.

## 9. Evidence

verify_budget.py executes exact native-chart, formal-coefficient,
ramification-quotient, Chebyshev, branched-quartic and nonconstant-bracket
controls. This run passed 235 assertions under SymPy 1.14.0. The written
arguments above, not the finite range, establish the unbounded claims.
