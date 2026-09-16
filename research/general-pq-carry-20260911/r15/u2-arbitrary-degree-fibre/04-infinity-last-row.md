# Infinity: an all-rank cyclic theorem and the first coupled resonance

Status: AUTHOR-PROOF, independent review pending. Arbitrary rank in the CYCLIC family is proved here. An arbitrary plane polynomial is not assumed to have that family structure.

## 1. Cyclic last-row theorem

Let K=C(p), d>=2, R in K[x] squarefree and nonconstant, and assume Y^d-R is irreducible over K(x). In the ORIGINAL field L=K(x)[y]/(y^d-R), suppose a rational Q satisfies

    dQ=-kappa dx/(d*y^(d-1)), kappa in K*.

Then

    deg_x R=1,
    Q=h(p)-kappa*y/R_x, h(p) in K.                       (CL)

In particular the theorem holds for an original polynomial primitive, but the conclusion concerns the degree of R in x, NOT the degree-d projection x.

Proof. Decompose Q=sum_{j=0}^{d-1}v_j(x)y^j with v_j in K(x). This is the full character decomposition under y -> zeta*y; no splitting cover outside L is introduced. Differentiation yields

    v_0'=0,
    dR v_1'+R'v_1=-kappa,
    dR v_j'+jR'v_j=0 (2<=j<d).                         (1)

If a v_j for j>0 has a finite pole away from R=0, its derivative produces an uncancellable next pole. At a simple root of R, a pole of order m>=1 produces the nonzero leading multiplier j-dm. Thus each v_j is polynomial in x. Write r=deg R>=1 and m=deg v_j>=0 for a nonzero component. Its last row has degree m+r-1 and leading multiplier

    d*m+j*r > 0.                                       (2)

All homogeneous components with j>1 vanish. The unit source in the j=1 equation forces m+r-1=0, hence r=1,m=0, and v_1=-kappa/R'. This proves (CL) for every d and unrestricted primitive degree.

The assumptions squarefree polynomial R and exact original cyclic presentation are material. A general polynomial P need not admit them after a polynomial source change. Passing to a ramified extension or replacing y by a rational approximate root does not establish them.

## 2. Original cyclic plane sector, without a hidden denominator

For P=a*y^d+C(x), a in C*, and a polynomial Keller mate, a zero of C' would give a critical point at y=0. Hence C'=alpha in C*, so

    P=a*y^d+alpha*x+beta,
    Q=(kappa/alpha)y+h(P), h in C[P].                   (3)

These are polynomial automorphisms, with inverses given in note 09. This conclusion can also be obtained from (CL) applied to R=(p-C)/a once its hypotheses are checked; the direct gradient argument is shorter and does not assume squarefreeness in an unverified stratum.

Nonconstant A in P=A(x)y^d+C(x) is ruled out by the vertical-line theorem in note 07. Thus the pure-power sector is completely solved in arbitrary d, with no mate-degree cap. It is not the mixed-coefficient arbitrary-degree problem.

## 3. What changes already in a depressed cubic

Use note 02's two coupled equations. On a balanced infinity face write

    s=a*x^(2k)+lower, b=b0*x^(3k)+lower,
    v=v0*x^(n+k)+lower, w=w0*x^n+lower,

where k>=1,n>=0 and a,b0 are nonzero. The two highest rows have coefficient matrix

    (n+2k) [[2a,3b0],[-9b0,2a^2]].

Its determinant is

    (n+2k)^2*(4a^3+27b0^2).                             (4)

The integer factor is positive, but the second factor can be zero. This is the precise escaping term: a repeated root of the leading depressed cubic permits cancellation BETWEEN the v and w channels. Neither finite support nor a positive scalar derivative multiplier rules it out.

Note 02 does not stop at (4). The actual submersion identity forces a polynomial remainder of degree at most two. Polynomial abc removes every k>1, including the common-root stratum, and k=1 gives the explicit submersion family

    s=-3(h^2+delta), b=2h^3+3delta*h+gamma.

The displayed polynomial source transformation turns that family into 3X Z^2-3delta Z+gamma, whose affine-line unit restriction forces a nonzero negative last row. Thus the coupled cubic resonance is completely eliminated for CONSTANT leading coefficient, by a legal operation rather than a rational degree descent.

## 4. The exact limitation of a last-row argument

In rank d, the highest-degree connection row is a matrix pencil rather than a single positive scalar. Its kernel can reflect a repeated Newton root, and the next native row can feed that kernel. A universal proof would have to eliminate this kernel using the original polynomial lattice, or exhibit a polynomial automorphism that strictly reduces an invariant complexity. Equation (2) proves neither assertion outside its cyclic hypothesis.

The polynomial automorphisms P=x+y^m,Q=y and composed source/target shears have genuine ramification and solve the full connection in arbitrarily high rank. They prevent promoting 'rank greater than one has no polynomial solution' to a theorem.

Nor is the last term of a Laurent/Puiseux series the last monomial of an original polynomial: Q=y itself can have an infinite algebraic series. The finite object in (1) is the rational coefficient v_j after a globally justified basis decomposition, and finite-pole removal is what permits its polynomial last row. The general monic connection retains a vector lattice, while nonmonic charts retain an additional a_d-localization.

## 5. Exact evidence and scope

The symbolic checker verifies (4), the exceptional remainder, the polynomial descent and explicit inverse controls. It also checks the positive multipliers (2) over a finite calibration range. The written character proof, not that range, establishes (CL) for all d. No claim is made that formal Danielewski solutions must terminate; no transfer from the Poisson surface to every original plane pair is used.
