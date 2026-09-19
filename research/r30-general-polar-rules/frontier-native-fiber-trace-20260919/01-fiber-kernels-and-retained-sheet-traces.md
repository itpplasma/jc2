# Exact fiber kernels and a retained-sheet trace detector

19 September 2026. **AUTHOR-PROOF; independent review pending.**
Initial source: jc2/main@5899deff3d241e9283805c8e02b3541d7b1360e9.
This is frontier discovery supporting the irreducible-fiber and positive-pair
lanes. It does not establish unrestricted JC2. No novelty claim is made.

CLAIM: identify every finite-fiber rank defect of the native pencil geometrically,
remove ALL finite Smith torsion on the all-irreducible-fiber normalization, and
sharpen the coordinate-power trace detector using a retained affine sheet.
INPUTS: the actual matrix definition from native_mate_pencil.py; elementary
smooth-curve derivations, monic division, resultants, and PID algebra. The
fiber-kernel theorem itself does NOT use completeness of the rational-mate
cutoff. The all-mate interpretation additionally uses the reviewed scoped
native-pencil theorem (audit 109). The trace result uses quasi-finiteness of
the actual plane map and standard field traces, not the pencil theorem.
FIRST OPEN IMPLICATION: force the distinguished residual to be nonzero, or
force the requisite traces to be regular, on every surviving original source.
CONTROLS: smooth irreducible/reducible fibers, algebraically conjugate components,
and a quasi-finite NON-KELLER family making the new trace bound sharp.
CONSUMER: lane D gets a denominator-free finite formulation; lane B gets a
strictly shorter complete pole detector with a source-level justification.

## 1. Setup and exact specialization theorem

Let P in C[x,y] be a polynomial submersion, of total degree d>=1. Make a
constant-determinant-one linear shear so P has y-degree d with nonzero constant
leading coefficient a. Set f_c=(P-c)/a, B=2d^2-d. Let V_B be spanned by
x^i y^j with 0<=j<d and i+j<=B, and let V_B^0 omit the constant monomial.
Let W_B be the analogous space with bound B+d-2. The matrix C_P(z) represents

    delta=J(P,-): V_B^0 -> W_B, modulo (P-z)/a,

with coefficients in C[z]. These are exactly the source-defined spaces in
the existing pencil, not newly truncated mate spaces. Write n=dim V_B^0.
For each c in C, let b_c be the number of GEOMETRIC irreducible components of
P=c. All are smooth and pairwise disjoint, because P is a submersion.

**Theorem 1.** For EVERY finite c,

    dim_C ker C_P(c) = b_c-1.                           (1)

The proof includes a degree bound; merely counting components of the full
coordinate ring would not establish (1) for the finite source space.

### 1.1 Constants on a fiber

On each irreducible component the induced derivation is nonzero: otherwise
both P_x and P_y vanish on that component, contrary to submersion. The
constants of a nonzero derivation of its one-dimensional function field over
C are C. Indeed a transcendental constant would make the whole function field
algebraic over a constant subfield of transcendence degree one, and separability
would force the derivation to vanish. Thus ker(delta on C[x,y]/(P-c))=C^(b_c).

Distinct components are comaximal in C[x,y]. There are no multiple factors,
intersections, or missing affine components to hide in this assertion.

### 1.2 Effective polynomial idempotents

Factor f_c=prod f_i, with f_i monic in y. Put d_i=deg f_i. Each f_i has
y-degree d_i and constant y-leading coefficient: sums of total and y-degrees
both equal d, and the product of leading coefficients is the nonzero constant 1.
Let g_i=f_c/f_i. Since f_i and g_i have no common affine point and are monic,
Res_y(f_i,g_i) has no zero in C and is a nonzero CONSTANT.

The d-by-d Sylvester matrix therefore has a polynomial inverse given by its
adjugate divided by that constant. Every entry of the Sylvester matrix has
x-degree <=d, so every cofactor has x-degree <=d(d-1). The resultant Bezout
identity consequently supplies

    u_i g_i + v_i f_i = 1,
    deg_y u_i < d_i, deg_x u_i <= d(d-1).

Then e_i=u_i g_i is 1 on component i and 0 on every other component, with

    deg_y e_i < d,
    deg_(x,y) e_i <= d(d-1)+(d_i-1)+(d-d_i)=d^2-1<=B.  (2)

If there is only one component, use e_1=1 directly. Equation (2) places every
fiber-constant tuple in V_B. Delete its constant-monomial coefficient to obtain
its unique representative modulo the diagonal constants in V_B^0.

Monic division identifies these representatives injectively with the fiber
coordinate ring. It commutes with z=c specialization. Thus every matrix-kernel
vector is a component-constant tuple modulo the diagonal, and every such tuple
is represented inside the finite space. This proves (1).

## 2. Smith defects are supported EXACTLY at reducible fibers

The source constant-field theorem gives generic column rank n. Put the matrix
in Smith normal form over C[z], with nonzero invariant factors d_1,...,d_n.
Equation (1) proves

    #{j : (z-c) divides d_j} = b_c-1.                  (3)

Consequently finite rank-drop locations are precisely the reducible fibers,
and their nullities count the excess components. This does NOT determine the
Smith EXPONENTS and does NOT assert that [e0] is nonzero in that torsion.
It also does not identify the full finite cokernel with R28's infinite module.

In particular, if every fiber of P is irreducible, all d_j are units. Hence
there is an actual polynomial left inverse L(z) with

    L C_P=I_n.                                        (4)

An explicit construction is available from maximal minors: choose Bezout
coefficients b_I(z) with sum_I b_I det(C_I)=1, and put
L=sum_I b_I adj(C_I) R_I, where R_I selects the rows I. This is a finite
certificate, not an assumption of a rational inverse with good denominators.

Let H=I-C_P L. Then H C_P=0, H^2=H, and

    e0 in image_(C(z)) C_P
      iff H e0=0
      iff e0 in image_(C[z]) C_P.                    (5)

Under the all-mate cutoff theorem, (5) decides rational and polynomial mates
simultaneously on this normalization. There is no vertical torsion branch left.
The formula gives a denominator-free residual VECTOR. Its vanishing is
independent of the chosen left inverse; individual coordinates of H are not
claimed canonical.

### Source normalization boundary

This makes Kaliman's all-irreducible-fiber normalization compatible with the
GLOBAL pencil lane without requiring preservation of an RNS rectangle. Retain
all target transforms and recompute the source matrix. Do not import minimal
RNS source inequalities after a target change that invalidates them.

What remains is the difficult original-source assertion: H e0=0 must force a
coordinate (or equivalent degree-one conclusion). The theorem removes finite
Smith torsion and classifies rank defects; it does not prove that assertion.
R28 already implies rational-to-polynomial descent when all fibers are
irreducible. The new content here is the full finite-pencil kernel formula,
effective idempotent bound, and polynomial splitting, not a novelty claim for
that earlier scalar descent consequence.

## 3. Retained-sheet improvement of the trace detector

Let F=(P,Q):A2_C->A2_C be dominant and QUASI-FINITE, of geometric degree N.
Keller maps satisfy these hypotheses, but this theorem is not restricted to them.
Write A=C[P,Q], L=C(x,y), K=Frac A. For N>=2:

**Theorem 2.** F is finite if and only if the 2(N-1) functions

    Tr_(L/K)(x^j), Tr_(L/K)(y^j), 1<=j<=N-1            (6)

belong to A. For N=1 the hypotheses alone force an isomorphism.

This sharpens the repository's general 2N detector by using the actual
quasi-finite plane source. It does not show that the traces in (6) are regular
for an arbitrary Keller pair.

### 3.1 At least one affine sheet survives over every target divisor

Every irreducible target divisor h=0 is dominated by an affine source curve.
Indeed h(P,Q) is a nonconstant polynomial, so has a curve in its zero set;
quasi-finiteness prevents contraction of that curve to a point. Its image is
dense in h=0. Thus at the target DVR A_(h), the finite extension L/K has at
least one valuation with center on A2_source. It accounts for at least one
sheet, and both x and y have nonnegative value there.

The finite normalization of A in L exhausts N sheets. After a valued splitting
field extension, each of x and y therefore has at most N-1 conjugates with
negative valuation. Conjugates are counted with their field multiplicities,
including ramification and residue-field degrees. Characteristic zero avoids
inseparability/defect problems here.

### 3.2 Local moment lemma, including cancellation

Let alpha_1,...,alpha_N be the conjugates of one coordinate. Suppose exactly
r of them have negative valuation. If the first r TOTAL power sums are
integral at the target DVR, subtract the power sums of the N-r integral
conjugates. The first r power sums of the polar conjugates are then integral
in the chosen valued splitting field. Newton identities (all integers are
units) make the elementary symmetric functions of these r roots integral.
In particular their product is integral, contradicting the negative valuation
of that product. Hence if r>0, at least one of the first r traces has a pole.

Because r<=N-1, regularity of (6) eliminates all polar conjugates for both
coordinates at every target height-one prime. The coefficients of their
characteristic polynomials have no finite divisor poles. Normality of A implies
that they belong to A. Thus x,y are integral over A and A[x,y]=C[x,y] is finite.
The converse is the standard trace-of-integral-element argument.

For N=1 the retained-sheet argument already makes both coordinates integral;
the finite birational map to the normal plane is an isomorphism. This explains
why the N=1 empty detector is legitimate under quasi-finiteness, but not for a
map such as (xy,x) with a contracted curve.

### 3.3 A sharper local target and a limitation

At h=0 let r_h(w) count polar sheets for w=x or y. A detecting exponent is
at most r_h(w), not merely N-1. This ties the R27 residue detector directly to
the retained-sheet budget. Lower power traces can cancel; the proof preserves
that cancellation rather than assuming each escaping branch contributes a pole.
A generic source linear form can be chosen polar at all missing divisors, but
(6) avoids any unproved generic-choice or elimination step.

## 4. The N-1 bound is sharp without the Keller equation

For every m>=2 take the actual polynomial map

    F_m(x,y)=(x, x*y^m+y).

It is quasi-finite and surjective: for x!=0 the second equation is degree m,
and at x=0 it is linear. The geometric degree is m. In K=C(u,v), multiplication
by y has characteristic polynomial

    T^m+(1/u)T-v/u.

Thus

    Tr(y^j)=0 for 1<=j<=m-2,
    Tr(y^(m-1))=-(m-1)/u.                             (7)

There is a retained affine sheet at u=0, and m-1 escaping sheets. Its Jacobian
is 1+m*x*y^(m-1), NOT a nonzero constant. The family proves that quasi-finiteness
and retained sheets cannot reduce the detector further; a stronger bound must
use the actual Keller identity. It is not a counterexample to JC2.

## 5. Executed controls and the precise next discovery

check_fiber_trace.py constructs specialized matrices directly from original
Jacobian remainders; it does not import the old solver. Seven fiber cases pass,
including a three-component fiber whose components split over Q(i), and seven
explicit polynomial idempotents are checked against the source equations and
matrix kernels. Twelve F_m companion-matrix controls and eighteen Newton
cancellation controls pass. A singular/non-submersion input is rejected.
A development-only expectation for Tr(y^m) omitted the quadratic m=2 term
1/u^2; this unused-in-the-theorem check was corrected and the full suite rerun.
The receipt records real execution and hashes; it is not an independent review.

The next mathematical tasks are now different and precise:

- in the all-irreducible-fiber lane, use actual source geometry to show H e0 is
  nonzero unless P is a coordinate; no further finite-fiber Smith casework is
  needed on that source locus;
- in the positive-pair lane, prove regularity of (6), or exclude the first
  polar moment by a source-specific inequality not satisfied by F_m;
- elsewhere, use (1) to replace anonymous local rank drops with the exact
  geometric component count, while retaining Smith exponents and target data.

The trace discussion is downstream of R27's 01-trace-residue-bridge.md and the
R30 time-pole-degree-and-missing-sheet-budget note. The full cutoff/scope audit
is 109-native-pencil-cutoff-review/109-native-pencil-cutoff-review.md. All
statements here remain AUTHOR pending fresh review. No full repository gate
ran: a real git ls-remote failed with github.com DNS resolution, and the local
workspace is a partial connector-based reconstruction. Existing graph/frozen
statuses are not changed by this packet.
