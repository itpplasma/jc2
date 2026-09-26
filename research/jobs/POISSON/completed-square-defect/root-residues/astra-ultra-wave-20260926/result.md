# Completed-square residues through the first inhomogeneous row

MODE / RESULT: DISCOVER, exact local obstruction and cancellation syzygy.
The independent zero row survives the top filtration on a large parameter
locus. The sparse section-2 q⁰ pole argument does not extend to this family.
The reviewed bottom obstruction already excludes finite native mates; this
packet studies a different, local question and does not repeat mate search.

## Frame and source

Frozen proposal: `research/coord-20260926/replenishment/poisson-proposal.md`,
base `fee96b67c543684cac7a329bba8dca8c3d714fb7`, SHA-256
`d209784b7d5745dd93eeb301cbf77397416de316ace4f27ed58a77b820cf9eab`.
The received fresh review is
`research/coord-20260926/replenishment/review-luna-boundary-bottom/review.md`,
section B, verdict PASS for the separate finite-Laurent bottom theorem.
No local result here is used to strengthen that theorem's scope.

Work over C. In native B2=C[q,w,r]/(q²r-w(w-1)), set

    A=w-v, B=aw+b, U=qA+B, H=λw³(w-1),
    F=λrw²+U²+C(w)=H/q²+U²+C(w) on q≠0,
    λbv≠0, v≠1, 1≤deg C≤3.

The bracket on the localization is
{F,G}=q²(F_q G_w-F_w G_q); {w,r}=+2qr. Laurent coefficients of native
elements are polynomial in w, with the additional divisibility conditions
at w=0,1. The local point w=v is distinct from those endpoints. We work
first in C(w)((q⁻¹)); no rational formal series is identified with a native
polynomial or finite mate.

Let S be the unique formal square root of F with top coefficient qA:

    S = U (1+(C+H/q²)/U²)^(1/2).

For positive odd n=2j+1,

    S^n = Σ_{r≥0} binom(n/2,r) U^(n-2r) (C+H/q²)^r.

If r≤j, the power of U is nonnegative, so every coefficient contributed
is polynomial in w. If r≥j+1, its highest possible q weight is at most -1.
Consequently EVERY nonnegative Laurent coefficient of EVERY positive odd
S power is polynomial. This is an all-degree argument. In the sparse
section-2 family the unmatched q-linear defect produced q⁰ poles; completing
the square absorbs that defect into polynomial U, and the new independent
C first contributes a pole at q⁻¹ instead.

## Full descending normal form through weight -3

After subtracting polynomial powers of F, a putative polynomial-coefficient
mate has an odd positive leading weight. Indeed, positive even homogeneous
leaders and constants are removable by F powers. Negative leaders -1,-2
would require a nonzero polynomial proportional to A⁻¹,A⁻²; leader -3
would require 1/(4A)+e/A³ to be polynomial, which is impossible; a lower
leader cannot reach the source row at all. At a residual weight i>-3 the
vanishing highest bracket row gives

    2A²g_i′ - 2iAg_i = 0, hence g_i=c_i A^i, c_i∈C.

The same homogeneous solution is the leading term of c_i S^i. This permits
negative homogeneous powers S⁻¹ and S⁻² while descending; omitting them is
an invalid restriction. At i=-3 the source row is

    2A²g′+6Ag=1.

Its particular solution is 1/(4A), with homogeneous solution c_-3/A³.
Thus the general top normal form through q⁻³ is

    G = Σ_{j=0}^J t_j S^(2j+1)
        + e_-1 S⁻¹ + e_-2 S⁻² + e_-3 S⁻³
        + q⁻³/(4A) + O(q⁻⁴),

where t_J≠0. Nonnegative even powers and the constant have already been
removed by polynomial F powers. Their coefficients are polynomial in w and
do not affect the local pole calculation.

Define polynomials in an auxiliary scalar z:

    β_j = binom(j+1/2,j+1),
    M(z) = Σ_{j=0}^J t_j β_j z^(j+1),
    N(z) = Σ_{j=0}^J t_j binom(j+1/2,j+2) z^(j+2).

Every β_j is nonzero, so M is an arbitrary polynomial of degree J+1,
with zero constant and nonzero leading coefficient. The binomial identity
(j+2)binom(j+1/2,j+2)=-β_j/2 gives N′=-M/2.

Modulo polynomial functions of w, the first three negative coefficients are

    [q⁻¹]G = (M(C)+e_-1)/A,
    [q⁻²]G = (e_-2-B(M(C)+e_-1))/A²,
    [q⁻³]G = [B²(M(C)+e_-1)+N(C)-e_-1 C/2
               -2B e_-2+e_-3]/A³ + H M′(C)/A + 1/(4A).

The H M′ term must be retained: it comes from exactly one H/q² factor
in the first negative-U term. Terms with nonnegative U exponent contribute
only the suppressed polynomial functions. Negative powers contribute
S⁻¹=q⁻¹/A-Bq⁻²/A²+(B²-C/2)q⁻³/A³+O(q⁻⁴),
S⁻²=q⁻²/A²-2Bq⁻³/A³+O(q⁻⁴), and S⁻³=q⁻³/A³+O(q⁻⁴).

## Exact jet constraints and all-leading-weight classification

Put c=C(v), d=B(v), k=C′(v), l=C″(v), h=H(v), and
p=M′(c), s=M″(c). In this family h≠0.
The q⁻¹ pole always cancels by choosing e_-1=-M(c). This imposes NO
condition on C. Define V(z)=M(z)-M(c). Regularity at q⁻² first forces
e_-2=0, then

    d p k = 0.                                                   (1)

The highest q⁻³ pole is canceled uniquely by

    e_-3 = -N(c)-c M(c)/2.

Let W(z)=-(1/2)∫_c^z V(t)dt. The remaining q⁻³ polar expression is

    [B²V(C)+W(C)]/A³ + [H M′(C)+1/4]/A.

Its A⁻² coefficient is d²pk, already zero by (1). Its A⁻¹ coefficient,
after using (1), vanishes exactly when

    2d²(p l+s k²) + p(4h-k²) + 1 = 0.                            (2)

These are necessary and sufficient for polynomial coefficients in w through
q⁻³, for the given M: A is the only possible denominator. Neither C''' nor
higher H jets enter the principal parts at this stage.

Allowing arbitrary positive odd leading weight, a prefix exists precisely
outside the following two exceptional local strata:

* d=0 and k²=4h: equation (2) becomes 1=0.
* d≠0, k=0, and d²l+2h=0: again equation (2) becomes 1=0.

Indeed, when d=0 outside the first exception, take p=-1/(4h-k²).
When d≠0,k=0 outside the second, take p=-1/(2d²l+4h).
When d k≠0, take p=0 and s=-1/(2d²k²). These choices can always be
realized by M of degree two, hence odd leading weight three. They can also
be realized at every higher odd weight by adding a term vanishing to order
at least three at c and restoring the zero constant of M. In the first two
nonexceptional cases leading weight one is already possible. For d k≠0,
leading weight one is impossible since its nonzero linear M has p≠0;
weight three is the first available local cancellation.

This is an all-leading-weight local classification THROUGH THE FIRST SOURCE
ROW. The two exceptional strata are genuine necessary obstructions to any
polynomial-coefficient mate, independently of its leading odd weight. On
the complement it proves only existence of a finite top prefix. For exact
examples of the obstructions, take λ=1,v=2 and either
(a,b,C)=(1,-2,4sqrt(2)(w-2)), or (0,1,-8(w-2)²).

## Explicit cancellation control and independent checks

Choose λ=b=1,a=0,v=2,C=w, so d=k=1,l=0,h=8. Let

    M(z)=z-z²/4, p=M′(2)=0, s=-1/2.

The formal combination is

    2S-(2/3)S³-S⁻¹-(1/3)S⁻³+q⁻³/(4A).

Its truncation G≥-3 has the following exact polynomial coefficients:

    g_3 = -(2/3)A³,  g_2 = -2A²,  g_1 = -wA,
    g_0 = 4/3-w,
    g_-1 = -A(H+1/4),
    g_-2 = -H+1/4,
    g_-3 = -H/2+1/24.

Direct differentiation verifies {F,G≥-3}=1 plus strictly negative q rows.
The negative remainder is nonzero. Moreover g_-1(0)=1/2, so it fails the
native requirement w(w-1) | g_-1. This concrete syzygy therefore refutes a
claimed universal pole obstruction at q⁰,q⁻¹,q⁻²,q⁻³; it is explicitly
neither a native element nor a mate.

The adjacent `check.py` independently reconstructs generalized-binomial
coefficients for odd weights 1,3,5,9,15, checks all three negative homogeneous
powers and the jet identities, and reconstructs this same prefix. Direct
bracket differentiation is the behavioral oracle. Deliberately omitting
S⁻¹ restores a nonzero q⁻¹ residue; reversing the particular term's sign
changes the source row from +1 to -1. All exact checks pass. The finite
controls check algebra; the preceding binomial/jet derivation proves the
stated arbitrary-degree formulas.

FIRST GAP: no extension past the first source row, finite termination,
native endpoint divisibility, or rational mate follows from prefix survival.
For this exact family the independently reviewed bottom theorem already
settles native nonexistence; no open admission is asserted here.

SURVIVING CONDITIONAL SUFFIX: (1)-(2) remain necessary for any future finite
polynomial-coefficient mate with this top structure. Their explicit
solutions show why independent C need not become constant under these
first local tests.

NEXT DISTINCT ACTION: for a new family with a genuinely changed least
negative row, test native endpoint divisibility jointly with (1)-(2), or
compute the next inhomogeneous recursion. Increasing positive support alone
cannot evade the reviewed bottom gate for the present H.
