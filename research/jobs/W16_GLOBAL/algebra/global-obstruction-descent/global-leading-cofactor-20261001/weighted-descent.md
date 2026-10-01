# A polynomial degree decrease for the one-line leading case

Controller candidate, 1 October 2026. Independent full review pending.
Base: 7fc49a03edc4e4929e04de5c09b5a60d519581a3.
Owner/consumer: W16_GLOBAL/algebra/global-obstruction-descent, U3.

## Exact reduction and residual

For a Keller pair P,Q, choose a generic affine source frame with
n=deg_x P=deg P, m=deg_x Q=deg Q, and form its exact Euler field
E=X_H+lambda x partial_x as in result.md. If deg H<=2, that packet
constructs an inverse. Suppose deg H>=3 and H_top has one linear factor.

Then either the pair has a polynomial inverse, or an actual polynomial
source shear strictly lowers BOTH total output degrees. Thus a Keller
counterexample of minimum deg P+deg Q cannot have this one-line type.
By result.md, its common primitive ordinary leading form must instead
have exactly two distinct lines with unequal multiplicities.

This does not exclude that two-line case. A shear can change the next
ordinary leading type; no iteration confined to one-line pairs is assumed.

## Weighted cofactor equation retains every lower term

Give x,y coprime positive integer weights u,v and put L=u+v.
Suppose d_w=deg_w H>L. Write H_top,w=h^s with primitive factor
multiplicities and D=deg_w h. The homogeneous-kernel proof of result.md
works with the weighted Euler field u*x*partial_x+v*y*partial_y:
X_h G=0 for rational homogeneous G of weight M implies G=c*h^(M/D),
with D dividing M, including negative M.

For a polynomial eigenfunction F of cofactor rho, 0<rho/lambda<1,
its weighted top is c*h^a. Use the same exact formal root K=H^(1/s).
For R=F-sum(c_b K^b), the forcing E R=rho F-E sum(c_b K^b) has
weight at most N=aD. Subtract kernel tops down to M0=N-(d_w-L).
The weight-N row gives a rational U of weight L, poles only on h, with

    s X_h U=rho h-lambda a xh_x.

Set T=U-lambda*a*v*xy/(sL). Weighted Euler gives

    X_h T=C h, C=(rho-lambda*a*D/L)/s.              (1)

## Weighted poles cannot occur

An irreducible weighted factor is x, y, or f=x^v-c*y^u, c!=0.
At a generic smooth point of f=0, X_f is a nonzero multiple alpha
of the weighted Euler field tangent to that curve. Write h=f^m g,
T=f^(-k)t with k>0 and g,t units along f. The first bracket term is

    X_h T=f^(m-k-1)(m*g*X_f t+k*t*X_f g+O(f)).

Here t,g have weights L+k*deg_w f and D-m*deg_w f. Its coefficient
on f is alpha*g*t*(mL+kD), nonzero. Its order m-k-1 is less than
the order m of the right side of (1). Thus T has no pole and is a
polynomial of weight L. This includes coordinate-axis factors.

If u,v>=2, coprimality makes xy the only monomial of weight L.
For nonzero T its trace-zero diagonal Hamiltonian field makes h a
monomial: weighted degree and its eigenvalue determine each exponent.
If T=0, (1) gives rho/lambda=aD/L. Any nonmonomial h has a binomial
factor of weight uv, so D>=uv>L, contradicting the cofactor interval.
Therefore a nonmonomial Newton face cannot have both normal entries>=2.

## Normalize the one-line case and select the actual edge

Use an SL2 linear source map to make the single factor x. Its total
degrees stay n,m and its leading outputs become constant multiples of
x^n,x^m; both are still monic in x after constant output rescaling.
The conjugated lambda*x*partial_x differs from that expression in the
new coordinates by a trace-zero linear field. Absorb its quadratic
Hamiltonian into H; it does not change H_top=x^d, d>=3.

If H has no y-term, W=H_x is separated and the reviewed separated-W
inverse theorem applies. Otherwise select the compact Newton edge
adjacent to (d,0). Every other support point (i,j) with j>0 has i+j<d.
Its primitive positive normal (u,v) therefore has v/u=(d-i)/j>1.
The edge is nonmonomial, so the previous exclusion forces u=1,v=k>=2.
All terms of H have weight at most d for these weights.

If d<=k+1, the Hamiltonian has form A(x)+Bxy+Cy, so
W=A'(x)+By is separated and again has the reviewed polynomial inverse.
Assume d>k+1. Equation (1) makes T=A0*xy+B0*x^(k+1).

If A0!=0, set c=-B0/A0. In coordinates z=y-c*x^k,
X_T=A0*(x*partial_x-z*partial_z). Fixed weighted degree and its
eigenvalue force h=x^p*z^q. The x-axis endpoint and nonmonomial edge
force c!=0,q>0. If A0=0,B0!=0, X_T is a nonzero multiple of
x^k*partial_y, nilpotent on a finite weighted polynomial space; its
eigenpolynomials lie in C[x], contradicting the nonmonomial edge.

If T=0, rho/lambda=aD/(k+1)<1. Nonmonomial h has D>=k, so a=1,D=k,
and h is a multiple of y-c*x^k. The corresponding eigenfunction F
has only x-polynomials below weight k, hence F=alpha*y+g(x), alpha!=0.
This is an actual coordinate. Its Jacobian mate, in (x,F) coordinates,
is beta*x+phi(F), beta!=0, giving an explicit triangular inverse and
all four transported compositions.

## The nonzero-T branch strictly lowers total degrees

Write D=p+kq. The weighted tops of P,Q are constant multiples of
h^a,h^b. Since h contains x^D, their weighted degrees contain x^(aD),
x^(bD). The old x-degrees are n,m, and each output contains x^n,x^m.
Thus aD=n,bD=m, not merely inequalities.

The source isomorphism phi(x,y)=(x,y+c*x^k) has inverse
(x,y-c*x^k). It changes the weighted tops to x^(ap)y^(aq) and
x^(bp)y^(bq), whose ordinary degrees are strictly smaller than n,m.
Every lower term remains of smaller weight under phi; because k>=2,
its ordinary degree is smaller too. Hence

    deg(P composed with phi)<n, deg(Q composed with phi)<m.

The Jacobian remains kappa. Conjugating the complete field gives

    H_new=H composed with phi+lambda*k*c*x^(k+1)/(k+1).

That correction has weight k+1<d. Cofactors stay unchanged during this
identity; they are not silently recomputed from the new degrees. For
the next independent step a new source Euler field may be constructed.
Polynomial inverses and noninvertibility transport through phi exactly.

The positive integer deg P+deg Q strictly decreases in this branch.
Therefore a minimum-degree counterexample lies in the two-unequal-line
ordinary-leading residual. That residual, U3 and unrestricted JC2 remain open.
