# A source-wide lower bound on every chart output degree

1 October 2026. AUTHOR theorem, fresh independent review pending.
Use the original polynomial source S=C[x,y] and P,Q in S with
J_(x,y)(P,Q)=kappa nonzero. For arbitrary integers q,e>=1, n=q+e, and
beta in w*C[w], suppose both complete pullbacks

    A=P(u^-q,u^n*(c-beta(1/u))),
    B=Q(u^-q,u^n*(c-beta(1/u)))

belong to T=C[u,c]. Then

    deg_u A>=q+e,  deg_u B>=q+e.

The same bounds hold after every polynomial target automorphism. Degrees
of coefficients, beta and the other output are unrestricted. This is a
source lower bound, not a statement about arbitrary power-Jacobian pairs.

## Proof

Set w=1/u. On the actual retained source cover, x=w^q and
c=w^n*y+beta(w), so c has nonnegative w valuation (indeed positive).
The exact chain rule in the original complementary source coordinate is

    P_y(w^q,y)=w^n*A_c(w^-1,w^n*y+beta(w)).

If D=deg_u A<n, each monomial of A_c has retained valuation at least -D:
its coefficient is polynomial in c and hence has nonnegative valuation.
Thus P_y(w^q,y) is divisible by w^(n-D), a positive power. Evaluation
at w=0 gives P_y(0,y)=0, so P(0,y) is constant.

On the actual source line x=0, the original Jacobian becomes

    P_x(0,y)*Q_y(0,y)=kappa.

Both factors are polynomials in y, so both are nonzero constants. Thus
Q(0,y) is affine with nonzero slope, and (P,Q) is injective on this
actual affine source line. Gwozdziewicz, Theorem 1.1, makes (P,Q) a
polynomial automorphism. Therefore x belongs to C[P,Q]. Its chart image
u^-q would belong to C[A,B] subset C[u,c], which is impossible. Hence
D>=n. Interchanging outputs gives the second bound. Applying a polynomial
target automorphism preserves original Kellerness, complete chart
polynomiality and literal C[P,Q], so the same argument applies again.

Primary theorem checked from the local PDF first: Janusz Gwozdziewicz,
*Injectivity on one line*, arXiv:alg-geom/9305008v1 (19 May 1993), Theorem
1.1 printed p.1 and proof pp.1-2. It assumes an algebraically closed field
of characteristic zero, a polynomial plane map with nonzero constant
Jacobian, and injectivity on one actual affine line; all hold here.
File: `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf`;
SHA256 `4cce6a7334640ea47036b1fb8c676e28da7946dbd15d0a48868b30d94c68585a`.
Primary URL: https://arxiv.org/abs/alg-geom/9305008.

## Exact monomial descent

If a lawful complete descent gives A=Abar(u^h,c), B=Bbar(u^h,c), h|e,
then h*deg_U Abar=deg_u A, and similarly for B. Consequently

    deg_U Abar, deg_U Bbar >= ceil((q+e)/h)
                            =e/h+ceil(q/h).

For the descended Jacobian exponent m=e/h-1 this is at least m+2.
For every m>=1 it excludes an affine or quadratic output, even after
target automorphisms. This includes odd and even m and all h,q,e,beta;
it needs no discriminant calculation or bound on the second output.
For m=0 the exact bound is 1+ceil(q/h), still with the full same-source
map retained. The cover parameter u is not declared an original source
element: only u^q=1/x lies in the source field.

## Quantifier gain and remaining input

The complete affine/quadratic source exclusion is now uniform in parity
and in parameter descent. More generally every admitted output has the
displayed degree lower bound; the output degree cannot be held fixed
while e/h grows. The graph's unrestricted target remains open: no theorem
reduces every source to an output below this bound. A proposed upper-degree
producer must preserve the original chart map and all target automorphisms;
abstract power-Jacobian pairs in the counterfamily do not have this premise.
