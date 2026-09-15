# R8 low-index continuation: exact power and vertical-derivation obstructions

**EXACT COMPUTATION**, characteristic zero at both roots, for the two
nilpotence indices and the actual d=10 derivation obstruction below.
**AUTHOR PROOF** of the finite-algebra derivation criterion.
**FAILED ROUTE** for the proposed uniform sixth-power extension and
for constructing a B_d-linear derivation D(c)=b on the actual algebra.
These are NOT counterexamples to B16 or to full origin support.

Branch: worker/r8-resj-fitting-low-index-gpt-6-astra-pro-20260916.
Base main: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Previous theorem: 194131b236fbb73fb079fba2ca2b77927544a000.
Companion: check_r8_low_index_obstructions.py, importing the sibling
check_r8_ten_generator_fifth_support.py published in that commit.

    TERMINAL CLAIM: all d>=10, b in radical(I_d), both roots and all
      coordinate strata; origin support is a stronger sufficient target.
    ESTABLISHED: actual residual presentation and ten-generator module;
      cubic/fifth triangular annihilation for first index r>3d/5.
    FIRST GAP: the sector with first nonzero index r<=floor(3d/5).
    FALSIFIER: the exact dual witness or original-row identity fails;
      a derivation satisfying the displayed six-unknown linear system.
    FORBIDDEN: finite tests imply all d; modular nonmembership implies
      characteristic-zero nonmembership; axis derivations extend globally;
      derivation criterion applies without a derivation of the quotient.
    CHECK: complete original-square expansion, exact Macaulay row spaces,
      dual functionals and tracked scalar elimination; no Groebner basis.

## 1. The uniform sixth-power extension fails on actual higher-coordinate sections

For d>=10 define H_(d,r)=A_d/(q_1,...,q_(r-1)). The prediction tested was
q_r^6=0 whenever d/2<r<=3d/5, with all later coefficients retained.
The following fixed characteristic-zero results refute it:

    (d,r)             (11,6)       (13,7)
    exact index          7            8
    nonzero weight      36           49
    ambient dimension   13           31
    ideal rank          10           29
    zero weight         42           56
    ambient dimension   19           48
    ideal rank          19           48

Every line holds at BOTH embeddings of Q(sqrt(3d)). In particular
q6^6 != 0 and q6^7=0 in H_(11,6), and q7^7 != 0 and q7^8=0 in H_(13,7).
No bound for other degrees or smaller indices is inferred.

The earlier exact d=10 q6-axis index six does not determine the index
on neighboring degrees with more higher coordinates. These new tests
retain q_r,...,q_(d-2),c, not just q_r and c. They do not set any
later coordinate to zero or assume it nonzero.

### Exact certificate and its interpretation

For weight T list all exponent vectors a with weights (r,...,d-2,d)
whose dot product is T. For EVERY retained residual e, form every
monomial multiple q^a R_e with wt(q^a)=T-e. Their coefficient rows
span the complete ideal component. There is no fraction-field passage
in any free coordinate and no omitted residual in that weight.

At the nonzero weight the checker constructs an explicit functional
ell on all monomials, verifies ell(q_r^(N-1))=1 and verifies ell=0
on EVERY original Macaulay row. Thus nonmembership is certified in
characteristic zero; a modular rank deficiency is not being promoted.
At the next stated weight it tracks elimination back to the original
rows and verifies the exact polynomial identity for q_r^N. The pair
of certificates proves that N is the LEAST exponent, since any lower
vanishing power would imply q_r^(N-1)=0 by multiplication.

All nonzero divisions are scalar pivots in the stated number field.
The standalone core also checks all coefficients against a separate
ascending-y expansion of the corrected original square, including both
source parameters mu1=-c*A2/3 and mu0=b*A2/3. The field embeddings are
computed separately; none is silently dropped.

## 2. A terminal derivation criterion for finite relative algebras

**Lemma 1 (AUTHOR PROOF).** Let B be a commutative Q-algebra and M a
commutative unital B-algebra finite as a B-module. If D is a B-linear
derivation of M, then D(M) is contained in the nilradical of M.
Consequently a derivation with D(c)=b would prove b in radical(I_d)
for the actual residual algebra, without full finite colength.

Proof. For any prime p of B, D induces a derivation on the finite
kappa(p)-algebra M tensor_B kappa(p). A derivation in characteristic
zero preserves the nilradical: if x^N=0, applying D^N gives
N!*(Dx)^N modulo the ideal (x), since every other Leibniz term
contains an undifferentiated x. Therefore (Dx)^N lies in (x), hence
(Dx)^(N^2)=0. Passing to the reduced algebra gives a derivation of
a finite product of finite separable field extensions of kappa(p).
It kills idempotents; on an algebraic element z with separable minimal
polynomial f it satisfies f'(z)Dz=0, so Dz=0. Thus every Dm vanishes
at every prime above p. Every prime of M lies over some p, proving
the assertion. This argument uses actual relative finiteness, not
freeness, and is unaffected by nonreduced fibers or zero strata. QED.

This supplied a genuinely different candidate terminal mechanism:
construct a homogeneous derivation of degree d-1 fixing all low q_i,
sending c to the actual source b and preserving ALL residual relations.
Several axis tests admitted such derivations. That did not justify
extending them: the next theorem refutes the global proposal.

## 3. No B_d-linear derivation with D(c)=b already at d=10

**Theorem 2 (EXACT COMPUTATION, with full algebraic scope).** At either
leading root, the actual d=10 residual algebra admits NO B_10-linear
derivation D with D(c)=b. The same failure occurs on the section

    M=A_10/(q1,q2,q3,q4), B'=K[q5,q6].

Proof. A B_10-linear derivation descends to this section because it
kills q1,...,q4. Both the ideal and the generators are positively
graded. The homogeneous degree-nine component of any such derivation
is itself a B'-linear derivation and still sends c to b, since b has
weight 19. Hence it suffices to rule out homogeneous degree nine.
Put u=q7, v=q8. Then D(u) has weight16 and D(v) weight17. Both weights
are below the first residual weight20, so there are no quotient
relations in either space. Their COMPLETE possible forms are

    D(u)=a1*v^2+a2*q6*c+a3*q5^2*q6,
    D(v)=a4*u*c+a5*q5*q6^2+a6*q5^2*u.                    (1)

The six coefficients lie in K. Every degree-nine B'-linear derivation
must have this form; no ansatz restriction beyond homogeneity is used.
For each e=20,21 the necessary preservation identity is

    (partial_u R_e)D(u)+(partial_v R_e)D(v)
                            +b*(partial_c R_e)=0 in M. (2)

Reduce (2) in the COMPLETE ideal components of weights29,30, as in
Section1. The first row gives five linear equations in a1,...,a6;
adding the second gives twelve equations in all. In the explicit
matrix generated by the checker, the six-column coefficient matrix
has rank6, but the augmented matrix has rank7, at BOTH exact roots.
Tracked elimination supplies a vector ell with

    ell^T [coefficient matrix | right side]=(0,0,0,0,0,0,1).

The checker verifies this product independently after elimination.
Thus (2) is inconsistent even before imposing the remaining rows.
No derivation of the section, hence none of A_10, exists. QED.

This is an actual mixed-coordinate obstruction, not a synthetic
finite-fiber counterexample. All q5,q6,u,v,c zero strata remain in
the calculation, including c=0 and b=0. No free coordinate was
inverted. It refutes the specified derivation mechanism for an all-d
proof, not b-rigidity itself and not other possible trace operators.

## 4. Reproduction, correction log, and controls

    python3 check_r8_low_index_obstructions.py --out certificate.json

Observed replay: all six fixed-system checks PASS in 8.757 seconds.
The deterministic certificate payload SHA256 is

    f7ffe5d39e9c579061444e21d08cb349467c1281254f6c6ec8f1a209ced01281

The output includes complete dual functionals, original-row cofactors,
the two exact augmented derivation matrices and their left certificates.
It is generated from the original equation; no huge precomputed matrix
or number-field Groebner basis is trusted as input.

Prediction failures: the sixth-power uniform guess is false; positive
axis derivation tests did not extend to the two-low section. An initial
checker assertion compared a SymPy number-field zero with integer 0,
which this domain represents as unequal Python objects. It was repaired
to compare with the actual domain zero; the independent dual products
were already zero. No mathematical prediction was hidden by that repair.

The previous checker retains the d3 exceptional c-axis, the nonflat
length66-to338 control and the seven-row positive-dimensional axis.
They are not discarded by these new statements (which concern d>=10).
No source/jet c identification, descent, coverage, perfect-power or
truncation inference is made. The upstream completion, finite-row,
near-Keller, extreme-row, automorphism, composition and Abhyankar
controls therefore retain their existing scope; none is newly excluded.

## First gap

The module support theorem and direct b-radical theorem remain unproved.
The failed sixth-power and vertical-derivation claims are now replaced
by exact obstructions, not used as hypotheses. The next attempt must
use the actual mixed residual relations in a mechanism not requiring
D(c)=b or exponent six throughout the lower band. Independent review
and the repository-wide gate have not been run; status is not promoted.
