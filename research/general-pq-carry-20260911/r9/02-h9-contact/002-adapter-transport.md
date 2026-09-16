# R9-02: exact composite adapters, selected filtrations, and the full marked image

15 September 2026. AUTHOR PROOF, unreviewed, at the stated transport scopes.
Terminal H9 contact exclusion remains OPEN. Base main is
`2eee20e8262c66033c8242ba76061f175d71436d`; continuing this run's branch
`worker/r9-02-h9-contact-20260915`, not a new or another worker's branch.

## Working packet

TERMINAL CLAIM: exclude every actual marked positive-defect entered contact,
or construct the exact H10 adapted-collapse exit for that same complete pair.
ESTABLISHED INPUT: the reviewed R7 finite continuation at its positive-defect
scope, with its actual adapters and complete Laurent pair; the actual source
marks of H6 and the translated bridge. The common-power chain needed below
is stated as a hypothesis, not manufactured from a necessary numerical label.
FIRST GAP: determine whether the forced contact jet is outside the exact
marked image; if not, couple it to every Jacobian/source row.
FALSIFIER: a sequential adapter disagreeing with (3), a vanished source
coefficient overlooked in the inverse, or a selected contact leading term
altered by a lower radial row.
FORBIDDEN: ring injectivity implies strictness for arbitrary chosen weights;
a contact initial form is a whole rational factorization; a supported defect
is a compatible complete Keller pair; a finite check implies uniformity.
CHECK: `check_002_adapter_transport.py`; predictions precede execution;
68 exact checks PASS, 0 FAIL. The universal arguments follow here.

## 1. One scalar and cancellation of the whole source face

Suppose consecutive actual faces of a fixed pair have common-power forms
`P_face=c_P R^m`, `Q_face=c_Q R^n`, for fixed coprime `1<m<n`.
A shared vertex of R with coefficient r!=0 gives pair coefficients
`p=c_P r^m`, `q=c_Q r^n`. Hence

    q^m/p^n=c_Q^m/c_P^n.                                  (1)

This identity is independent of the chosen scaling of R. Induction along
the ACTUAL shared-vertex chain proves a common scalar Lambda. It applies
also after each commuting R7 face and root recentering: a common coefficient
r multiplies the two inherited vertex coefficients by r^m and r^n.
A zero center is allowed; the selected nonzero vertex coefficient, not the
center, is the quantity divided by. At the first noncommuting contact the
incoming highest-angular monomials retain this same quotient.

In particular, if the chain joins the H6 starting face to the standard
upper vertex, then `Lambda=a_n^m/a_m^n=tau_n^m/tau_m^n`.
The hypotheses include that chain, not just its endpoint labels. With
`[y^(mV)]P=tau_m x^(mU)` and `[y^(nV)]Q=tau_n x^(nU)`,

    Delta=Q^m-Lambda P^n,       deg_y Delta<=mnV-1.        (2)

Indeed the WHOLE coefficient of y^(mnV) is
`(tau_n^m-Lambda*tau_m^n)x^(mnU)=0`. Translation substitutes into the
zero polynomial, so every term of its translated binomial face cancels.
For a source functional `j-s*i<=r(V-sU)`, equality only at r(U,V),
products attain equality only at mn(U,V). Thus every surviving defect
monomial satisfies `j-s*i<mn(V-sU)`. Nothing here applies that functional
unchanged after recentering.

The algebra proves the needed assertions independently of the unregistered
R8 scalar/passport notes. Existence of the actual common-power chain remains
at the reviewed H6/R7 input scope; (1) is not a new proof of that existence.

## 2. Every retained R7 chain is one explicit polynomial-center map

Start with `x=c+u_0 t_0^rho`, `y=t_0^-h`, where c=1 in the translated
bridge and c=0 in the unshifted chart. An actual finite chain has steps

    u_(i-1)=alpha_i+u_i t_i^(-a_i),   t_(i-1)=t_i^(b_i),

with positive coprime a_i,b_i. At every retained step suppose its source
parameter k_i is positive, as in the positive-contact continuation. Define

    A_0=c, R_0=rho, H_0=h;
    A_i(t)=A_(i-1)(t^(b_i))+alpha_i*t^(b_i R_(i-1)),
    R_i=b_i R_(i-1)-a_i,       H_i=b_i H_(i-1).

**Theorem A (complete-chain formula).** The exact composite is

    x=A_i(t)+z*t^(R_i),       y=t^(-H_i),                (3)
    k_i=R_i-H_i>0,
    det D(x,y)/D(z,t)=-H_i*t^(R_i-H_i-1).                (4)

A_i is a polynomial; each nonconstant exponent with nonzero coefficient is
strictly greater than R_i. Moreover

    [C(z,t):C(x,y)]=H_i.                                (5)

Proof. Direct substitution gives the recurrences and (3); subtracting H_i
from R_i gives `k_i=b_i*k_(i-1)-a_i`, the source recurrence. A prior
nonconstant exponent j>R_(i-1) becomes b_i*j>b_i*R_(i-1)>R_i; a new
center has exponent b_i*R_(i-1)>R_i. All remain positive because R_i>H_i>0.
This also covers zero centers and missing terms without division by alpha_i.
Differentiating (3) proves (4), independently of A_i'. Finally
`C(z,t)=C(x,t)` and `t^(-H_i)=y`. The degree of C(x,t) over C(x,y) is
H_i: equivalently `s^H_i-y` is Eisenstein at y in C(x)[y][s], with s=1/t.
This proves (5), including nonprimitive composite covers. QED.

The degree is the complete chart-field degree, not a count of displayed
adapter labels. A different class of adapters would require its own proof.

## 3. The exact finite coefficient image and inverse

Fix the final A,R,H from (3), and a finite original support S. Let
`L_S=sum_(i,j in S)c_ij*x^i*y^j`. Its complete image has coefficients

    [z^a t^k] Phi(L_S)
      =sum_(i,j in S) M_((a,k),(i,j))*c_ij,
    M_((a,k),(i,j))
      =binom(i,a)*[t^(k-Ra+Hj)] A(t)^(i-a),             (6)

with a term zero unless 0<=a<=i. This follows by the binomial theorem,
not by sampling or by a generic rank computation. For every column its
possible rows lie between `Ra-Hj` and `Ra-Hj+(i-a)deg A`; thus the image
has an EXHAUSTIVE finite row set for this fixed support. It includes all
negative rows and coefficient-zero strata.

The inverse on any finite Laurent expression is the exact substitution

    z=(x-A(t))*t^-R.                                    (7)

An expression belongs to the source polynomial ring precisely when (7)
has only powers t^(-Hj), j>=0, with polynomial x-coefficients. To belong
to the marked source subspace, its coefficient of x^i t^(-Hj) must also
satisfy every original support, face, normalization and zero equation.
This criterion is necessary and sufficient; deck invariance alone gives
only multiples of H, not nonpositive exponents or the other marks.

Both (6) and (7) are polynomial in all center coefficients. Consequently
they remain valid over their full coefficient ring and after any
specialization, including repeated-root and zero-center strata. No
unproved constant-rank assertion or division by a center is hidden here.

For linear source marks, the attainability of a selected coefficient after
requiring earlier selected rows to vanish is an exact matrix question.
Over a field, if N is the stacked matrix of these homogeneous constraints,
a selected coefficient row ell vanishes on every admissible vector iff
`ell in rowspan(N)`. Affine marks require the corresponding affine
consistency test. Over parameter rings, use the actual row module or an
exhaustive rank stratification; do not invert a convenient generic minor.

This characterizes the SUPPORT image. The nonlinear equation
`Delta=Q^m-Lambda P^n`, the separate P,Q marks and their whole Jacobian
must still be imposed for the actual pair.

## 4. Correct selected filtration for the actual R7 radial convention

R7 writes the terminal pair using MAXIMUM radial degree:

    F=h(z)t^(mD)+lower_t,   G=k(z)t^(nD)+lower_t,
    deg h=mE, deg k=nE,
    D*(n*h'*k-m*h*k')=C_new!=0.                         (8)

Here D,E>0; h_0,k_0 denote their nonzero leading coefficients. The source
parameter satisfies `R-H=(m+n)D` by (4) and the contact equality.
A minimum-weight convention with higher-weight perturbations is not silently
substituted for this maximum-degree convention.

Put `Lambda=k_0^m/h_0^n`, `N=m+n`, `L=mn-m-n`. For the COMPLETE defect,

    deg_t(G^m-Lambda F^n)=mnD,
    lc_t(G^m-Lambda F^n)=B(z)=k^m-Lambda h^n,
    deg B=I=L*E+1,
    lc_z B=C_new*k_0^(m-1)/(D*h_0*(N*E-1))!=0.          (9)

Proof. The nonzero bracket makes the two homogeneous contact functions
algebraically independent, so B!=0. Its degree I is less than mnE by
scalar cancellation. Apply the product-rule identity
`J(F,G^m-Lambda F^n)=m*G^(m-1)*J(F,G)` to the contact faces. After
cancelling mD and the radial power it says

    n*h'*B-h*B'=(C_new/D)*k^(m-1).

The coefficient on the left at degree mE+I-1 is
`h_0*lc(B)*(mnE-I)`, nonzero. Comparing with the right gives (9).
Every product containing a lower radial row has degree strictly less than
mnD, so the complete pair has exactly this same nonzero leading row. QED.

On C(z,t) define

    nu(R)=(-deg_t R, -deg_z(lc_t R))                    (10)

lexicographically; for rational functions degrees subtract. The degree
inequality for sums and multiplicativity of leading coefficients prove
that (10) is a valuation. Thus the actual complete defect has
`nu(Delta)=(-mnD,-(L*E+1))`, without a whole-contact factorization.

For each intermediate source ring define its filtration by pulling (10)
back through the remaining COMPLETE composite. Every adapter is then strict
for these induced filtrations, and its associated-graded map is injective:
if an image has strictly higher valuation than gamma, its preimage has the
same higher valuation by definition. This also gives an injective Rees map.
This is the induced-filtration construction, not a theorem that independent
monomial weights agree. Stacks Project, tag 0120, gives the standard
terminology. Formula (6) makes the induced filtration/jet test computable
on the actual finite source support.

For example x-1 has ordinary x-adic order zero but becomes z after x=1+z.
Injectivity alone did not preserve that independently chosen order.

## 5. No source rows are lost: equality of full coefficient ideals

Let B be a characteristic-zero coefficient ring containing all source and
center parameters and kappa. Write `Phi` for (3). The full chain rule is

    J(Phi(P),Phi(Q))+H*kappa*t^(R-H-1)
      =-H*t^(R-H-1)*Phi(J(P,Q)-kappa).                 (11)

Let I_source be generated in B by every coefficient of `J(P,Q)-kappa`,
and I_chart by every coefficient on the left of (11). Then

    I_source=I_chart.                                   (12)

One inclusion follows from (6). For the other, remove the invertible
scalar -H and the invertible Laurent monomial, and apply (7); each recovered
coefficient is a B-linear combination of chart coefficients. Extracting
x^i t^(-Hj) recovers every source coefficient. This proves (12) without
localizing any center or assuming a generic rank. Additional marked source
equations may be added to both ideals without changing the argument.

Equation (12) is a faithful reduction, NOT a unit-ideal certificate. Omitting
one offending low row can change the ideal and is not justified by it.

## Provenance and scope

Pinned sources at the base SHA: `r7-h9-nonprimitive-gpt-5-6-sol-20260915.md`,
sections 1--8; `controller-uniform/reviews/r7-h9-lanes-opus.md`, especially
sub-results 6--12 and its terminal boundary; `docs/jc2-assembly.md`, section
3; the R8 selected-defect, global-passport and scalar-chain notes are leads,
whose needed algebra has been reconstructed above. The R7 termination and
actual H6 chain existence are inputs at their stated review scopes.
No shared dashboard, graph, frozen registry or other worker branch is edited.
The repository-wide gate and independent mathematical review are not claimed.

## First gap

Transport is now explicit through the complete finite adapter chain; the
selected filtration is correct and the all-row source ideal is unchanged.
It remains to prove that the resulting marked nonlinear coefficient system
cannot carry (8)--(9), or to construct the required H10 collapse exit.
In particular one must NOT assume that the contact coefficient is outside
the support image merely because the original upper face cancelled.
The next step is an adversarial attainability test followed by the full
Jacobian rows if that test permits contact.

## Controls

The exact checker compares sequential adapters with the closed formula,
including ramified composites and vanished centers, and reconstructs each
monomial by an independently extracted coefficient matrix and inverse.
A genuine polynomial automorphism is transported with its entire Jacobian;
it is not assigned common coprime contact tops. The translation and opposite
radial convention are negative controls. Unequal top scalars test whole-face
rather than single-coefficient cancellation. Completion and finite-prefix
controls cannot enter (12) without full source support/all rows; compositions
and Abhyankar's nonconstant-source pair are not made Keller by (11). The
(32,48) and extreme-row controls remain subject to their nonzero omitted
source residuals. No claim is based on their finite replay or on a
perfect-power inference from F alone.
