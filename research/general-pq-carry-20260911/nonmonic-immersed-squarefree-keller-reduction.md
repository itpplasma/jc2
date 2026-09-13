# Keller reduction for an immersed squarefree cubic source

13 September 2026. PROVED HERE at the stated scope; independently audited.
Original unrestricted JC2 remains OPEN. The claim below excludes the
immersed-boundary subfamily; common derivative zeros (cusps) remain outside it.

The established source inputs are in `active-gap-two-finite-source-model.md`,
`horizontal-cubic-double-root-exclusion.md`, `horizontal-corner-comparison.md`
and sections 4-4.1 of `logarithmic-root-trace-primitive-elimination.md`.
No proper-factor hypothesis over C(R) is imported.

## Packet and exact theorem

TERMINAL CLAIM: original unrestricted JC2, with all four polynomial inverse
identities. This bounded theorem constructs a strictly smaller genuine
polynomial Keller counterexample from an actual squarefree cubic source pair
whose critical boundary parametrization is immersed.

ESTABLISHED INPUTS: actual P,Q in C[x,y], J_xy(P,Q)=kappa != 0; degrees in x
p,q with q>p>=2; rectangles (p,3p),(q,3q), ordinary degrees 4p,4q. The actual
source root is R=x*C(y)-c*y+d0, C=y^3+A*y+B squarefree and c!=0. Both
components are regular at infinity on the generic R fibre. Write

    P=sum A_j(y)*x^j, a=A_p^(1/p), a_+=C,
    H=tau*C-y/2, H'-(a'/a)*H=1.

Here tau!=0, H is cubic with three simple roots rho_i, every A_p root is an
H root, and lambda_i=ord_(rho_i)(A_p)/p are nonnegative rational numbers,
possibly zero, satisfying

    1/H'(rho_i)=1-lambda_i,  lambda_i!=1,  sum lambda_i=3.

The horizontal leading Q coefficient is gamma*a^q, gamma in C*, and the
minimal Kummer degree h divides p,q. The original source exactness theorem,
with x and y interchanged, proves that

    xi(y)=-A_(p-1)(y)/(p*A_p(y))

has zero residue at every finite pole. The actual root coefficients give
xi=c/y^2+O(y^-3) at infinity.

Set r=xy^3-cy and w=1/y. Actual source regularity gives

    F(r,w)=P(c*w^2+r*w^3,1/w),
    G(r,w)=Q(c*w^2+r*w^3,1/w) in C[r,w],
    J_rw(F,G)=-kappa*w.

Indeed R=(1+A*w^2+B*w^3)*r+c*A*w+c*B*w^2+d0 is regular at w=0.
The proved integrality over C[x,R] excludes a pole of either transform
there; each transform was already a finite Laurent polynomial in r,w.
Their next r coefficients also give xi=c*w^2+O(w^3) directly, because
[r^(p-1)]F=p*[r^p]F*(c/w-xi/w^3) is regular and [r^p]F=1+O(w).

ADDITIONAL HYPOTHESIS (the family restriction):

    gcd(dF(r,0)/dr,dG(r,0)/dr)=1 in C[r].

CONCLUSION: there is b in C such that P,Q are polynomials in the two
original rational functions

    r'=xy^3-cy-b/y,  v=1/y^2.

Their induced polynomial pair Pbar,Qbar in C[r',v] satisfies

    J_(r',v)(Pbar,Qbar)=-kappa/2,
    deg Pbar<=floor(5p/2), deg Qbar<=floor(5q/2).

It is not a polynomial automorphism. Hence this is a genuine Keller degree
reduction, and a globally degree-sum-minimal counterexample cannot satisfy
the additional immersion hypothesis.

FALSIFIERS / NONCLAIMS: no p-th power of the nonconstant r-leading
coefficient is assumed; no auxiliary Kummer point is identified with an
original plane point; no full finite trace is used; no monic restriction
is silently imposed on F,G; no original centroid pole or zero lambda_i is
discarded. The final pair must descend to the original field and be
polynomial, with degree and noninvertibility verified separately.

## 1. Monic normalization on an explicitly separate coefficient curve

Let k=C(y,a). Its cyclic group mu_h fixes C(y) and sends a to zeta*a.
Introduce an independent linear source coordinate over k and a function
on the coefficient curve:

    S=a(y)*(x-xi(y)),  Z=H(y)/a(y).

The scalar equation gives Z_y=1/a, so J_xy(S,Z)=1. This calculation takes
place on the coefficient extension; it does not assert S,Z belong to the
original plane field. The original polynomials have finite expressions

    P=sum_(j=0)^p f_j*S^j, Q=sum_(j=0)^q g_j*S^j,
    f_j,g_j in k,
    f_p=1, f_(p-1)=0, g_q=gamma.

Consequently J_(S,Z)(P,Q)=kappa. Comparing its highest S coefficient
also gives d g_(q-1)/dZ=0, hence g_(q-1) is a complex constant.

At the chosen point y=infinity, a=y^3+O(y), xi=c/y^2+O(y^-3), and
S=r+constant+O(w). The coefficients f_j,g_j are regular there, by actual
regularity in (r,w) and this affine-in-r change with unit leading factor.
Furthermore Z=tau-w^2/2+O(w^3). Choose a formal parameter t with
t^2=Z-tau. Its linear term in w is nonzero. Thus

    P,Q in C[S][[t]], J_(S,t)(P,Q)=2*kappa*t.

The boundary parametrization in S differs from (F(r,0),G(r,0)) by a
translation, so its two derivatives remain coprime.

## 2. Complete parity, then an actual coefficient subfield

Every positive t row of P has S degree at most p-2; every positive t row
of Q has S degree at most q-2. If n is the first odd row with a nonzero
coefficient in either component, the coefficient of t^(n-1) in the full
Jacobian equation is

    n*(P0'*Q_n-P_n*Q0')=0.

There are no contributions from other rows: to obtain this even power,
one row must be odd, and all earlier odd rows vanish. Coprimality implies
P_n=L*P0' and Q_n=L*Q0' for L in C[S]. The degree bound on P_n forces
L=0. This contradiction proves that EVERY odd row vanishes. No finite
cutoff or deletion of later tails is used.

Let K be the subfield of k generated over C by Z and every f_j,g_j.
All its elements have even valuation in t at this coefficient-curve point,
because the generators belong to C((t^2)). Since Z-tau=t^2 belongs to K,
its valuation group there is exactly 2Z, whereas that of k is Z.
Thus the ramification index of k/K at this place is 2 and [k:K]>=2.
The extension is finite because K contains the nonconstant Z.

This is the point where local parity produces a global FIELD statement;
it is not an assertion that the local reflection is a rational deck map.

The field K is mu_h-stable. Indeed the coefficient of S^j transforms by
zeta^(-j), and Z transforms by zeta^(-1). Since Z!=0, the action on K is
faithful. Put K0=K^mu_h=K intersect C(y). Artin's finite-group theorem gives
[K:K0]=h. Comparing towers with [k:C(y)]=h gives

    [C(y):K0]=[k:K]>=2.

By rational Luroth, K0=C(z(y)) for a rational z of degree at least two.
Now introduce the ORIGINAL rational source function

    T=S*Z=H(y)*(x-xi(y)) in C(x,y).

For each j, f_j/Z^j and g_j/Z^j are mu_h-invariant elements of K, hence
belong to K0. Therefore

    P,Q in C(z)[T].

This is honest coefficient descent to an original rational source field.
The coefficient Kummer extension has disappeared from this conclusion.

## 3. The produced rational factor has logarithmic cubic geometry

Since T_x=H(y), the original determinant gives

    J_(T,y)(P,Q)=kappa/H(y).

More explicitly J_(T,z)(P,Q)=kappa/(H*z') belongs to
C(y) intersect C(T,z)=C(z): differentiation in the independent T
variable proves the intersection assertion. Thus the differential
eta=J_(T,z)(P,Q) dz is an ordinary rational differential on the z-line
over C. Its pullback is omega=kappa*dy/H(y), which has three simple
poles at the H roots, one simple zero at y=infinity, and no others.

For any point with ramification index e, orders satisfy

    ord omega+1=e*(ord eta+1).

Every point outside the H roots and infinity is unramified. All poles of
eta are simple, and their complete inverse images are the three H roots.
If eta has k0 poles and D=deg z>=2, the ramification above them is k0*D-3.
The possible contribution at infinity is delta in {0,1}. Riemann-Hurwitz
gives (k0-2)*D=1-delta. Hence delta=1 and k0=2. Infinity has index 2.

The two pole values are constant complex numbers, being images of constant
H roots. Normalize z by a constant Mobius map to put them at 0,infinity.
Then eta has just two simple poles, so eta=gamma0 dz/z; comparing its
pullback with omega makes gamma0 a nonzero complex constant. Consequently

    z'/z=nu/H, nu in C*,
    ord_(rho_i) z=nu*(1-lambda_i).

These nonzero orders are integers. Since each 1-lambda_i is nonzero
rational, nu is nonzero rational. Replace z by 1/z if necessary, so nu>0.
The zeros of z are EXACTLY the H roots with lambda_i<1. At these roots
M_i=ord A_p=p*lambda_i<p. There are one or two such zeros, with all
multiplicities retained; lambda_i=0 is included.

The Laurent coefficient assertion needed next is also global. Substituting
x=xi+T/H into the original polynomials gives coefficients rational in y,
with finite poles only at H roots. At y=infinity T is an affine unit change
of r to first order, so those coefficients are regular there. Since they
are in C(z), their only possible poles on the z-line are 0,infinity. Thus

    P,Q in C[T,z,z^(-1)], J_(T,z)(P,Q)=kappa/(nu*z).

## 4. Remove every centroid pole at every zero of z

This is a source pole-budget argument, not a full trace calculation.
It is essential that BOTH original polynomials descend in section 3;
otherwise the base polynomial whose root clusters are compared would not
be defined over C(z).

We allow finite translations T_new=T+B(z), with B a polynomial in z^-1
having no constant term. They preserve the Laurent polynomial ring and
the determinant kappa/(nu*z). The current variable always has the form

    T=H(y)*(x-xi_current(y)).

Initially xi_current=xi. It has zero finite residues. Adding c*z^-a,
a>=1, to T changes xi_current by -c*z^-a/H. Its differential is exact:

    (z^-a/H)dy = (1/nu)*z^(-a-1) dz
               = d(-z^-a/(nu*a)).

Thus zero residues are preserved. These translations introduce no new
poles away from the zeros of z: at a pole of z of index d>=1, z^-a/H has
order a*d-1>=0; at infinity it is O(y^-3).

Fix a generic value P=s. At any finite rho_i, no original x root of
P(x,y)=s has positive valuation: that would give s=P(0,rho_i), impossible
for generic s. The product-of-roots formula therefore gives the EXACT
total pole budget

    sum_(j=1)^p max(0,-ord_(rho_i) x_j)=M_i.

This holds with Puiseux valuations and all multiplicities. At a zero of z,
the right side is strictly less than p.

Suppose xi_current has a pole at such a zero rho, with order n. Zero
residue excludes n=1, so n>=2. Let e=ord_rho z>0. Since

    T_j=H*x_j-H*xi_current,

every root T_j which does not share the leading pole term of
-H*xi_current forces x_j to have a pole of order at least n. There are
fewer than p/n<=p/2 such exceptions. Hence strictly more than p/2 of the
p roots share one leading term c*z^-alpha, alpha=(n-1)/e>0.

The root polynomial is defined over C(s)((z)). After adjoining algebraic
constants its root multiset is invariant under Puiseux monodromy in z.
If alpha were not an integer, monodromy would produce two distinct leading
terms, each supported by more than p/2 roots. This is impossible. Thus
alpha=a is an integer >=1, and c is a complex constant (the centroid and
H are independent of s). This is a unique majority leading cluster.

At EVERY other zero rho' of z, evaluate this same base root multiset.
Its majority has leading term c*z^-a and pole order e'*a. Unless
-H*xi_current has exactly the same leading term there, more than p/2
original x roots have pole order at least e'*a+1>=2. That would exceed
the budget M_i<p. Therefore the centroid has the same leading term at
EVERY zero of z.

Replace T by T-c*z^-a. This cancels that leading centroid pole at every
zero simultaneously and strictly decreases its pole order at each.
Repeat if a pole remains. The nonnegative integer sum of centroid pole
orders at the finitely many zeros strictly decreases, and zero residues
continue to rule out a remaining simple pole. The process terminates with
xi_current regular at EVERY zero of z.

## 5. Original polynomial descent forces the factor to be quadratic

At a zero rho of z, let u=y-rho and e=ord_rho z. With the now regular
centroid,

    T=H'(rho)*(x-xi_current(rho))*u+O(u^2),
    z=c_rho*u^e*(1+O(u)), c_rho!=0.

Expand P,Q in the finite Laurent polynomial ring C[T,z,z^-1]. A term
T^j*z^k has initial u-order j+e*k. Among terms of the same lowest order,
distinct j have distinct powers of x-xi_current(rho), so a negative
lowest order cannot cancel identically. Original polynomiality therefore
forces every term to have j+e*k>=0. Restriction to y=rho retains only
j+e*k=0, so both restrictions are polynomials in

    (x-xi_current(rho))^e.

If e>1, both original x derivatives vanish at the genuine affine point
(xi_current(rho),rho), contradicting J_xy(P,Q)=kappa. Hence every zero
of z is simple.

There are at most two zeros and deg z>=2. Consequently z has exactly two
simple zeros and degree two, with one double pole at the remaining H root.
Infinity is ramified. If its zeros are rho_1,rho_2 and pole rho_0, the
coefficient of y^-1 at infinity gives rho_1+rho_2=2*rho_0. Depression of H
gives rho_0+rho_1+rho_2=0, hence rho_0=0 and rho_2=-rho_1. Thus

    H=tau*y*(y^2-alpha^2), alpha!=0,
    C(z(y))=C(y^2).

The translations in section 4 were in C(z) and did not change C(T,z).
Using the ORIGINAL centroid xi again, P,Q are therefore fixed by the
original rational involution

    sigma(x,y)=(-x+xi(y)+xi(-y),-y)
              =(-x+2d(y),-y),
    d(y)=(xi(y)+xi(-y))/2.

This is the produced full-element symmetry, not merely a leading-symbol
or boundary symmetry.

## 6. Global pole control makes the conjugation an affine chart shear

The even rational function d has zero residues at finite poles, poles
only at 0,alpha,-alpha, and expansion d=c/y^2+O(y^-4) at infinity.
The two outer multiplicities are equal; write lambda_+=lambda_-=lambda.
They are zeros of z, so 0<=lambda<1. They cannot both be zero, since then
A_p=y^(3p) and its positive root C=y^3 is not squarefree. Thus

    0<lambda<1,  lambda_0=3-2lambda in (1,3).

Here is the pole bound that uses full invariance and original polynomiality.
At rho and -rho, pair the p roots of P(x,y)=s by sigma. Their paired values
sum to 2d(y). If d has a pole of order n, each pair has total pole order
at least n. Hence

    M_rho+M_(-rho)>=p*n.

At rho=0 the same argument counts the pole budget twice, giving
2*M_0>=p*n. It remains valid for Puiseux roots, since sigma permutes the
root multiset after y is replaced by -y.

At either nonzero possible pole this gives n<=2*lambda<2. A simple pole
is excluded by its zero residue. There are no such poles. At zero evenness
makes n=2m, and m<=lambda_0<3; hence m<=2. The expansion at infinity now
forces

    d(y)=c/y^2+b/y^4

for a constant b, allowing b=0.

## 7. The actual smaller polynomial Keller pair

Put

    r'=xy^3-d(y)*y^3=xy^3-cy-b/y=r-b*w,
    v=w^2=1/y^2.

In the original critical chart r=r'+b*w is an affine polynomial shear.
Thus the full transformed P,Q remain in C[r',w]. The produced involution
fixes r' and sends w to -w, so these full polynomials are even in w:

    P=Pbar(r',v), Q=Qbar(r',v), Pbar,Qbar in C[r',v].

Since J_xy(r',v)=-2, their determinant is -kappa/2, a nonzero constant.

For the degree bound, the inverse rational substitution is

    x=c*w^2+r'*w^3+b*w^4, y=1/w.

A source monomial x^i*y^j contributes a term r'^A*w^(2i-j+A+2K), where
A,K>=0 and A+K<=i. For an even nonnegative exponent 2B, its new ordinary
degree obeys

    A+B=i+(3/2)*A+K-j/2
        <=2i+A/2-j/2<=5i/2.

Cancellation creates no new support. Hence deg Pbar<=floor(5p/2) and
deg Qbar<=floor(5q/2), strictly below the original sum 4(p+q).

Finally a polynomial inverse of (Pbar,Qbar) would express v as a polynomial
in the original P,Q, making 1/y^2 belong to C[x,y]. This is impossible.
Thus the new pair is genuinely noninvertible, completing the claimed
Keller reduction under the immersion hypothesis.

## Scope and independent review

The coefficient Kummer curve was used to PRODUCE a proper original
coefficient field, not substituted for the original source. The pole
budget and every derivative contradiction occurred on original P=s and
at explicit original affine points. All zero lambda strata were retained.

The theorem does not address a common zero of F_r(r,0),G_r(r,0). Exactly
there the complete parity argument has a nonconstant common divisor and
does not produce K. The cusp family, triple-root/linear-H cases and the
unrestricted target are not claimed solved.

The complementary immersed triple-root case and the general monic cyclic
source theorem are in `immersed-source-cyclic-keller-reduction.md`.
Together the two results force a common derivative zero on the escaping
parametrization of every globally minimal actual gap-two cubic model.
They do not remove that zero by a generic target change.

The classical one-variable field input is QUOTED/CHECKED Luroth, applied
only to K0 inside C(y); see [Ollivier and Sadik, Theorem 2](https://arxiv.org/html/2201.11733v2).
The characteristic-zero ramification formula is QUOTED/CHECKED on the
smooth projective y- and z-lines; see [Stacks, section 53.12](https://stacks.math.columbia.edu/tag/0C1B).
No singular plane image is treated as a smooth curve for these arguments.

The independently reviewed candidate at base
`2f39f140feed49f0b3aec3dab5315b50f1dd47bd` has SHA256
`3d95dceadaaa95e533116bfecbed4cf77d8c6f593ddbc7fa5e09495d94383f48`.
The independent review has SHA256
`2d028c726bde86b5169fa2a057ba9aeb15ec4a0020c920cc080a21d4eab0ba52`.
It reconstructs every field, ramification, simultaneous-majority,
original-affine, global-pole, degree and inverse step. Integration makes
its source-attachment and T-independence explanations explicit.

Run `python check_nonmonic_immersed_reduction.py` from this directory.
Its exact controls distinguish local index from global degree, retain
zero multiplicities and fractional half-size clusters, verify the
coefficient characters and residue-preserving shifts, and test the
literal quotient and degree support. They are not a finite proof and
do not exhibit a JC2 counterexample. A separately written independent
checker, SHA256
`aa8a16b0b1d00b0f743a09d99a33c7ee4b0cf2e2a130595fa07aef4433f471f7`,
also checked simultaneous two-centre removal on a nonmonic original
polynomial and the necessary b/y^4 term, including coefficient-zero strata.
Those distinct controls are retained in the integrated checker; overlapping
parity, determinant and degree checks are not duplicated.
