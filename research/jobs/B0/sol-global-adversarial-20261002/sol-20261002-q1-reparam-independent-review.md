# Independent Sol review: actual q1 high root and source-wide toric exclusion

Verdict: PASS for the high-root selector, exact toric formulas, support
criteria, field-degree transport, and the separate universal monomial no-go.
The proposed EXT obligation is strengthened to an exact impossibility:
the full Keller equation forces its failure. No claim about general Cremona
maps, a complete q1 contradiction, or controller promotion is made.

## Frozen review inputs

Original candidate base: a85f42fba21617d29fa86724766b9cb65f26665a;
full tracked HEAD patch SHA256
3e83d68e0edc8d92cd6553262d02869cc236a2cc880f6895e87c01e9f9c4ce68.
Review completion base: 71ee03fef92c6170a1cfb046ac8cf2dbf0798586;
full tracked `git diff --binary HEAD` SHA256
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
(empty). The root changed HEAD during the review; no worker mutation occurred.
Exact untracked mathematical input snapshots:

- `sol-20261002-q1-reparam.md`: SHA256
  d438baac76c561435421e5f453b222a594c65a05afe807ffc9f79220e3c1700e.
- Actual adapter `q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md`:
  SHA256 6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4.
- `sol-20261002-toric-source-no-go.md`: SHA256
  24e3b5ceac5dc7128c72ddab507cfd2f7bd674ddc85e4e93630f16fcc95c0de3.

The public capsule was read first with `proof_context.py job` for
`B0/whole-source-completion-sol-20261002/source-faithful-reparametrization`.
Lead-synthesis, its B0 architecture, and the mathematical contract were read.
The separate finite-key-algebra input named in the original author packet
was not used as a mathematical premise for this review.
Exact scratch checker `/tmp/jc2-q1-reparam-review/check.py` SHA256
a312961a5b6c17bdae2cde14dc1d3610fbe51d45570e4c897a08a087806692b9.

## 1. Actual high-root selector: PASS

Keep ONE arbitrary actual polynomial Keller pair in the adapter's full
q1 rectangles, with p>=2, g>=3, d=rg, e=sg, and top-y edges
A(x)^r, beta A(x)^s, deg A=gp. Take the exact source-derived edge equation

    g A B_edge' - A' B_edge = -(g kappa/d) A.                (1)

No edge control is substituted for the actual source. Independent local
reconstruction: at an A-root of multiplicity k, a finite pole of B_edge
of order h>0 would have nonzero leading multiplier -g h-k and cannot
match the right side. Away from A the multiplier is -g h, also nonzero.
Thus B_edge has no finite poles and is polynomial. At a root, B_edge
cannot have order zero because the left side then has order k-1. An order
m>1 would give order at least k+m-1>k. Hence its order is exactly one,
k!=g, and B_edge'(alpha)=-g kappa/[d(g-k)].

At infinity, if b=deg B_edge>1, degree comparison forces the leading
coefficient g(b-p) to vanish, so b=p. The degree-one case separately
satisfies the bound. Therefore deg B_edge<=p, and A has at most p distinct
roots, each supplying a simple zero of this nonzero polynomial. If every
root multiplicity were <=g, their sum gp could hold only with exactly p
roots all of multiplicity g. Equation (1) excludes each such multiplicity.
Consequently at least one root alpha has k_alpha>g. This is a uniform
actual-source statement retaining all roots, not a numerical profile.

## 2. Exact chart, EXT, ADMIT, and field transport: PASS with exclusion

Put X=x-alpha. The map and its rational inverse are

    X=u^2 v, y=1/u;     u=1/y, v=X y^2.

The Jacobian of (x,y) with respect to (u,v) is 1. A complete Taylor
monomial X^i y^j maps to u^(2i-j) v^i. The integer exponent matrix has
determinant one, so distinct source monomials cannot cancel. Thus both
outputs extend polynomially exactly when every nonzero coefficient obeys
2i-j>=0 (EXT). The high root does make both top-y edges satisfy EXT,
since their minimal X orders are r k_alpha and s k_alpha, respectively.

The translated corner monomial X^p y maps to u^(2p-1)v^p; the old
x-corner contributes this term as well as lower x-terms. Landing in that
stated literal rectangle additionally requires 2i-j<=(2p-1)d for P, and the
analogous e ceiling for Q (ADMIT). The other ceilings i<=dp, i<=ep are
inherited. The author's example i=dp-1,j=0 exceeds the new ceiling when
d>2, but is correctly not asserted to occur in an actual Keller source.
A support admission theorem would need the full source rows. Here ADMIT
is downstream of the already impossible EXT condition; this review does
not claim that full J independently forces or refutes ADMIT.

The birational field isomorphism sends L=C(x,y) to C(u,v), and sends the
actual K=C(P,Q) to K*=C(P*,Q*). Hence [L:K]=[C(u,v):K*] exactly, without
replacing K by an initial field. A polynomial inverse of P*,Q* would give
h1(P,Q)=1/y after applying the inverse field isomorphism, impossible in
C[x,y]. The author's warning about this denominator is correct. Neither
mu preservation nor rational coordinate formulas supply a polynomial
decoder or decreasing measure.

## 3. Full Keller rows universally force failure of EXT

This is an exact strengthening of the original 'two missing rows' packet.
EXT excludes every source coefficient with i=0,j>0. Thus it would make
P(alpha,y) and Q(alpha,y) both constant. Their y-derivatives would both
be divisible by x-alpha, forcing that factor into J(P,Q), contrary to
J(P,Q)=kappa!=0.

An even sharper coefficient witness uses the actual full Jacobian at
(alpha,0). Write p_10,p_01 and q_10,q_01 for the two linear Taylor
coefficient vectors. Then

    p_10 q_01 - p_01 q_10 = kappa.

At least one of p_01,q_01 is nonzero. Its transported monomial is exactly
u^-1 v^0, which cannot cancel. At an A-root both top-y edges vanish on
x=alpha, so this compulsory coefficient belongs to a genuine lower y-row.
The complete actual coefficient system therefore requires an offending
lower row; it cannot prove EXT for this chart, for any alpha.

Quantified gain: before review, an actual high-root source chart was
conditional on unproved EXT and ADMIT. After review, every polynomial
Keller source fails EXT for this chart. This excludes that proposed repair,
not the underlying q1 source or the complete B0 route.

## 4. Universal unimodular monomial source theorem: independent PASS

For arbitrary alpha,eta and integral exponents, let

    x-alpha=u^a v^b, y-eta=u^c v^d, ad-bc=+/-1.

The full Taylor exponent map is injective. Nonzero Jacobian at
(alpha,eta) makes the coefficient vectors of the two linear source
monomials independent, in particular each nonzero. If a or b were
negative, the required first vector would put a nonpolynomial monomial
in at least one transported output. Likewise for c or d. Therefore
simultaneous polynomiality of both transported outputs forces all four
entries nonnegative. No special RNS corner or high-root assumption is
needed for this actual-source theorem.

The chain rule gives transformed Jacobian

    kappa (ad-bc) u^(a+c-1) v^(b+d-1).

To remain Keller its exponents must be zero. With nonnegative integer
entries, a+c=b+d=1 forces each column a coordinate unit vector; the
nonzero determinant leaves only identity and coordinate permutation.
This independently verifies the frozen author's exact theorem. Every
nontrivial constant-J monomial pole chart is unavailable for every actual
polynomial Keller source. There is no finite-degree universalization.

The projective-linear remark also checks: for linear forms L1,L2,L0
and an invertible coefficient matrix, the affine chart (L1/L0,L2/L0)
has Jacobian det(matrix)/L0^3. Nonzero constant affine Jacobian forces
L0 constant, so the chart is affine. This says nothing about general
nonmonomial birational symplectic maps.

## Independent oracles and remaining block

The hand oracles are the local order equation (1), the linear Taylor
Jacobian determinant, injectivity of the integer exponent map, and exact
field inverse. The scratch checker independently differentiates the chart,
checks its inverse, verifies the generic linear determinant, and checks
projective-linear det/denominator-cubed exactly. Actual Keller controls
P=x,Q=y and P=x+y^2,Q=y exhibit the negative u exponent. A separate
positive-EXT control P=x,Q=xy extends but has Jacobian x and is explicitly
not a Keller source or a premise. The mutated coefficient support and
ADMIT arithmetic are diagnostic controls only. Arithmetic is exact over Q
with variable order (X,y,u,v); the universal proof is over C. Denominators
are u, y, and the displayed projective linear form. No affine locus is
deleted to redefine polynomiality, and no saturation changes the source.

The remaining reparametrization obligation is an explicit polynomial
source automorphism beyond toric permutations or a genuinely nonmonomial
birational mechanism preserving BOTH output extensions, the exact field,
all source data and inverse compositions. This review supplies neither
that mechanism nor a terminating source-wide reduction.
