# The actual cyclic bridge and a geometric formula for its denominator

19 September 2026. **AUTHOR-PROOF; independent review pending.**
This continues 01 after reading the literal monic-normal-form construction in
`native-mate-pencil-and-source-bridge-20260919.md`, sections 3--4. The existing
source cutoff and its repaired constant-field hypothesis in review 109 remain
explicit dependencies. This note supplies the previously isolated all-right-
hand-sides implication, not a new cutoff proof or unrestricted JC2 theorem.

No CAS or gate execution was performed. Luna should review and replay this
bridge in its current native backend rather than write another solver.

## 1. Complete the small all-h bridge

Notation from 01: R=C[z], B=C[x,y], delta=J(P,-), M=B/delta B. P is a
submersion and ker(delta on C(x,y))=C(P). Use the exact determinant-one shear
of the native construction, so f=(P-z)/a is monic of y-degree d. Its unique
normal representatives are in R[x,y] with y-degree <d. Delete the constant
x,y column as in the existing C_P pencil, with target e0.

**Theorem.** Under the existing source-normal-form cutoff,

    {h in R : h e0 belongs to image_R C_P}
       = {h in R : h(P) belongs to delta B}.          (1)

Hence the cyclic target classes are canonically isomorphic:

    R[e0] subset coker_R C_P  ~=  R[1] subset M.      (2)

These are CYCLIC submodules. Nothing identifies the entire two cokernels.

**Proof.** A native solution for h reconstructs an actual q in B by z=P;
chain-rule coefficient derivatives vanish under delta, so delta(q)=h(P).
This proves the forward implication.

Conversely take delta(q)=h(P), with q polynomial. For h=0 the target vector
is zero. For h!=0, q/h(P) is a rational time. Divide q by the monic f over
R[x] to get its unique representative q_bar in R[x,y], y-degree <d. Let
q_00(z) be the coefficient of the constant x,y monomial. Over K=C(z),

    R_0=(q_bar-q_00)/h

is a rational time with zero constant coefficient. The existing cutoff says
R_0 is supported in the nonconstant monomials x^i y^j with j<d and i+j<=B_cut,
B_cut=2d^2-d. Multiplication by the scalar h(z) cannot change x,y support.
Thus q_bar-q_00 has the same bounded support and POLYNOMIAL z coefficients.
Its vector a lies in R^n and C_P a=h e0. This proves (1). The usual map
R/Ann(e0)->R/Ann(1) gives (2), and reconstruction sends e0 to 1.

The argument does not bound deg h, impose a guessed Q degree, change a
source chart, or identify the full relative module with a finite presentation.
A counterexample to (1) must therefore attack an upstream cutoff/normal-form
hypothesis, not just exhibit a large h.

## 2. Which finite-fiber torsion actually carries the time class?

Assume a rational time R0 exists. It belongs to B tensor_(C[P]) C(P): there
are no poles on the smooth generic affine fiber, as in the cutoff proof.
Consequently it has poles over only finitely many finite values c of P.
Fix such c, t=P-c, and complete B in powers of t. The smooth fiber has b_c
components, giving compatible formal idempotents e_1,...,e_(b_c). Theorem 01
shows delta(e_i)=0. In the completed localization there is a unique collection
of finite negative Laurent polynomials

    rho_(i,c)(t) in t^-1 C[t^-1]

such that

    R0 - sum_i e_i rho_(i,c)(t)

is regular modulo the t-adic completion. These are componentwise PRINCIPAL
PARTS, not evaluations of an arbitrary rational coordinate at a singular point.

To prove existence, take the highest pole order k. Its coefficient modulo t
is killed by delta because delta(R0)=1 has no pole. On each smooth component
that coefficient is constant. Subtract sum a_i t^-k e_i and repeat. This
terminates. Uniqueness follows from comparing the first negative coefficient.
Only idempotents to finite precision are needed for each fixed k.

Replacing R0 by R0+g(P), g in C(P), adds the SAME principal part to every
rho_(i,c). The intrinsic information is therefore the tuple modulo its
diagonal, or equivalently all differences rho_(i,c)-rho_(j,c).

Define m_c as the greatest pole order among those differences, or zero when
all differences vanish. Then

    I_intr(P)=I_native(P)
       = ( product_c (z-c)^m_c ).                    (3)

Only finitely many factors occur. If no rational time exists, both ideals
are zero instead. The generator is monic by convention.

### Proof of the denominator formula

A polynomial h belongs to I_intr exactly when h(P)R0 can be made polynomial
by subtracting a rational function of P: any two primitives of h(P) differ
by C(P). At c, this is possible precisely when multiplication by h makes
all componentwise differences regular. That is ord_c(h)>=m_c.

For sufficiency choose, for each c, the common negative part after multiplying
by h, and subtract their finite partial-fraction sum g(P). The resulting
rational function has no pole on any component of any finite fiber. It had
no poles away from those fibers to begin with. Normality of B implies that it
is polynomial: a rational function regular at all height-one primes of the
normal affine plane lies in B. Necessity is the same argument reversed.
This proves (3). Completion detects poles along each fiber component, so no
codimension-two pole can be hidden by this test on the normal plane.

The tuple depends on the rational time representative; its diagonal quotient
and the exponents m_c do not. Fiber counts b_c alone do NOT determine m_c or
whether the time class is zero.

## 3. Exact controls and the remaining logical alternatives

For P=x+x^2y take R0=1/x. On the x=0 component of P=0,

    1/x=(1+xy)/P,

whose principal part is 1/P, since xy vanishes on that component. On
1+xy=0 the function 1/x is regular. Thus the difference has a simple pole,
m_0=1, and I=(z), agreeing with 01 and the current native solver.

For P=x, a polynomial time y has no principal parts, so all m_c=0 and I=(1).
A changed representative y+1/P creates identical principal parts on each
component and must not create an obstruction.

For all irreducible fibers b_c=1, every tuple is diagonal. Therefore a
rational time is polynomial after a single rational function of P is removed.
This closes finite-value descent in that normalization; it does NOT prove
that a rational time exists, that P is a coordinate, or that its polynomial
mate has field degree one.

There are now two genuinely different open source problems:

    NO RATIONAL TIME: force a nonzero generic de Rham class of eta;
    RATIONAL TIME: identify a non-diagonal finite principal part, or,
                  when all of them vanish, prove mate degree one.

On the all-irreducible-fiber normalization the second option cannot be a
vertical torsion argument. It must be a generic/ambient degree argument.
This is why a large generic cokernel or many torsion factors in unrelated
examples do not prove anything about the distinguished source class.

## 4. Refined Luna tasks

IT-3 is now a REVIEW/REPLAY task for (1)--(2), conditional on review 109,
not another open discovery assignment. Check constant-term deletion,
monic division over C[z], and the h=0 case explicitly.
IT-6 REVIEW: reconstruct the principal-part induction and global pole-removal
step for (3), keeping all fiber components and the diagonal ambiguity.
IT-7 CAS: reuse the native rational solution; compute its componentwise polar
data only for supplied factorable source fibers, and compare the monic
annihilator with the denominator/minor certificate. Include changed gauges,
coincident target values, no-rational-time inputs, and repeated principal-part
orders. A factorization oracle is an input contract, not source coverage.
IT-8 DISCOVER: seek a source-linked reason that a particular difference in (3)
is nonzero, or a nonzero generic de Rham class. Do not infer it from b_c>1.

The finite algorithm and formula (3) classify the obstruction once source
data are known; they do not prove uniform obstruction on all minimal sources.
Independent review, numerical-free exact replay and graph registration remain
Luna's responsibilities. No completed test or review is claimed here.
