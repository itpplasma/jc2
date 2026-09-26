# Higher-delay simple roots construct an actual q=1 missing-prime chart

26 September 2026. AUTHOR PROOF CANDIDATE; independent review required.
Initial source read: main@4d967f008699ed1548b17e5db8da5bc41682c136.
This extends the reviewed delay-one simple-root Newton/residue argument,
not its exclusion conclusion, to arbitrary integer ell>=2. No graph promotion.

Consumers: W16_SCOPE_ASSEMBLY, with the same-source output available to
W16_INTEGRALITY. The result supplies a constructive chart entrance under
an exact leading-source-root hypothesis. It does not prove that this
hypothesis occurs on every source or that delay decreases under coordinate
exchange. Complete P,Q, all endpoints and every other actual prime remain.

## 1. Exact local statement

Let P,Q in C[s,t], J(P,Q)=kappa!=0, and W=Q^h-lambda*P^k, where h,k>=2
are coprime. Fix ell>=2, m>=1, a in C and put

    x=s-a, z=1/t, L=hk-h-k,
    nu=mh, mu=mk, rho=mL+1,
    p=ell*nu, v=ell*mu, w=ell*rho,
    D=ell*(m*(h+k)-1)=hv-w>0.

Use the SAME actual finite polynomial arrays

    P=t^p A(x,z), Q=t^v B(x,z), W=t^w G(x,z),
    A(x,0)=alpha*x^nu+O(x^(nu+1)),
    B(x,0)=gamma*x^mu+O(x^(mu+1)),
    G(x,0)=eta*x^rho+O(x^(rho+1)),
    alpha*gamma*eta!=0, lambda=gamma^h/alpha^k.

Their full identities are

    B^h-lambda*A^k=z^D G,                                  (R)
    A_x*(wG-zG_z)-(pA-zA_z)*G_x
        =h*kappa*z^(ell-1)*B^(h-1).                       (E)

These follow by direct differentiation in the original source. No finite
prefix, membership ansatz or new independently selected polynomial is used.

**Conclusion.** There are b_1,...,b_(ell-1) such that the SAME P,Q extend
polynomially under the birational chart

    s=a-sum_(n=1)^(ell-1) b_n*z^n+Y*z^ell,  t=1/z.         (T)

Moreover b_1=0 and some b_n with n>=2 is nonzero. Thus ell=2 is impossible.
For ell>=3 this is an actual q_new=1, e_new=ell-1 missing-prime chart in the
finite normalization, with a complete affine boundary line. For ell=3,
b_2!=0 and a source affine change makes it the selected n_new=3,beta(w)=w
chart. This last statement does NOT imply delay one in the exchanged source
coordinates; the source degrees there must be recomputed.

## 2. Finite Newton elimination: at most ell-1 shifts

For all monomials x^j z^i with i>0 in A,B,G, take the maximum of
(nu-j)/i, (mu-j)/i or (rho-j)/i, respectively, together with zero. Denote
it by r. Finiteness of the actual arrays makes this a maximum.

If r>1/ell, use weights wt(x)=1,wt(z)=r. The minimum-weight forms F,V,H
have weights nu,mu,rho, contain their displayed leading x-monomials, and at
least one contains another monomial. The exact gaps are

    Dr+rho-hmu=D*(r-1/ell)>0,
    nu+rho-1=(h-1)mu.

Thus (R) gives V^h=lambda*F^k, while (E)'s forcing is strictly above its
possible left weight by (ell-1)r. Weighted Euler identities give

    (ell-1/r)*(rho*F_x*H-nu*F*H_x)=0.

The coefficient is nonzero. Hence F^rho/H^nu is independent of x and is
equal to alpha^rho/eta^nu by its leading x-terms. Unique factorization,
monicity in x, gcd(h,k)=1 and gcd(m,rho)=1 then give

    F=alpha*T0^nu, V=gamma*T0^mu, H=eta*T0^rho,
    T0=x+f(z), deg_x(T0)=1.

For clarity, first F/alpha=M^h,V/gamma=M^k with deg_x M=m. The other
relation gives M^rho=(H/eta)^m; taking powers introduces no root-of-unity
ambiguity because the polynomials are monic. Coprimality of m,rho gives
M=T0^m and H/eta=T0^rho.

Weighted homogeneity forces f=b*z^n with nr=1, b!=0. Consequently
n is an integer in {1,...,ell-1}. Replace x by x_new-b*z^n. The change
preserves both full identities exactly: all extra z-derivative terms in
(E) cancel. It is homogeneous at the current weight and removes the entire
lowest face. Higher-weight terms remain higher-weight, including all local
unit terms. Thus the new maximum is STRICTLY smaller than r.

Every still-excessive maximum must again be 1/n with 1<=n<ell. There are
only ell-1 such values, and each can occur at most once. After at most
ell-1 shifts their sum is sum b_n*z^n and the complete supports satisfy

    ell*j+i >= ell*nu for A,
    ell*j+i >= ell*mu for B,
    ell*j+i >= ell*rho for G.                            (S)

This is a finite-termination proof, not a degree cutoff on P,Q. Polynomial
array degrees in z may grow under the shifts; their finiteness and (S), not
the original endpoint degree caps after substitution, are what is used.

## 3. Polynomial extension, nonconstant boundary, and the residue

Substitute x_new=Y*z^ell in (S) and divide by z^p,z^v,z^w. This proves
Ptilde,Qtilde,Wtilde in C[Y,z] under (T). The boundary polynomials have
EXACT degrees

    deg_Y Ptilde(Y,0)=nu,
    deg_Y Qtilde(Y,0)=mu,
    deg_Y Wtilde(Y,0)=rho.

Indeed the coefficient of Y^nu in the first is alpha, inherited from
x_new^nu z^0; every term with a higher Y degree has positive z order.
The other two follow identically. In particular, the boundary is not
contracted to a target point. The full power identity survives there too.

The coordinate Jacobian is

    ds wedge dt=-z^(ell-2) dY wedge dz,
    J_(Y,z)(Ptilde,Qtilde)=-kappa*z^(ell-2).              (J)

The polynomial one-form theta=P dQ-kappa*s dt is closed and therefore
has a polynomial primitive K in the original plane (integrate one component
and then the remaining one-variable term). Restrict its pullback to Y=0.
The output contribution is polynomial in z and dK is the derivative of a
finite Laurent polynomial. Both have zero residue. But

    s dt=-a*z^(-2)dz+sum b_n*z^(n-2)dz

has residue b_1. Hence b_1=0. If every b_n were zero, both P(a,1/z) and
Q(a,1/z) would be simultaneously polynomial in z and z^(-1), hence constant;
J(P,Q) would vanish on the source line s=a. Therefore some b_n with n>=2
is nonzero. This proves the ell=2 contradiction without a separate chart
admission theorem.

For ell>2 the remaining b_n are NOT eliminated by this residue. Claiming
that all shifts vanish would be an invalid higher-delay extrapolation.

## 4. Why this is an actual missing prime, not just a local surrogate

Let R=C[P,Q], L=C(s,t), and Abar be the integral closure of R in L.
The original plane is an open subset of Ynorm=Spec(Abar), and Abar is finite
over R, as in docs/proof.md. Since R is contained in the normal chart ring
C[Y,z], every element of Abar belongs to C[Y,z]. Thus (T) factors through
Ynorm in the SAME function field.

The chart map to Ynorm is birational and quasi-finite. On z!=0 this follows
from the original Keller source. On z=0, the boundary polynomial Ptilde(Y,0)
is nonconstant and has finite fibres. Every full fibre is therefore finite.
The separated quasi-finite birational map into normal Ynorm is an open
immersion by Zariski's Main Theorem and normality, exactly as in the source
open-embedding argument of docs/proof.md.

In addition, C[Y] is finite over C[Ptilde(Y,0)], so the boundary map to
Ynorm is finite. Its image is consequently a closed irreducible curve.
It lies outside the original plane because t=1/z has a pole at its generic
point. Thus it is an actual missing prime M, and the entire line z=0 maps
isomorphically onto M; no unexamined point of this line was omitted.
At its generic point the tangential map is separable and nonconstant.
Equation (J) therefore gives normal ramification e_new=ell-1. The original
source coordinate t has pole order one, so q_new=1.

The standard inputs here are the original finite-normalization/open-embedding
proof and the quasi-finite form of Zariski's Main Theorem. Primary references
checked in this pass: Stacks tags 00U5 and 082K. Their use is after the actual
finite-fibre and same-function-field maps above have been constructed.

## 5. Source-Euler entrance and the ell=3 selected-chart adapter

For a general exact source compression, let

    deg_t P=dh, deg_t Q=dk,
    lc_t P=alpha*r(s)^h, lc_t Q=gamma*r(s)^k,
    deg_t W=d*(hk-h-k)+ell<dhk, ell>=2.

The complete power identity gives deg_t U=ell-1 for the source Euler field,
with nonzero leading coefficient A(s) proportional to lc_t(W)/r^L.
The leading eigenfunction equation gives

    ell*A*r'=d*A'*r, hence r^ell=C*A^d.

If A has a simple root a, then ell divides d. With m=d/ell, the exact
orders of the three leading arrays are mh,mk,mL+1 and their degrees are
ell times these orders. This proves the entrance to Section 1 in the
ORIGINAL source field. It applies independently of the q of a pre-existing
W16 chart; the cover variable is never substituted for a source coordinate.

In the new source coordinates X=t, Y0=s-a, the constructed transition is

    u=1/X,
    chi=X^ell*Y0+beta_new(X),
    beta_new(X)=sum_(n=2)^(ell-1) b_n*X^(ell-n).

For ell=3, beta_new=b_2*X with b_2!=0. Put Y'=Y0/b_2 and chi'=chi/b_2.
Then chi'=X^3*Y'+X, exactly the selected q=1,n=3,beta=X chart. The inverse
source change is (s,t)=(a+b_2*Y',X), so its constant Jacobian and its action
on the unchanged P,Q are explicit.

The partial degrees in Y' are generally NOT the old degrees in t.
Recompute d,h,k, the common leading form and the residual degree before
applying a selected-delta-one theorem. There is no claimed strict descent
in delay, no termination of iterated chart changes, and no universal
simple-root selector. The new output is an exact chart and actual prime,
not an unrestricted proof by changing names.

## 6. Falsifiers, checker and handoff

check_source_slope_barrier.py checks the full identity transport, arbitrary-
ell weighted Euler formula, chart Jacobian exponent, source residue sign,
and complete zero-J controls. For every ell the latter use

    H=(s-a)t^ell+sum b_n*t^(ell-n),
    P=H^2+1, Q=H^3+(3/2)H,
    W=-(3/4)H^2-1.

They have exactly the stated leading orders, degrees and chart extension,
but J=0. They are not noninvertible Keller witnesses. A nonzero b_1 there
shows why the nonzero source Jacobian is indispensable for the residue step.
Finite tests calibrate the identities; they do not prove the termination or
actual-prime arguments.

Independent review should challenge the decreasing set of slopes 1/n,
local-unit transport, nonconstant boundary degree, normalizer open immersion,
and the distinction between chart entrance and delay descent. If the geometric
transfer fails, retain the explicitly constructed polynomial extension and
its nonconstant boundary as a conditional algebraic result.

For existing q=2/q=3 full-array owners: first compute the actual original-source
ell. The source-delay-one-slope-barrier.md result addresses ell=2. At ell>=3,
a SIMPLE root of the leading source Euler coefficient triggers this new chart
construction. Repeated-root slopes and the absence of any such root remain
separate unresolved cases; no higher-delay system is excluded by this file.
