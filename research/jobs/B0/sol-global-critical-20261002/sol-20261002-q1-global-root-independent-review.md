# Independent audit: q=1 all-root row and sharp multiplicity inequality

2 October 2026. VERDICT: PASS within the actual necessary-row scope.
This reviews another worker's packet, not the reviewer's cyclic-character
packet. No fullpair construction, nontrivial Keller example, or promotion.

## Frozen review input

Candidate: `sol-20261002-q1-global-root-continuation.md`, SHA-256
`3204bb67d37dc9d0b42d8f77c0a84dce754406ef394b2b838957669d831dc656`.
Independently observed base: `a85f42fba21617d29fa86724766b9cb65f26665a`.
Full staged-plus-unstaged `git diff --binary HEAD` at review-input freeze:
zero bytes, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Exact empty patch preserved at /tmp/jc2-q1-root-review-freeze.patch.
The untracked candidate hash above was measured before reading it.

Accepted source premise: actual polynomial Keller coefficients produce
B in C[x] with B'-(A'/gA)B=c, c=-kappa/(rg) nonzero, deg A=gp,
g>=3, p>=2. That finite source residue producer is an existing input.
The audited gain is classification and further restrictions on its row,
not an additional Jacobian or finite-source-support theorem.

FIRST BAD BRIDGE: none within these quantified conclusions.

## 1. Independent if-and-only-if reconstruction

Every root alpha of A must also be a root of B, since otherwise A'B/A
has a pole. Let m=ord_alpha A>0 and l=ord_alpha B>=1. If l>1, both
terms of the differential row vanish at alpha, contradicting c nonzero.
Therefore l=1 and

    (1-m/g)B'(alpha)=c.

Thus m=g is impossible. At a root of B outside A, the original equation
instead gives B'(alpha)=c, so this root is also simple. This accounts for
ALL roots of B, including m=0, and proves squarefreeness without a
preselected marked-root restriction.

A nonzero constant B would force A'/A to be a nonzero constant, impossible
at infinity. If b=deg B>1, the coefficient of x^(b-1) in the row is
(b-p)B_b; this forces b=p. If b=1, writing B=b_1(x-alpha) and comparing
A'/A=g(B'-c)/B gives A=a(x-alpha)^(gp), b_1=c/(1-p).

Conversely, take a squarefree degree-p B and require, at EVERY root alpha,

    m_alpha=g(1-c/B'(alpha)) in Z_>=0.

Define A=a product_alpha(x-alpha)^(m_alpha). The rational functions
A'/A and g(B'-c)/B have equal residues at every pole and both tend to
zero at infinity. They are therefore identical. In particular the row
holds. Moreover sum_alpha 1/B'(alpha)=0 for p>=2, by the x^(-1)
coefficient of the partial fractions for 1/B. Hence sum m_alpha=gp
automatically. The candidate's explicit sum condition is harmless and
redundant; no additional mathematical hypothesis is hidden in it.

## 2. Minimal cyclic field and all normalization points

Write h=gcd(g,m_1,...,m_l), n=g/h, A=D^h, deg D=np. On a selected
component w^n=zeta D, the extension degree is n: if its degree were M<n,
its cyclic group would fix w^M, forcing M m_i/g to be integral for all i,
contradicting the definition of h. Equivalently the local ramification
indices n/gcd(n,m_i/h) have least common multiple n. The original
equation w^g=A has h such components; it is not a degree-g field unless
h=1. The trivial case n=1 is retained.

For k_i=m_i/h and delta_i=gcd(n,k_i), there are delta_i branches over
alpha_i, with orders n/delta_i for x-alpha_i and k_i/delta_i for w.
All n points at infinity are unramified because deg D=np. There
w is asymptotic to a nonzero constant times x^p.

Set F=B/w. Differentiating the source row gives dF=c dx/w exactly.
At a root of A, B is simple, so ord(F)=(n-k_i)/delta_i and
ord(dx/w)=(n-k_i)/delta_i-1. The forbidden m_i=g prevents the zero
leading exponent that would invalidate the derivative calculation.
At an extra root of B, there are n unramified simple zeros of F.
Elsewhere in the finite plane dx/w is regular and nonzero. At EACH
infinity point F has a nonzero finite limit, dx/w has order p-2, and
F-F(infinity) has EXACT order p-1. No infinity point or local constant
has been removed using exactness or a character argument.

## 3. Independent rational-function proof of the excess bound

The rational function R0=B^n/D obeys

    R0'/R0=n c/B.

Its poles are exactly the roots with k_i>n, with orders k_i-n.
There is no pole at infinity. Its degree is consequently

    M=sum_(m_i>g)(m_i-g)/h.

Because deg B=p and deg D=np, R0(infinity) is finite nonzero. With
t=1/x, its logarithmic derivative is

    d log R0=-(n c/B_p)t^(p-2)(1+O(t))dt.

The leading coefficient is nonzero, so R0-R0(infinity) has order p-1.
This is the multiplicity of infinity in one fiber of the NONCONSTANT
rational map R0, and cannot exceed its degree M. Thus M>=p-1 for
every degree-p row solution. This argument does not use a genus bound,
an assumed cyclic character, or a hypothetical actual source cover.

If h=g, every positive m_i/g is an integer at least two. Since their
sum is p, M=p-l. The inequality gives l<=1, and positive deg A gives
l=1. Solving the remaining scalar equation yields ALL solutions

    A=a(x-alpha)^(gp),
    B=c/(1-p)(x-alpha)+C(x-alpha)^p.

This includes the degree-one branch C=0. The claimed proper-power
restriction and its homogeneous freedom are therefore exact.

## 4. Uniform controls, minimality, genus, and deliberate mutation

For EVERY g>=3,p>=2,1<=t<g, independently multiplying the displayed
logarithmic derivative by B0=x^p-x gives

    A=x^(g+(p-1)t)(x^(p-1)-1)^(g-t),
    B0'-(A'/gA)B0=(p-1)t/g.

Degree A is gp, and B0 has p distinct roots. Scaling B0 by
-kappa/[r(p-1)t] gives exactly the actual source constant. This
verifies the whole unbounded family as row controls, not as Keller pairs.

For t=1 the low-root multiplicity g-1 is coprime to g, so h=1 and
the minimal cyclic degree is g. Only the root at zero has multiplicity
above g, with excess p-1; hence M=p-1 and the inequality is sharp.
The complete ramification contributions are g-gcd(g,p-1) at zero,
(p-1)(g-1) at the other roots, and zero at all g infinity points.
The normalization genus thus satisfies

    2 Genus-2=-2g+g-gcd(g,p-1)+(p-1)(g-1)
             =(p-2)g-p+1-gcd(g,p-1).

This proves the candidate's exact formula and unbounded genus for fixed
g>=3 as p grows. At g=3,p=3 it gives genus one. At p=2 it gives
genus zero and reproduces the two-root control after an affine change.

For A=(x^2-1)^(2g), p=4, both multiplicities avoid g, but h=g and
M=2<3. A degree-p B is impossible by the proved global inequality;
a degree-one B is impossible by the proved monomial classification.
Thus the deliberate mutation is a genuine obstruction not detected by
the local condition m_i!=g alone.

## Scoped verdict and remaining fullpair bridge

The complete root classification, minimal carrier, excess inequality,
proper-power consequence, and uniform sharp controls PASS. They supply
an unbounded necessary-source narrowing through an already source-produced
row. None converts a compatible A,B into finite polynomial P,Q. The
nontrivial cyclic controls survive with unbounded genus and all infinity
constants retained. A further finite BOTH-output constraint remains the
missing producer; no q=1 fullpair exclusion or inverse claim is established.
