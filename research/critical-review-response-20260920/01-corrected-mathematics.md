# Corrected mathematics for the 20 September strategy audit

20 September 2026. AUTHOR-DERIVATION / fresh independent review required.
This is not a proof of JC2. The accompanying exact replay checks specified
finite instances and identities, not every geometric hypothesis.

Notation in this note: B=C[x,y], R=C[P,Q], K=Frac(R), L=Frac(B),
mu=[L:K], A=the integral closure of R in L, U=Spec(B) open in X=Spec(A).
This agrees with `docs/target.md`; the uploaded review uses different letters.

## 1. E1: retain the stratification and compactly supported Euler characteristic

Assume a polynomial Keller pair and write its complete nonproper set as
D=union_i h_i. Assume each h_i has normalization A1. Choose a finite set Z
containing all singular/intersection points of D and all exceptional fibre
cardinality values on D. Enlarge it as necessary until the restriction over
every h_i minus Z is a covering of constant degree. Let beta_i be the number
of normalization preimages of Z on h_i, d_i=mu-m_i the number of retained
sheets over its smooth generic point, and n_p=#F^{-1}(p) for p in Z.
Here m_i=sum_{E_j over h_i} e_j f_j; missing unramified branches count too.

Then additivity and covering multiplicativity of chi_c give

    chi_c(D) = sum_i(1-beta_i)+|Z|,
    chi_c(F^{-1}D) = sum_i(mu-m_i)(1-beta_i)+sum_{p in Z} n_p,
    1-chi_c(F^{-1}D) = mu(1-chi_c(D)).

Eliminating the two Euler characteristics proves

    sum_{p in Z}(mu-n_p) = (mu-1)+sum_i m_i(beta_i-1).       (E1)

This is an exact necessary identity, not an extra inequality. No assertion
that the missing curves themselves are smooth or disjoint was used. It is
not valid for an arbitrary non-Keller map by this proof: ramification away
from D would invalidate covering multiplicativity.

For a single smooth polynomial curve with Z empty, m=mu-1, so there is one
retained generic sheet. Its complement is C* times C after a polynomial
change of target coordinates. A transitive cyclic meridian action of degree
mu>1 is a single mu-cycle and has no fixed sheet, contradiction. For mu=1,
m=0 already contradicts nonproperness. This is an exclusion of the smooth
single-component case, not of arbitrary singular polynomial curves.

For a single cuspidal curve with just its cusp marked, beta=1; E1 gives
n_cusp=1. It does not determine m or eliminate a cusp passport by itself.

### Relation to Orevkov, rather than a new unqualified novelty claim

Orevkov, Math. USSR-Izv. 29 (1987), pp.592–593, Lemma 4.2 and Corollary 4.3,
already gives, in his contracted compactification and local-multiplicity
notation, for arbitrary degree N,

    sum_l [mu_l + sum_{z in pi(l) minus infinity}(mu_z-mu_l)] = N-1,
    sum_l mu_l <= N-1.

The nonnegative differences are explicit. The numerical degree-two/three
specialization enters later, not in this identity. Primary formula pages
and Lemma 2.1 were inspected. Before identifying this formula with repository
E2, write the compactification-to-finite-normalization dictionary. In
particular a generic LOCAL multiplicity is not automatically e*f. On an A1
boundary component mapping polynomially with degree f, tangential
ramification can contribute e(f-1) to the excess; this is how an e*f term
can arise after regrouping. Do not suppress this calculation or assume it
for singular/intersecting components. E2's stronger displayed hypotheses
remain in force until that dictionary is checked.

## 2. The fibre identity needs an affine-ramification term on controls

Let C be a smooth connected affine complex curve and q:C->A1 nonconstant.
Let Cbar be its smooth completion, d=deg(q), g its genus, and n the number
of punctures. At a puncture let e_p denote the ramification index of the
extended map Cbar->P1. Put

    E=sum_{punctures p with q(p) finite} e_p,
    R_aff=sum_{p in C}(e_p-1).

Riemann–Hurwitz and the pole-degree identity give

    2g-2=-2d+R_aff+sum_{punctures}(e_p-1),
    sum_{q(p)=infinity}e_p=d,
    d=chi(C)+E+R_aff.                                    (RH*)

For a fibre of a polynomial Keller pair, dq has no affine zero and
R_aff=0. For a non-Keller control this term cannot be discarded. Singular
control fibres must first be normalized and their extra identifications
recorded; the smooth formula must not be applied blindly.

## 3. A single exact family repairs two proposed experiments

For m>=2 and a in C*, take

    F_{m,a}=(x,xy^m+a*y).

It is polynomial and quasi-finite: the x=c fibre equation is never the
zero polynomial in y. It is not Keller, since J=m*x*y^(m-1)+a. For c!=0,
q|_{x=c} has degree m on A1, E=0 and R_aff=m-1. Thus RH* is m=1+0+(m-1),
whereas the review's unramified control equation would read m=1.
At c=0 the restricted degree is one. The target line U=0 has one retained
point in each fibre; generically mu=m and its missing weight is m-1.

The monic equation of y over C(U,V) is

    y^m+(a/U)y-V/U=0.

Newton identities yield

    Tr(y^j)=0                 for 1<=j<=m-2,
    Tr(y^(m-1))=-(m-1)*a/U,
    Tr(x)=m*U.                                           (T)

Consequently, for m>=3, both first coordinate traces are regular although
missing sheets exist. Testing only f=x,y, as proposed in U3, is not a
complete trace-pole test. Use the full range warranted by the actual trace
theorem; do not extend the special lower-power range to arbitrary algebraic
extensions. Varying a changes trace coefficients while preserving these
coarse numerical sheet data. A numerical passport does not encode all
principal parts or the bounded polynomial source spaces.

The inverse derivations of F_{m,a} are

    D_U=partial_x-y^m/J * partial_y,   D_V=(1/J)*partial_y.

They are not polynomial. The polynomial adjugate Q_y partial_x-Q_x partial_y
sends P to J, not to 1. Thus this family cannot be used verbatim as a
counterexample to a theorem requiring POLYNOMIAL inverse Keller derivations.
This corrects the uploaded refutation of the alleged untracked root note.
The root note's quoted Noetherian argument still fails for the independent
reason in Section 4.

## 4. Finite pole support does not bound orders

In C[U,V,1/U],

    partial_U^n(1/U)=(-1)^n n! U^(-n-1).

All poles lie on one divisor, yet orders are unbounded. Noetherianity and
finiteness of missing divisors do not supply a uniform pole-order bound on
successive derivatives. The alleged root note was untracked in another
working tree and was not available here. This refutes the quoted inference;
it is not a claim to have inspected or deleted that file.

## 5. Trace integrality: distinguish all powers from lower powers

Let R be a normal characteristic-zero C-algebra domain and L/K a finite
separable field extension of degree mu. For z in L,

    z is integral over R
      iff Tr_{L/K}(z^j) belongs to R for j=1,...,mu.       (TI)

The forward implication follows from integral conjugates and normality.
For the reverse, apply Newton identities to the characteristic polynomial
of multiplication by z. Division by 1,...,mu is allowed in R, so all its
coefficients lie in R; Cayley–Hamilton is a monic equation for z.

In this setting the review's dismissal of an all-powers characterization
is incorrect. Without normality or in positive characteristic its statement
would need modification. The LOWER range j<mu is not enough in general:
z^mu=1/U has all lower traces zero and Tr(z^mu)=mu/U. The repository's M1
refinement must keep its extra source hypotheses.

## 6. B0 is a valid consumer, not a produced membership certificate

For positive r,s and J(P,Q)=1,

    dS=rP dQ-sQ dP-(r+s)x dy,
    dy=-Q_x dP+P_x dQ.

Polynomial Poincare integration on the target gives

    S in R iff xP_x,xQ_x in R.

B0/07's content/gcd argument then reconstructs x and y from target
polynomials and verifies both right inverse identities. The uploaded
simplification is correct. The spectral version uses centering at an actual
source point and positive weights; neither is disposable. Equivalence is
not the missing proof of membership, but it can remain a useful endpoint
when a genuinely new native coefficient restriction is being pursued.

## 7. E's two different assertions must not be merged

E-GENERIC/01 proves full constant-jet affine exhaustion and

    generic obstruction vanishes iff the common affine-velocity equation SV.

It does not by itself identify SV with an empty boundary. Its own localized
family y^2=q^n+t has finite marked branch points and vanishing generic
obstruction. That is a countercontrol to the unrestricted CURVE inference,
not a counterexample to polynomial-plane JC2.

E-GENERIC/02 gives a separate source-global conditional argument: with
irreducible closed P-fibres, complete nonproper set finite over P, and
high genus, vanishing generic obstruction forces total collision slices;
those original fibres have chi=0, giving 1=(1-r)*chi(C_generic), impossible.
The source/globality premises and proof are essential. Keep this consumer
separate from E01 and from the still absent universal vanishing producer.

The newer logarithmic-transport/02 uses finite normalization and tame DVRs
to lift target logarithmic derivations across ALL finite boundary strata.
Its density connection is

    nabla_c(f)=D0(f)+Dq(c*f)=V_c(f)+c_q*f.

That is stronger finite-source coverage than an individual visible key
chart. The theorem is author work until independently reviewed. Even after
it passes, neither preservation of the bounded infinity filtration nor
vanishing of Lambda follows; its own non-isotrivial controls say so.

## 8. Correct the principal-parts notation before reusing C0/07

C0/e-residue-transport/07 intends the standard exact sequence for a
canonical divisor K_C and an effective nonzero infinity divisor J:

    H0(O(K_C+J)) -> H0(O(K_C+J)/O(K_C)) -> H1(O(K_C)) -> 0.

Here H1(O(K_C)) has dimension one and H1(O(K_C+J))=0. Multiplication by dq
identifies the obstruction with the total residue. Rootwise use of
A*Delta+B*Delta_q=delta(t) gives the intended value delta(t)*Lambda(f).

The packet instead writes the target as L(K_C+J)/L(K_C). A map onto THAT
quotient of global section spaces is surjective by definition. It must be
the global sections of the QUOTIENT SHEAF, not the quotient of global
sections. Repair this notation/definition before treating the literal
sequence as checked. It does not resurrect an independent Bezout closer.

## 9. Stable equivalence does not forbid all Weyl/Hessian research

The primary statements give

    JC_(2n) => DC_n => JC_n,

and equivalence after quantifying over all dimensions. They do not assert
fixed-n equivalence of DC_n and JC_n. The existence of the first implication
is not a proof that no converse theorem can ever be discovered. Nor is
DC2 proven STRICTLY stronger than JC2. Park an unproductive Weyl route for
lack of an independent producer, not for a false logical impossibility.

For completeness, let F=(P,Q) and Psi(x,z)=z dot F(x), x,z in C^2.
Then grad Psi=(DF(x)^T z,F(x)) and det Hess Psi=(det DF)^2. If an independent
theorem gave a polynomial inverse H for this gradient, the x-components of
H(0,t) give a polynomial inverse of F: every preimage of (0,t) has z=0
because DF is invertible. Both compositions follow. This is a legitimate
sufficient adapter, not a new proof and not permission to assume HC4.

Primary references: BKK, arXiv:math/0512171, introduction and Theorem 1;
Adjamagbo–van den Essen, Acta Math. Vietnam. 32 (2007), pp.205–206.

## 10. A new, definite D0/22 error, and the part that survives

The live packet D0/22 has fields E=C(F,G) subset K=Frac(R_n) subset L=C(x,y),
with L/K cyclic Galois. Every sigma in Gal(L/K) fixes K pointwise, hence
fixes E pointwise. Its Section 6 claim that the decoder group need not
preserve E, and that a surviving pair must break this symmetry on E, is
false. Normality of the composite L/E is a separate issue: a Galois top
extension does not make a field tower Galois over its bottom field.

Miyanishi, arXiv:1504.07179v1, Lemma 2.5.1 and the following paragraph,
support the separate pseudo-covering/Galois argument in Sections 2–4.
Subject to D0/21's source interface, this excludes Galois K/E and therefore
m=[K:E]=2. That argument does not use the false Section 6. Retain it at
its reviewed/imported scope; remove the invented symmetry-breaking target.

The decoder itself has an elementary universal check. Set

    u=x^n, q=x(1+x^n*y),
    r=sum_{j=1}^n binomial(n,j)x^(n(j-1))y^j.

Then q^n=u+u^2r and the three brackets are n times
(u^2, n*q^(n-1), 1+2ur). For any nontrivial nth root zeta of 1, the source
points (1,0) and (zeta,zeta^(-1)-1) have identical (u,q,r)=(1,1,0).
Thus an actual bracket-one pair in R_n would indeed decode to a polynomial
Keller collision. No such pair is produced here. Finite checks n=2,...,7
supplement, but do not replace, these binomial/chain-rule identities.

## 11. U4: separate a permutation test from filling the actual source

A meridian's fixed points include missing unramified sheets as well as
retained sheets; tag these separately. Transitive finite permutation
representations can be enumerated at bounded mu. They do not by themselves
verify the normal-generation condition in the INFINITE subgroup H of the
curve-complement group. Checking only the image of H under rho discards
ker(rho). Use Reidemeister–Schreier presentations and actual relators;
abelianization is a necessary filter, not proof of triviality. Do not claim
a universal decision procedure for all such normal closures.

A topological survivor is not a polynomial Keller example. A proof for k=1
is not a proof for arbitrary component count. The phrase 'local monodromy
prescribed by the source compactification' must become explicit data before
an exhaustive computation is claimed. Budget this as a distinct bounded
experiment, not a replacement endpoint already known to be easier.

## 12. Verification receipt

`check_controls.py` was executed with Python 3.13.5 and SymPy 1.14.0. It
checks E1 algebraic elimination; F_{m,a} characteristic traces and RH*
bookkeeping for m=2,...,9; derivatives through order 11; pure-pole lower
trace controls for degrees 2,...,7; and decoder identities for n=2,...,7.
It does not execute the repository gate, prove E2's source adapter, enumerate
cusp representations, or provide an independent mathematical review.


## 13. Late primary-literature correction: the proposed cusp is already excluded

The concurrent `docs/reviews/ed7c4-audit-20260920.md` pointed to Nguyen Van
Chau, *A remark on Vitushkin’s covering*, Acta Math. Vietnam. 24 (1999),
109–115. This audit independently opened the primary seven-page paper,
read Theorem 1.1 and its proof, and inspected the theorem and budget pages.
Primary text: https://math.ac.vn/uploads/files/9901109.pdf .

Theorem 1.1 assumes a polynomial plane Keller map and a curve Gamma
homeomorphic to C such that the restriction over its complement is an
unbranched covering; it concludes bijectivity. If the entire nonproper
locus were the cusp x^2=y^3, its polynomial parametrization t -> (t^3,t^2)
is a homeomorphism from C, and the actual complement map supplies the
covering hypothesis. Thus that cusp is already impossible at every degree.
The same observation covers the coprime quasihomogeneous unibranch curves
homeomorphic to C. It does NOT exclude every irreducible polynomial curve:
noninjectively parametrized curves and multiple-component loci remain.

Consequently U4's cusp experiment is only a calibration of a proposed
abstract-group model against a known-impossible polynomial configuration.
A surviving permutation representation would diagnose missing source
constraints, not furnish a polynomial counterexample passport. This is a
stronger correction than merely saying its finite computation is incomplete.
The primary paper also explicitly uses Orevkov's arbitrary-degree budget
(Lemma 2.3 cites Orevkov Lemma 4.2); it reinforces Section 1's prior-art
warning, rather than adding a second novel Euler mechanism.

## 14. Late E packet: raw infinity defect is not the distinguished scalar

At the final substantive pin, logarithmic-transport/03 is AUTHOR-PROOF,
not independently certified here. Its full statement and argument were
read. It claims the exact equivalence between raw whole-space stability
of the normalized density connection and affine velocity, including the
(r,m)=(3,1) resonance. It also gives an all-odd-degree localized control:
a nonzero infinity-defect vector can project to zero under Lambda while a
bounded correction exists on the entire trace-zero sector. The scalar is
an exact projection of the full defect, not the same object.

No strategy should treat 'one bad infinity coefficient' or a large stable
kernel as a contradiction. After independent review, target the actual
NONZERO-residue source quotient, or a genuinely independent constraint.
This packet refines the next experiment; it does not establish source
vanishing or turn its localized example into a plane Keller map.


## Final read at 6ed5a892

A final connector refresh reached
`6ed5a892850f6a5f0c42d879224617e26c17681d`, seven commits beyond the previous
substantive pin. The complete changed PLAN was read and reconciled. E03's
new Luna review is INDEPENDENT-PASS-WITH-SCOPE; the scoped infinity criterion,
scalar projection and kernel control should no longer be called unreviewed.
Their actual-source vanishing producer is still open.

C0 transport/10 was read for its repair statement: the old nonprojectable
Hamiltonian residue operator omitted c*Delta_qq. The normalized density
connection is not refuted. C0/11 was read in full at AUTHOR-PROOF scope. It
claims bounded representatives for all compact classes and same-value
cancellations, leaving a d-2 residue quotient whose horizontality is NOT
proved. The revised task is to review that new adapter and attack the
remaining nonflat residue quotient, not to recreate a compact-class basis.

D0's newest review/constructor arrivals were identified through the live
comparison and PLAN. Their full proofs were not all re-audited in this
session. The graph migration/installer remains guarded against still later
concurrent changes; it does not overwrite these arriving files. No remote
commit or push was performed by this session.