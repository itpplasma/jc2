# q=1: complete root classification and a global multiplicity bound

2 October 2026. Exact necessary actual-source narrowing; fullpair exclusion
remains blocked. Fresh independent review and controller promotion required.
No finite scans, all-positive flow, character assumption, formal-expansion
reconstruction, shared-state edit, commit, push, host, cluster, or child used.

## Frozen source and inputs

Initial observed HEAD: `0834ff993c8a30b2fb00f1ac793e3b362bb98c1e`.
The controller changed HEAD while this task ran. Exact final input freeze:
HEAD `a85f42fba21617d29fa86724766b9cb65f26665a`; full staged plus unstaged
`git diff --binary HEAD` SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
No queue state was used as a mathematical premise. Tracked inputs read:

- docs/agent/mathematical-contract.md, SHA-256
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- research/jobs/B0/rns-polynomial-extension/coefficient-coupling/
  leading-edge-residue-20261001/result.md, SHA-256
  `0e8704f84501851d876f32a3ca4340647865282150ee9730f06eb6a759124dfb`.

No untracked file is a mathematical input. The uniform family below was
suggested by the controller and independently verified by polynomial
identities. All arguments use exact algebra over C; no literature theorem
is imported beyond elementary normalization of monomial branches and the
explicit degree/ramification computation given below.

For the actual q=1 RNS Keller pair, J(P,Q)=kappa!=0, d=rg,e=sg,
coprime 1<r<s, g>=3, p>=2, the complete top-y coefficients are

    P=A(x)^r y^d+lower y powers,
    Q=beta A(x)^s y^e+lower y powers,     deg A=gp.

Swapping x,y in the reviewed BOTH-output coefficient lemma gives a
polynomial B with the exact necessary row

    g A B'-A'B=-(kappa/r)A,
    B'-(A'/gA)B=c,                    c=-kappa/(rg)!=0.  (R)

This uses BOTH actual outputs and a finite source coefficient residue.
The extension w^g=A below is an AUXILIARY COEFFICIENT curve, not the
actual source field C(x,y), a Keller source, or a source covering.

## 1. Complete all-root classification of the row

THEOREM. For deg A=gp and p>=2, every polynomial solution of (R) satisfies:

(a) deg B is either 1 or p. If deg B=1, A=a(x-alpha)^(gp) for some
    a!=0, and B=c/(1-p)(x-alpha).
(b) If deg B=p, B is squarefree. At EVERY root alpha of B define

        m_alpha=g(1-c/B'(alpha)).

    These are nonnegative integers; m_alpha=g is impossible. The full
    polynomial is A=a product_(B(alpha)=0)(x-alpha)^(m_alpha), including
    m_alpha=0 for roots of B that are not roots of A. Moreover
    sum m_alpha=gp. Conversely these conditions on any squarefree B of
    degree p construct exactly a polynomial A satisfying (R).

Proof. Every root of A must be a root of B, since otherwise A'B/A has a
pole. If a root of A has multiplicity m and B vanishes there to order l,
comparison of the constant in (R) gives l=1 and
(1-m/g)B'(alpha)=c. This excludes m=g. At a root of B outside A,
(R) gives B'(alpha)=c!=0. Thus all roots of B are simple, and the stated
formula includes EVERY root, not only the marked ones.

If b=deg B>1, the top degree in (R) is (b-p)B_b x^(b-1), so b=p.
B cannot be constant: it would require A'/A to be a nonzero constant.
If b=1, writing B=b_1(x-alpha) gives A'/A=gp/(x-alpha), and forces
b_1=c/(1-p), proving (a).

For the converse in (b), partial fractions give

    A'/A = g(B'-c)/B,

because their residues at EVERY root of B coincide and both functions
are proper rational functions. The degree assertion follows from
sum_(B(alpha)=0)1/B'(alpha)=0 for p>=2, by the coefficient of x^-1 in
1/B(x) at infinity. Thus no infinity residue is discarded. QED.

## 2. Proper powers and the minimal cyclic carrier

Assume the degree-p branch of the theorem. Let the distinct roots of A
have positive multiplicities m_1,...,m_l. Define

    h=gcd(g,m_1,...,m_l), n=g/h, k_i=m_i/h,
    A=D^h, deg D=np,

absorbing a nonzero scalar into D. The curve w^g=A has h components.
On each normalized component the extension has MINIMAL degree n and may
be written w^n=zeta D, with zeta an appropriate constant. Minimality
follows because its local ramification indices n/gcd(n,k_i) have least
common multiple n; the gcd of n and all k_i is one. This argument also
handles n=1. One may not assume the unreduced degree g is a primitive
character order when h>1.

Each component has delta_i=gcd(n,k_i) branches over x=alpha_i,

    x-alpha_i=t^(n/delta_i) times a unit,
    w=t^(k_i/delta_i) times a unit.

There are exactly n UNRAMIFIED points over infinity because deg D=np;
at each, x=t^-1 and w=rho t^-p times a unit. Across all h components
this retains all g infinity points.

On each complete normalized component the row gives the exact identity

    dF=c omega,              F=B/w, omega=dx/w.         (E)

At every positive-multiplicity root,

    ord(F)=(n-k_i)/delta_i,
    ord(omega)=(n-k_i)/delta_i-1.

At a root of B with m=0 there are n unramified points, each a simple
zero of F; omega is regular and nonzero. At every other finite point
omega is regular and nonzero. At infinity F has a finite NONZERO limit,
omega has order p-2, and F-F(infinity) has exact order p-1. Thus the
infinity points cannot be suppressed merely because (E) is exact.

## 3. New unbounded multiplicity inequality

THEOREM. Every degree-p solution of the actual necessary row satisfies

    M := sum_(m_i>g)(m_i-g)/h >= p-1.                  (G)

Proof with its complete carrier. The rational function

    R0(x)=B(x)^n/D(x)

(up to a nonzero scalar on the selected component) has logarithmic
 derivative R0'/R0=n c/B. Its finite poles have exactly the orders
(k_i-n) at those roots with k_i>n; no other poles exist. At infinity it
has a finite nonzero value, so its rational-map degree is exactly M.
Writing t=1/x and B=b_p x^p+lower terms yields

    d log R0=-(n c/b_p)t^(p-2)(1+O(t))dt.

Consequently R0-R0(infinity) has exact order p-1. The multiplicity of
one point in a fiber cannot exceed the degree M, proving (G). This is a
degree-of-rational-function argument, with all finite poles and infinity
retained. It does not infer a Keller inverse from an abstract cover.

In particular if h=g, hence n=1, every positive multiplicity is m_i=g k_i
with k_i>=2 (k_i=1 is forbidden). Then

    M=sum_i(k_i-1)=p-l.

Inequality (G) forces l<=1. Thus a g-th-power A must be MONOMIAL ABOUT
ONE ROOT. Including the degree-1 branch, its complete solutions are

    A=a(x-alpha)^(gp),
    B=c/(1-p)(x-alpha)+C(x-alpha)^p,       C in C.

This is a genuine necessary all-degree restriction on the actual source:
nonmonomial A requires minimal cyclic degree n>1. More generally (G)
excludes any root profile with insufficient high-multiplicity excess.
It is not a bound on p, root count, or genus in the n>1 branch.

## 4. Exact all-degree controls and the surviving block

For every g>=3,p>=2 and 1<=t<g, take

    A=x^(g+(p-1)t)(x^(p-1)-1)^(g-t), B0=x^p-x,
    c0=(p-1)t/g.

A direct logarithmic derivative gives

    A'/A=(g+(p-1)t)/x+(g-t)(p-1)x^(p-2)/(x^(p-1)-1),
    B0'-(A'/gA)B0=c0.

Its degree is gp and B0 is squarefree of degree p. Scaling
B=lambda B0 with lambda=c/c0=-kappa/[r(p-1)t] makes the row's constant
exactly the ACTUAL source constant. This constructs coefficient-row
controls only; it DOES NOT construct actual polynomial P,Q or J=kappa.

For t=1, h=1 and the minimal cyclic degree is g. The high root at 0
has multiplicity g+p-1, and the other p-1 roots have multiplicity g-1.
Thus M=p-1: the new inequality is sharp in every degree. All infinity
points are unramified. Counting the complete finite ramification gives

    2 Genus-2=(p-2)g-p+1-gcd(g,p-1).

Indeed the contributions are g-gcd(g,p-1) at 0 and
(p-1)(g-1) at the other roots, with zero infinity contribution, minus
2g. Genus is unbounded as p increases for each fixed g>=3. The given
g=3,p=3 control A=x^5(x^2-1)^2,B0=x^3-x has genus one and c0=2/3.
The g=3,p=2 two-root control is the corresponding genus-zero case after
an affine coordinate change. Exactness does not force a single root or
genus zero when n>1.

Positive monomial control: A=x^(gp), B=c/(1-p)x+C x^p satisfies (R).
A deliberate mutation A=(x^2-1)^(2g), p=4, passes the local exclusion
m_i!=g but has h=g,l=2,M=2<p-1=3, so admits NO polynomial B solving
(R). This locates the genuinely global content of (G).

The first missing source implication is still a condition from actual
finite polynomial support of BOTH P,Q beyond (R), strong enough to
exclude or further constrain the n>1 row controls. The residue defining
B already uses finite fullpair coefficients; its finiteness alone is not
an extra condition. The descent lead owns the full formal/resonance row
analysis. No additional such condition was supplied to this worker at
freeze time. Neither the control family nor its compact cyclic curve may
be promoted to a synthetic Keller source or a counterexample.
