# Distinguished target annihilator and honest specialization

19 September 2026. **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED controls.**
Initial inspected main: ef4956d60b7dec34c8260ced4239edd66886a0a4.
No independent review or unrestricted JC2 conclusion is claimed.

CLAIM: identify the exact cyclic native obstruction, give root-free certificates,
and replace unsupported rank-drop descent by correct specialization theorems.
SOURCE: the full source pencil of native-mate-pencil-and-source-bridge-20260919.md,
not a truncated Q ansatz. INPUT: that note's source/constant-field/cutoff theorem
is AUTHOR pending review. The matrix algebra below is proved separately and
applies to any polynomial matrix of full column rank. R28 packet 02 already
contains the full principal-part torsion theorem; this note does not re-prove it.
FIRST OPEN IMPLICATION: uniform nonvanishing on all actual minimal sources.
CONSUMER: exact rational dual certificates, exact polynomial-descent certificates,
and source-family coverage without unrecorded specialization assumptions.

## 1. A target-specific ideal, not the whole cokernel dimension

Let R=k[z], F=k(z), A in Mat_(m,n)(R) have rank n over F, and e in R^m.
Define

    I(A,e)={h in R : h*e belongs to A*R^n}.

If e is not in the F-column space, I=(0). An exact witness is a polynomial row
ell with ell*A=0 and ell*e!=0. Such a row exists by field linear algebra followed
by denominator clearing; it is not inferred from m>n.

Otherwise the F-solution a to A*a=e is unique. Write every entry in lowest terms
and let h be the monic lcm of its denominators. Then

    I(A,e)=(h),       v=h*a in R^n,       A*v=h*e.        (1)

Indeed q*e belongs to A*R^n exactly when q*a is polynomial, by uniqueness, and
this occurs exactly when h divides q. Minimality can also be checked by

    gcd(h,v_1,...,v_n)=1.

Thus h=1 is polynomial compatibility, h nonconstant is a nonzero torsion target,
and I=(0) is rational incompatibility. All are properties of THIS target e.

There is a root-free determinantal expression. Let Delta_n(B) be the monic gcd
of all n-minors of B. If rank[A,e]=n, then

    h = Delta_n(A)/Delta_n([A,e]).                     (2)

Proof: L=A R^n and L'=L+Re are full lattices in the same rational subspace.
Their common saturation S in R^m is free and saturated. In a basis of S, the
n-minor gcd measures the index determinant. Localizing at any irreducible
polynomial pi, the valuation of the ratio is length(L'/L). But L'/L is cyclic,
isomorphic to R/(h), so these valuations are exactly ord_pi h. Monic generators
then give (2). This is elementary PID lattice algebra, not a positivity claim
for a discriminant or a generic determinant.

## 2. Why the finite pencil retains the full native TIME obstruction

Let M_P=C[x,y]/J(P,C[x,y]), R=C[z], z acting as P. The full M_P can have
unbounded torsion depth even for one fixed source (R28 packet 02). Do NOT
identify it with the finite pencil cokernel.

Nevertheless the CYCLIC target has the exact same annihilator:

    Ann_R([e0] in coker C_P) = Ann_R([1] in M_P).       (3)

This assertion uses the native-pencil cutoff proof. One direction follows by
substituting z=P in a polynomial normal representative. For the other, suppose
J(P,Q)=h(P), h!=0, with Q polynomial. Then R0=Q/h(P) is a rational time.
Normalize R0 by subtracting its constant normal coefficient in C(P). The cutoff
places this normalized representative in the finite source space. The normal
coefficients of Q are polynomial in z; multiplying the normalized coefficients
of R0 by h gives those of Q except for the removed invariant coefficient.
Hence h*e0 is in the finite polynomial image. The case h=0 is automatic.

Combining (3) with the existing R28 theorem identifies h from (1) with

    product_c (z-c)^(maximum non-diagonal pole order on P=c). (4)

This supplies the missing explicit matrix-to-componentwise-poles bridge at the
level of the distinguished cyclic class, without claiming that the two entire
modules coincide. Roots outside reducible finite fibers cannot appear in this
minimal target annihilator on the stated submersion locus. Any such output is a
bug, a failed source hypothesis, or an error in a load-bearing AUTHOR theorem.

The ideal is unchanged by a polynomial source automorphism with nonzero constant
Jacobian: the derivation changes only by that scalar under pullback. An affine
replacement P->aP+b transports z by the same affine change. Arbitrary nonlinear
changes of the FIRST target component are not silently treated as preserving it.

## 3. Full rational rank does not drop on the valid fixed-degree source locus

For a fixed exact source degree d and a fixed admissible monic shear, the native
pencil has the same n columns. The constant-field theorem gives rank_(C(z)) C_P=n
for EVERY valid submersion source, not just generic parameters. What can drop is
a chosen pivot minor, a matrix evaluated at z=c, or the augmented target rank.
These three effects must not be confused with loss of the full rational rank.

This does not rule out target compatibility at exceptional parameters. It tells
us to change pivots and keep the target rather than claim an automatic geometric
or degree descent.

## 4. Exact fixed-degree specialization theorem

Let S be an algebraic parameter locus on which the degree, monic shear, and
submersion/source hypotheses all remain valid. The pencil entries are regular
on S after the stated leading coefficient is inverted. All assertions here are
relative to S; no assumption that the submersion locus is automatically open is
needed.

The rational-compatible locus is CLOSED in S: all coefficients in z of the
(n+1)-minors of [C_P,e0] must vanish. Rank C_P=n everywhere on S, so this
condition is both necessary and sufficient.

The polynomial-compatible locus is also CLOSED in S. For a constant target
and an affine full-column-rank pencil, any polynomial solution has degree at
most n-1 in z. To prove this, choose an invertible n-row minor and apply Cramer's
rule: its determinants have degree <=n and its numerator determinants <=n-1.
If the resulting rational expression is polynomial its degree is <=n-1.

Write a=sum_(j=0)^(n-1) a_j z^j and form the finite coefficient matrix H from

    C0*a0=e0,
    C0*a_j+C1*a_(j-1)=0  (1<=j<n),
    C1*a_(n-1)=0.                                      (5)

H has n^2 columns and m(n+1) rows, and has full column rank at every point of S:
a kernel vector would be a polynomial vector in ker C_P over C(z). Therefore
polynomial compatibility is exactly vanishing of the augmented (n^2+1)-minors.
This matrix is a theorem/verification interface; do not construct it densely
for a large native source when sparse division can decide the same question.

Consequences:
- a special incompatible point forces generic incompatibility on any irreducible
  S containing it;
- generic compatibility forces compatibility throughout that S;
- generic incompatibility does NOT exclude a compatible closed sublocus;
- the same distinctions apply separately to rational and polynomial compatibility.

This is not a source-uniform nonvanishing proof. A closed compatible locus may
be nonempty, and a fixed-degree algebraic stratification does not cover unbounded
degrees by itself. Noetherianity is not used to claim otherwise.

## 5. Controls defeating automatic rank-drop/degree-descent claims

These are MATRIX controls, not Keller examples:

    A_t=[1+t*z], e=1.

Every specialization has full rational rank one. For t!=0 the minimal annihilator
is z+1/t; at t=0 it is 1. Torsion disappears without a rank drop. The pole moves
to infinity, so specializing a generic monic denominator is not legitimate.

    A_t=(1,t*z)^T, e=(1,0)^T.

For t!=0 there is a rational dual obstruction; for t=0 the target is polynomial.
Again rational rank stays one.

    A_t=[[z,t],[0,z]], e=(0,1)^T.

The annihilator is z^2 for t!=0 and z at t=0, while det A_t=z^2 never changes.
A Smith determinant of A alone is not the target invariant.

These controls refute an abstract inference that every degenerating certificate
forces smaller source degree. A source-specific descent theorem could still be
proved, but it must use additional actual-source information.

## 6. A definite interpretation of positive attained-rectangle instances

Suppose an actual P has unique total leading monomial alpha*x^M*y^N with M,N>0.
Then P is NOT a coordinate polynomial. If it were a coordinate, its generic
fiber would be A^1 over C(P), whose smooth projective completion has one missing
point. But the projective plane closure intersects the line at infinity at BOTH
[1:0:0] and [0:1:0]. Normalization has at least one point over each distinct
point, so that affine generic fiber has at least two ends. This is impossible.

Consequently an exactly reconstructed polynomial Q with J(P,Q)!=0 for an
attained mixed northeast rectangle would be a genuine nonautomorphism, not just
an unclassified positive solver output. This consumer needs the ACTUAL leading
form and an actual exact mate; a shadow or an advertised box is insufficient.
The statement does not supply such a Q, and the q3 families remain laboratories
unless the original-source reduction places a case there.

## 7. Execution and next use

`target_class_certificates.py` supplies exact dual rows, minimal annihilators,
polynomial image witnesses, a small-control minor-ratio verifier, and the bounded
coefficient matrix (5). Parameter results are explicitly generic over QQ(params);
no zero locus is automatically discarded. Resource and rank failures raise.

Executed `check_target_class_certificates.py`: 7 synthetic target cases,
5 minor-ratio checks, 3 original-source checks, 9 specializations and 3 explicit
scope/resource rejections. The native sources give h=1 for x+y^2, h=z for
x+x^2*y, and the zero ideal for x+x^2*y^2. The old source module was reconstructed
byte-for-byte (SHA256 in the receipt); the source theorem remains AUTHOR.

Next mathematical consumer: find a root-free nonzero target vector on an actual
source family, then certify its exceptional parameter locus rather than counting
full cokernel rank. Pair this with R28 componentwise poles; do not re-prove the
already banked torsion-module classification.

Primary background: Stacks Project, Fitting ideals, tag 07Z6,
https://stacks.math.columbia.edu/tag/07Z6 . The PID ratio and specialization proofs
used here are written out above. No historical novelty claim is made.
Local Python compilation and exact controls passed. Network git access failed
(DNS), so only a partial connector checkout exists: the full repository gate
was not run. No independent review or frozen proof-graph promotion is claimed.
