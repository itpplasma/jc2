# Independent review of mixed-sign polynomial cofactor cost

2026-10-07. Independent reconstruction; no candidate or authority edits.

VERDICT: PASS

REVIEWED SCOPE: Sections 1–3 of the frozen result, including the actual
polynomial-source producer, mixed completion, removal of every possible
rational pole, exact ordinary degree of the cofactor, and both output-degree
inequalities. Section 4 is accepted only as explicit algebraic controls and
stated non-claims. The hypotheses include a literal polynomial Keller pair
on the same C[X,Y], mu>1, an actual target-infinity prime, and a genuine mixed
source frame. No assumption e>1 is used.

FIRST BAD BRIDGE: none within this scope.

REPLACEMENT ARGUMENT: none required. The reconstruction below supplies the
previously unproved mixed-weight adapter rather than importing the
positive-coordinate-weight classification.

## Frozen bytes and premises

Read base: `7ca090d55ef9ad88706c5df307a8fa90d4e32b67`.

Reviewed result SHA256:
`949d7600ca41ea08d91f19af44fd021ac675b585d715ce1825205373f32e0d1a`.

No-index binary patch SHA256:
`8734c40f69d71ee1173fac83f68afa405e5d460d7078127abf84ecb13e140666`.

I recomputed both digests and verified the base commit. Each of the four
pinned dependency files has its declared SHA256 and agrees byte-for-byte
with its blob at the read base. The target-infinity result supplies the
strict mixed source gap M-a>=2e+1, source volume order -2e-1, and unchanged
literal polynomial source under coordinate transport. The earlier weighted
cofactor proof supplies a comparison mechanism; its positive-weight
classification is not a premise of this extension.

## 1. The actual source producer

Set g=gcd(M,a), p=M/g, q=a/g, L=p-q. The strict gap gives p>q>0 and L>0.
A polynomial's actual pole is at most its weighted degree multiplied by g.
Hence P and Q have positive top weights bD,cD with gbD,gcD>=e.
If the sum of their top weights is below L, every term of their bracket
has negative weight and cannot give a nonzero constant. If the sum equals
L, the top bracket must equal the constant Jacobian. Both individual
weights lie strictly between 0 and p: neither top has a constant or linear
monomial, since X has weight p and Y has negative weight. Both gradients
therefore vanish at the literal source origin, a contradiction. Thus
sD>L, where s=b+c, and the top bracket vanishes.

For positive-weight homogeneous tops, bracket zero and weighted Euler
imply proportional logarithmic differentials. Factor valuations then give
P_top=c1 h^b, Q_top=c2 h^c with a common polynomial h having gcd-one
irreducible-factor multiplicities. This argument uses the nonzero weights
of these polynomials, not positive weights of both coordinates.

Write the leading coefficients of X,Y at W as A_X,A_Y. If the residue of
Z=X^qY^p were nonconstant, the leading source wedge would have order
-M+a-1. It is strictly smaller than -2e-1, contradicting the exact volume
identity. Thus Z has nonzero constant residue c0. Evaluation of a weighted
homogeneous polynomial is its monomial prefactor times a polynomial in c0.
If both output tops evaluated nontrivially, their weighted degrees times g
would both equal e, contradicting gsD>gL=M-a>2e. Consequently h contains
Z-c0. Factoring minimal nonnegative X,Y exponents yields
h=X^uY^v phi(Z), phi(0)!=0, k=deg phi>=1 and D=pu-qv>0.

The actual Euler field has polynomial coefficients
E_X=(alpha P Q_Y-beta Q P_Y)/kappa and
E_Y=(-alpha P Q_X+beta Q P_X)/kappa.
It satisfies E(P)=alpha P, E(Q)=beta Q and div E=alpha+beta=lambda.
Polynomial integration gives E=H_K+lambda X partial_X, using
H_K=K_Y partial_X-K_X partial_Y. Its top is a nonzero scalar h^s:
the scalar contains alpha*c-beta*b. Taking alpha=b, beta=2c makes it
nonzero. Constant rescaling of h normalizes K_top=h^s without changing any
integer data. Since lambda=b+2c>s and sD>L, lambda D>L, so
C=(alpha-lambda*b*D/L)/s is nonzero. Both eigenfunctions and every field
entry are still polynomials on the same original source.

## 2. Reconstruction of the mixed formal row

Choose pr-qt=1 and V=X^rY^t. The exponent determinant of (Z,V) is -1,
and explicitly X=Z^(-t)V^p, Y=Z^r V^(-q). Thus the rational field is
C(Z,V), with weights zero and one respectively. Its degree completion
C(Z)((V^-1)) has bounded-above integer weights. It is sufficient even
though a polynomial weight space has infinitely many monomials.

For a nonzero rational homogeneous U of weight N in ker H_h, the zero
bracket gives dU/U=(N/D) dh/h by contraction with weighted Euler. For each
irreducible factor f of h, ord_f U=(N/D) ord_f h; for other factors it is
zero. Gcd-one multiplicities force N/D to be an integer, also for N<0.
The quotient U/h^(N/D) has zero differential and is constant in C.
In particular a nonconstant coefficient in C(Z) is not an extra kernel.
Zero rows are harmless. This lemma does not assert a zero kernel or
uniqueness of an inhomogeneous solution.

Put zeta=K^(1/s)=h(1+(K-h^s)/h^s)^(1/s). The lower part inside the
parentheses has strictly negative weight. Every fixed homogeneous row of
this binomial series is a finite sum of rational expressions with poles
only on h. The same property holds for integer powers of zeta, including
negative powers. These claims concern rational expressions in X,Y, so
torus coordinate denominators do not introduce additional genuine poles.
Differentiation is continuous: partial_X shifts weight by -p and
partial_Y by +q. The highest shift of H_K is sD-L>0.

Starting with P, subtract constant multiples of zeta powers at every
unforced top row. The kernel lemma identifies each row that needs such a
subtraction. There are only finitely many integer rows above
N=bD-(sD-L). The residual R still satisfies the exact formal identity
H_K(R)=(alpha-lambda X partial_X)P. At weight bD it gives

    s h^(s-1) H_h(R_N)
      =c1 h^(b-1)(alpha h-lambda b Xh_X).

Set U=R_N/(c1 h^(b-s)); a missing residual row is taken as zero. This has
weight L, poles only on h, and
s H_h(U)=alpha h-lambda b Xh_X.
Weighted Euler pXh_X-qYh_Y=Dh gives

    H_h(XY)=(L Xh_X-Dh)/q.

Therefore T=U+lambda*b*q*XY/(sL) satisfies H_h(T)=C h with the nonzero
C above. The plus sign is essential for the negative Y-weight. No formal
series or monomial torus change is asserted to be a source automorphism.

## 3. Removal of all genuine poles

The irreducible homogeneous factors of h are X, Y and Z-c with c!=0.
The binomials are irreducible because p,q are coprime. At their generic
smooth loci H_f=gamma E_w with E_w=pX partial_X-qY partial_Y and gamma
a nonzero rational unit on the divisor. Explicitly gamma=1/(qY) for X,
1/(pX) for Y, and X^(q-1)Y^(p-1) for Z-c. No assertion at the intersection
points or at the origin is needed.

Suppose h=f^l h1 and T=f^(-m) T1, m>0, with h1,T1 units at the generic
point of f. If the weight of f is d_f, the weights of h1,T1 are D-l*d_f
and L+m*d_f. The coefficient of f^(l-m-1) in H_h(T) is

    l h1 H_f(T1)+m T1 H_f(h1)
      =gamma h1 T1 [l(L+m*d_f)+m(D-l*d_f)]
      =gamma h1 T1 (lL+mD)

on f. It is nonzero because L,D,l,m are positive. This includes the
negative-weight factor Y and weight-zero factors Z-c. The resulting order
l-m-1 is strictly less than the order l of C h, a contradiction. There
are no other possible poles by the row construction. UFD regularity in
C[X,Y] therefore makes T a polynomial. This is the precise new extension;
it would not prove the same result with L<=0 or D<=0.

## 4. Exact second degree and output consequence

An integer solution of pi-qj=p-q has exponents
(i,j)=(1+q*ell,1+p*ell). Nonnegative exponents force ell>=0 because p>=2.
Consequently T=XY R(Z), R in C[Z], and direct differentiation gives

    (v-u)phi R+L Z phi'R-D Z phi R'=C phi.

At zero, (v-u)R(0)=C. Hence u!=v and R(0)!=0. At a nonzero root c of phi
of multiplicity l, R(c) cannot be nonzero, since the phi' term would have
uncancelled order l-1. If R has multiplicity m there, every left-hand term
has order at least l+m-1, while the right side has exact order l. Thus
m=1, and the order-l coefficient also forces Ll-D!=0. Each distinct root
of phi is therefore a simple root of R. At a root of R outside phi,
the equation reduces to -Dc R'(c)=C, so it too is nonzero and simple.

Since k>=1 and C is nonzero, deg R=j>=1. The leading term of degree k+j
must cancel, giving (v-u)+Lk-Dj=0. With A=u+qk and B=v+pk this is
B-A=Dj, while pA-qB=D. Solving gives

    A=D(1+qj)/L, B=D(1+pj)/L,
    deg h=A+B=D((p+q)j+2)/L.

The highest ordinary degree of h is exactly A+B, since successive phi
monomials increase it by p+q. Every phi root occurs among the j distinct
roots of R. All stated integer and root restrictions follow for EACH
particular polynomial cofactor solution. The argument nowhere needs
uniqueness, absence of a homogeneous kernel, or a converse existence
claim from the displayed integer restrictions.

For the full outputs, deg P>=b deg h and deg Q>=c deg h. Each weighted-top
monomial is an actual monomial of the corresponding full polynomial, so
lower weighted terms cannot cancel it. Combining with e<=gbD,gcD gives

    e <= gL*deg P/((p+q)j+2),
    e <= gL*deg Q/((p+q)j+2).

Since gL=M-a, this is precisely the claimed bound for their minimum.
There is no requirement that h^b or h^c be the ordinary leading form of
an entire output. In particular the proof retains lower weighted terms
of arbitrarily higher ordinary degree.

## 5. Controls, scope and dependency limits

The frozen checker rerun returned PASS, 100 exact controls, SymPy 1.14.0.
Its surviving row identities and complete rejected row systems agree with
the direct equation above. Their degree ceilings are derived from the
leading coefficient, rather than a guessed search cutoff. Computations
verify these individual certificates, not the universal source adapter.

Additional independent symbolic checks used H_f=f_Y partial_X-f_X partial_Y.
For weights (3,-1), h=X^2 Y (X^2Y^3-1)^3 has D=5 and L=2. With T=Y^(-2),
its bracket has Y-order -2 and leading coefficient -4X. With
T=1/(XY^5), the bracket has X-order zero and leading coefficient -9/Y^5.
These verify actual negative-axis poles with the predicted nonzero
coefficients 12 and 9 respectively. For weights (2,-1), h=X(Z-1)^3 and
T=XY/(Z-1), the exact bracket is X(Z-1)(4Z+1), with binomial order one,
strictly less than the required order three.

An ordinary-degree hostile control is h=X(XY^2-1)^3, of degree 10:
h^2+(XY^2)^8 has the same weighted top h^2 but ordinary degree 24 rather
than 20. This agrees with the inequality used above and rejects the
stronger, unasserted identification of full ordinary tops. These rational
pole controls and degree controls are not claimed to be Keller sources.

The excluded profiles in section 4 are nonempty algebraic weighted-top
classes and fail a necessary row actually forced on the hypothetical
source. The surviving row models demonstrate consistency of some row
conditions only; they neither construct noninvertible Keller maps nor
prove sufficiency of the listed restrictions. This is a necessary
restriction on each actual mixed frame, not a universal mixed-frame
reduction algorithm or a bound uniform in all maps.

CONDITIONAL SUFFIX THAT SURVIVES: none needs a missing producer here. Any
use of this packet to deduce global incompatibility or an inverse would
require further input beyond the accepted restrictions.

UNNECESSARY DEPENDENCIES: norm/Chau budgets, polar quotient operations,
local nilpotence, an external family-049 theorem, a finite-dimensional
mixed weight space, and an assumption that individual wt(P)>L are not
used. The primitive factor multiplicities, L>0, D>0, same-source
polynomial Euler field, actual target-infinity volume, and nonzero C are
essential. No original-source monicity is required.

NON-CLAIMS: no JC2 proof, no novelty assessment, no source automorphism
from the formal completion, no normalizer operation, no uniqueness of T,
no converse from the necessary integer conditions, no e>1 restriction,
and no identification of the full outputs' ordinary leading forms.

REOPENING CONDITION: further actual-source information is needed to rule
out surviving rows or to reduce every surviving mixed profile. Repeated
bounded row searches alone would not provide that input.
