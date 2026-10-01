# Retained-line jets force both normal degrees to grow

1 October 2026. AUTHOR uniform source bound, independent review pending.
Let P,Q in S=C[x,y] have nonzero constant Jacobian. For q,e>=1, n=q+e,
beta in w*C[w], suppose the complete pullbacks under

    x=u^-q, y=u^n*(c-beta(1/u))

are A,B in T=C[u,c]. Then, after every polynomial target automorphism,

    deg_u A>=2n, deg_u B>=2n, max(deg_u A,deg_u B)>=3n.

This uses the actual source and arbitrary q,e,beta. It does not assert
an upper degree bound or prove JC2. It subsumes the preceding degree-n
bound and all affine/quadratic source exclusions, including exponent zero.

## Exact jets

Put w=1/u and use the retained source cover c=w^n*y+beta(w), x=w^q.
For every integer r>=1 the chain rule gives the full polynomial identity

    partial_y^r P(w^q,y)
       =w^(nr)*(partial_c^r A)(w^-1,w^n*y+beta(w)).

Since c is regular on w=0, every monomial on the right has retained
valuation at least nr-deg_u A. Thus if deg_u A<nr,

    partial_y^r P(0,y)=0.

Consequently deg_y P(0,y) <= floor(deg_u A/n), with the zero polynomial
treated as degree below zero. The identical assertion holds for Q.
Equivalently if the line restriction has degree r>=1, its complete chart
output has normal degree at least nr. This is an exact derivative identity
for every r, not a finite-jet substitute for a full Jacobian equation.

## The actual line cannot have a coordinate of degree at most one

If P(0,y) is affine with nonzero slope, the pair (P,Q) is injective on
the actual affine source line x=0. If P(0,y) is constant instead, the
Jacobian on that line gives P_x(0,y)*Q_y(0,y)=kappa; both polynomial
factors are nonzero constants, and Q(0,y) is affine with nonzero slope.
The restriction is injective in this case too.

Gwozdziewicz Theorem 1.1 implies that the original polynomial plane map
is an automorphism. It would put x in C[P,Q], hence u^-q in C[A,B]
subset C[u,c], impossible. Therefore both P(0,y) and Q(0,y) have degree
at least two. The jet inequality gives both normal degrees at least 2n.

If both line restrictions had degree exactly two, subtracting a constant
multiple of one output from the other cancels their leading quadratic
terms. This is a polynomial target automorphism, keeps the original
Jacobian and chart polynomiality, and leaves one line restriction of
degree at most one, the same contradiction. Thus at least one restriction
has degree at least three, yielding the 3n bound. All steps apply after
any polynomial target automorphism because these hypotheses and literal
C[P,Q] are preserved. No source coordinate change or curve replacement
is made; the line is exactly x=0 in the original frame.

## Complete monomial descent

Suppose the reviewed exact descent gives A=Abar(u^h,c), B=Bbar(u^h,c),
h|e. With U=u^h and descended exponent m=e/h-1>=0, the bound becomes

    deg_U Abar, deg_U Bbar >= ceil(2(q+e)/h)
                           =2(m+1)+ceil(2q/h) >=2m+3,
    max(deg_U Abar,deg_U Bbar) >= ceil(3(q+e)/h)
                              =3(m+1)+ceil(3q/h) >=3m+4.

This holds after every target automorphism. It keeps q, h, e and
e_chart=s*e_M distinct; h is the generic normal-parameter degree, not
the original field degree. Only u^q=1/x is guaranteed in the source
field. Source regularity is checked on the actual cover C[w,y].

Thus the entire affine/quadratic descended class is removed even for
m=0. The residual primitive outputs both have degree at least 2m+3 and
one at least 3m+4 (or the sharper q/h bounds). These lower bounds do not
construct a terminating reduction or an upper-degree producer; the
unrestricted high-degree same-source class remains the load-bearing gap.

Primary input checked locally: Gwozdziewicz, *Injectivity on one line*,
arXiv:alg-geom/9305008v1, Theorem 1.1 printed p.1, proof pp.1-2;
`literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf`, SHA256
`4cce6a7334640ea47036b1fb8c676e28da7946dbd15d0a48868b30d94c68585a`.
The characteristic-zero, polynomial-plane, constant-Jacobian and actual
line hypotheses are exhibited above. URL: https://arxiv.org/abs/alg-geom/9305008.
