# Fixed-field-degree node amplification and the exact curve-restriction theorem

26 September 2026. AUTHOR PROOFS; independent mathematical review required.
Read base: 64b8d24ec9b478138f3d3916d8f1fdee30d1ffd0.
Universal target: U2. Consumer: W16_SCOPE_ASSEMBLY.
Existing owner: W16_GLOBAL/boundary/same-source-image-capacity.
No worker is launched; no shared graph, queue, or scheduling state is changed.

## 0. The quantified gain and the remaining gap

This is not a W16/JC2 proof. It proves a stronger counterexample reduction:

> If a complex plane Keller counterexample F of FIELD degree m exists, then
> for every N there is a genuine polynomial Keller counterexample K_N of
> FIELD degree m^2 with one actual ramified boundary image containing at
> least N distinct ordinary nodes in the affine target.

The source polynomial degree may grow with N; it is never identified with m^2.
The same selected ramification index, residue degree and derivative content
are retained. The complete W, E and V budgets from the previous packet also
stay fixed, not merely their ratios. All maps are constructed on actual plane
sources using polynomial automorphisms and composition, not by specifying an
abstract branch diagram and assuming source realization.

Two ingredients strengthen or remove interfaces in the preceding packet:

1. For ANY complex plane etale map H and ANY plane curve Gamma normalized by
   A1, the induced map between the A1 normalizations of Gamma and H(Gamma)
   has degree ONE. The prior variable d_j(H) is always 1 at this scope.
2. BGV Corollary 11.4 supplies the complete smooth-disjoint-A1 boundary
   hypothesis used by the previous finite-point formula, with no isolated
   omitted points, for the actual finite normalizer.

A bound on the number of such affine nodes depending only on FIELD degree
would now imply JC2. No such bound is proved here. Equivalence to an unproved
bound is not proof of the bound or evidence of a calibrated distance to JC2.
The explicit construction, rather than that restatement, is the new mechanism.

Globality:
- kind: theorem
- claim: Etale restrictions to polynomial curves have normalization degree
  one, and a counterexample produces arbitrarily many affine ordinary nodes
  on a ramified boundary image at one fixed field degree.
- quantifiers: All complex plane Keller maps, all primitive A1-normalized
  plane curves, and every finite integer N, without a polynomial-degree bound.
- gain: Remove the restriction-degree ambiguity and the growth of field degree
  from this particular geometric amplification. All source maps are explicit.
- failure: A nonprimitive curve parameter, a non-etale outer map, an omitted
  point of a target fibre, or an assumed node bound invalidates the consequence.

## 1. Notation and the actual boundary dependency

For a Keller map F:X=A2_C -> T=A2_C, let

    R_F=C[F_1,F_2] subset S=C[x,y], mu_F=[Frac S:Frac R_F],
    Y_F=Spec A_F, A_F=integral closure of R_F in Frac S.

The actual Zariski-main construction gives X open in Y_F and pi_F:Y_F->T
finite, with pi_F|X=F. The surface is connected, affine and normal.

External input [BGV]: A. Borisov, O. Gabber and A. Vasiu, arXiv:2609.05746v1,
"On endomorphisms of affine spaces and the Jacobian problem", Corollary 11.4,
printed p.55 (PDF index 54). Its hypotheses are a connected affine normal
surface over an algebraically closed field containing A2 as a nonsurjective
open immersion. It asserts that every connected component of the complement
is irreducible and isomorphic to A1; each union with the original plane is an
open affine surface. Each such boundary curve meets at most one ambient
singular point.

Apply this to the ACTUAL Y_F. If its complement is nonempty, the complete
complement is a finite disjoint union of smooth curves M_i=A1. There are no
isolated omitted points. Ambient singularities of Y_F are not declared absent.
This supplies exactly hypothesis (H) of amplification-point-defect-20260926.md,
rather than substituting normalizations for possibly singular boundary curves.

Every Gamma_i=pi_F(M_i) has normalization A1: the finite map from M_i=A1
makes its normalization rational, and a finite map from A1 to a smooth affine
curve allows only one omitted point on that curve's projective completion.
The coefficients e_i and f_i denote actual normal ramification and residue
field degree for pi_F. They are not chart exponents or Kummer degrees.

The BGV statement and its displayed proof were read in the primary PDF. This
is consumption of an external theorem, not an independent reproof of the
whole BGV paper. Its exact adapter remains a review item.

## 2. Etale maps cannot cover an A1 normalization nontrivially

THEOREM 2.1. Let H:A2_C->A2_C be etale, and let Gamma be an irreducible closed
curve with normalization nu:A1->Gamma. Put Gamma'=closure H(Gamma). Then
Gamma' has normalization A1, and the induced finite map

    h:Gamma^nu=A1 -> (Gamma')^nu=A1

is an isomorphism. In particular [C(Gamma):C(Gamma')]=1.

Proof. H is quasi-finite, so Gamma' is a curve. The composition H nu is a
nonconstant polynomial parametrization. It is finite onto its image: choose
a nonconstant output p(t); C[t] is finite over C[p(t)] and hence over the
intermediate ring generated by both outputs. Its image is closed. The smooth
projective model of the image field is P1 by Luroth, and finiteness allows
preimages of any omitted point only at the single source point infinity.
The target normalization is therefore A1, and h is a nonconstant polynomial.

The crucial extra input is that h is etale at EVERY finite parameter.
To see this algebraically, set Z=H^(-1)(Gamma') with its reduced structure.
It is an etale base change of Gamma'. Normalization commutes with etale base
change, so

    Z^nu = Z times_(Gamma') (Gamma')^nu.

The right side is normal (it is etale over the smooth curve (Gamma')^nu),
and is finite birational over Z. On the normalization component belonging
to Gamma the induced map h to (Gamma')^nu is therefore etale. See [Stacks]
03GV for normalization under smooth, hence etale, base change.

Equivalently, the complex analytic inverse function theorem makes H a local
ambient isomorphism at every point of Gamma. It sends each individual reduced
curve branch isomorphically to its image branch. Their NORMALIZATION parameters
are thus related by a local isomorphism, even at a cusp or a multibranch point.
This shows directly that h has no finite ramification; it does not assume
that the embedded image curve is smooth.

Since h is a polynomial over C, a nowhere-vanishing derivative is a nonzero
constant. Therefore deg h=1. QED.

The theorem does NOT say H|Gamma is pointwise injective. Distinct source points
may become distinct branches of one target singularity. It excludes only a
nontrivial covering of the NORMALIZATION. It also does not apply to the map
M_i->Gamma_i in the finite normalizer, which is ramified in the ambient surface.
Consequently it does not force f_i=1 for every missing prime.

Primitive normalization is essential. The parametrization (t^4,t^6) already
covers its cusp normalization with degree two under the identity plane map.
Characteristic zero is essential: in characteristic p, (x,y)->(x^p-x,y) is
etale and covers the normalization of y=0 with degree p. The critical map
(x,y)->(x^2,y) is a characteristic-zero countercontrol when etaleness is dropped.

## 3. Consequences for the complete finite-point budgets

Retain the definitions of the preceding source-capacity packet:

    W(F)=sum_i e_i*f_i,
    E(F)=sum_i sum_(z in M_i) [ell_pi(z)-e_i*k_i(z)],
    c(Gamma)=1+deg gcd(gamma_1',gamma_2'),
    V(F)=sum_i e_i*f_i*c(Gamma_i).

Here gamma is a primitive normalization parametrization; k_i(z) is the local
degree M_i->Gamma_i^nu; ell_pi is the complete local fibre length. By section 1
there is no extra isolated-point sum for an actual complex plane source.
The previous finite-point proof gives

    mu_F-1=W(F)+E(F), E(F)>=0.                            (1)

This proof used finite flatness of the normal surface over the regular target,
local degree conservation and Euler integration on the full smooth boundary.
It must retain its independent review; section 1 discharges its stated boundary
hypothesis, not its whole proof by assertion.

For any etale H and primitive gamma, Jac(H)(gamma) is an invertible matrix over
C[t]. Thus it preserves the derivative ideal. By Theorem 2.1 the normalization
parameter change is affine, so

    c(H(Gamma))=c(Gamma), d_j(H)=1.                       (2)

For C=H o G, the normalization tower partitions its missing generic primes into
those above the outer H boundary and the closures of the inner G boundary.
The former contribute mu_G W(H), by the complete DVR sum of ramification times
residue degrees. The latter have unchanged e and, by (2), unchanged f. Hence

    W(H o G)=mu_G W(H)+W(G),
    E(H o G)=mu_G E(H)+E(G),
    V(H o G)=mu_G V(H)+V(G).                             (3)

The E identity also follows by substituting (1) and mu_C=mu_H mu_G. These
are exact specializations of the previous packet. In its actual complex
Keller setting the subtraction sum e_j*f_j*(d_j(H)-1) is IDENTICALLY ZERO,
not an unforced source term that might be made large. Do not launch further
work trying to force d_j(H)>1 for these A1-normalized image curves.

For an inserted polynomial automorphism alpha, mu_alpha=1 and W=E=V=0.
Thus all three complete budgets for H o alpha o G are independent of alpha.
No equality (3) is asserted for arbitrary non-Keller control maps.

## 4. Explicit simultaneous point and first-jet interpolation

LEMMA 4.1. Given distinct points p_1,...,p_s and distinct points q_1,...,q_s
in C^2, and arbitrary matrices J_i in SL_2(C), there is a polynomial
alpha in Aut(A2_C), det Jac(alpha)=1, with

    alpha(p_i)=q_i, Jac(alpha)(p_i)=J_i for every i.      (4)

Proof. First apply a common determinant-one linear coordinate change V so
both coordinate projections are distinct on both point sets. One explicit
one-parameter choice is

    V(k)=[[1,k],[k,k^2+1]].

For a nonzero point difference (a,b), the two projected differences are the
nonzero polynomials a+k*b and k*a+(k^2+1)*b. Each pair excludes at most three
values of k. For two sets of s points, at most 3*s*(s-1) values are excluded.
Thus a suitable k exists, even among that many plus one distinct integers.

Work in these transformed coordinates. Write source points (a_i,b_i), target
points (a_i',b_i'), and choose distinct intermediate values c_i. Three shears
with Lagrange-interpolated polynomials do the value interpolation:

    (x,y)->(x,y+f(x)),       f(a_i)=c_i-b_i;
    (x,y)->(x+g(y),y),       g(c_i)=a_i'-a_i;
    (x,y)->(x,y+l(x)),       l(a_i')=b_i'-c_i.

Their derivatives at the points are some matrices K_i in SL_2. It remains to
compose with an automorphism fixing all target points and having prescribed
correction matrices C_i=(V J_i V^-1) K_i^-1.

Write U(a)=[[1,a],[0,1]], L(b)=[[1,0],[b,1]]. Choose one lambda such that the
lower-left entry of A_i=C_i L(lambda) is nonzero for every i. Each i excludes
at most one lambda. Put b_i=A_i,21, a_i=(A_i,11-1)/b_i and d_i=(A_i,22-1)/b_i.
The determinant-one identity gives

    C_i=U(a_i)L(b_i)U(d_i)L(-lambda).                   (5)

Realize each U factor simultaneously by a horizontal shear with f(y_i)=0 and
f'(y_i) equal to the desired upper entry; realize each L factor by a vertical
shear with g(x_i)=0 and g'(x_i) equal to the lower entry. Hermite interpolation
supplies these polynomials because the relevant coordinates are distinct.
All points stay fixed at each of these four steps. Finally conjugate by V.
Every map is polynomial with a polynomial inverse obtained by reversing and
negating shears; its determinant is one. This proves (4). QED.

This is finite interpolation on complete polynomial automorphisms. It does not
replace the source by a formal jet. Polynomial degrees are allowed to grow.

## 5. Fixed-field-degree amplification of actual ordinary nodes

THEOREM 5.1. Let H,G be complex plane Keller maps, with mu_H>1, and let M be
one ACTUAL ramified missing prime of G. Let Gamma=pi_G(M), e=e_G(M), f=f_G(M).
For every N>=1 there is a determinant-one polynomial automorphism alpha_N
such that K_N=H o alpha_N o G has an actual ramified missing prime M_N with

    mu_(K_N)=mu_H*mu_G,
    e_(K_N)(M_N)=e, f_(K_N)(M_N)=f,
    Gamma_N=pi_(K_N)(M_N)=H(alpha_N(Gamma)),
    c(Gamma_N)=c(Gamma),                                (6)

and Gamma_N has at least N DISTINCT AFFINE ORDINARY NODES.

Proof. Choose N distinct target points a_i in the dense finite-etale locus of
H of degree mu_H. This locus exists by the actual finite-normalizer factorization;
avoid its branch and nonproper images. Every fibre H^-1(a_i) consists of
mu_H distinct actual source points. Choose two, p_i^+ and p_i^-, in each fibre.

Choose 2N distinct smooth points z_i^+,z_i^- on Gamma. For EVERY remaining
point r in the complete fibres H^-1(a_i), choose an additional distinct source
point w_r OUTSIDE Gamma. The total two lists have N*mu_H distinct points.

Use Lemma 4.1 to send z_i^+ to p_i^+, z_i^- to p_i^-, and each w_r to r.
Choose the first jets at z_i^+ and z_i^- so the images of their nonzero curve
tangents under Jac(H)(p_i^+) Jac(alpha)(z_i^+) and the minus analogue are,
respectively, (1,0) and (0,1). This is possible in SL_2 because Jac(H) is
invertible and SL_2 acts transitively on nonzero vectors. The other first jets
can be any determinant-one matrices.

Now alpha_N(Gamma) meets the COMPLETE fibre H^-1(a_i) at exactly the two selected
points, both smooth on that curve. Indeed every other point r of the fibre has
its unique alpha_N-preimage w_r outside Gamma. This exclusion of other fibre
points is what licenses an ORDINARY NODE claim, rather than only two branches
among an unspecified larger number.

H is a local analytic isomorphism at the selected points. The two resulting
image branches at a_i are smooth with independent tangents. By Theorem 2.1
H on alpha_N(Gamma) is finite and birational on normalizations. There are no
additional branches arriving from infinity: the normalization map A1->Gamma_N
is finite. Its fibre over a_i has exactly the two selected parameters. Thus
Gamma_N has an ordinary node at a_i. All a_i are distinct.

It remains to verify that this is an ACTUAL missing image of K_N, not just a
curve drawn inside its target. Put L=H o alpha_N, and use three distinct planes
X2 --G--> X1 --L--> X0. In the actual pullback field tower, let Y_K->Y_L be
the finite map between the normalizations of X0. Normalization restricted to
the open source X1 of Y_L gives

    (Y_K->Y_L)^-1(X1)=Y_G.

The closure of M in Y_K is therefore a missing height-one prime M_N with the
same local DVR at its generic point. The outer map L is etale along the actual
source curve Gamma, so the normal ramification index e is unchanged. The
residue extension multiplies by the generic restriction degree of L on Gamma,
which is one by Theorem 2.1. This proves the e and f assertions. The finite
map Y_K->X0 has closed divisor images, giving Gamma_N exactly. Formula (2)
proves the derivative-content assertion. Actual field degrees multiply and
alpha_N has field degree one, proving the first assertion of (6). QED.

Every K_N has one genuine original source A2. Its entire other boundary is
retained as that of its own finite normalization. This is a reduction between
different hypothetical sources, not extra primes/coefficients attached to the
unchanged normalizer of G. The original output supports and delays are NOT
transported to K_N by assumption.

## 6. The new universal endpoint and the still-unproved bound

A hypothetical counterexample F has mu_F=m>1 and, by the reviewed ramified-prime
selector, an actual ramified missing prime. Set H=G=F in Theorem 5.1. Then

    mu_(K_N)=m^2, J(K_N)=J(F)^2,
    W(K_N)=(m+1)W(F), E(K_N)=(m+1)E(F),
    V(K_N)=(m+1)V(F),                                  (7)

while one of its ramified images has at least N affine ordinary nodes.
All quantities in (7) are independent of N. This is not the earlier n-fold
iteration, whose field degree grows like m^n. Here only the degree of the
interposed POLYNOMIAL AUTOMORPHISM is allowed to grow.

COROLLARY 6.1. Suppose that for each positive integer d there is a finite B(d)
such that every ramified boundary image of every complex plane Keller map of
field degree d has at most B(d) affine ordinary nodes. Then JC2 holds.

Proof. Given a hypothetical F, choose N>B(m^2) in (7), contradiction. QED.

The condition is also a consequence of JC2 (take B=0), so this is an equivalent
boundedness endpoint, not an independently proved estimate. A bound depending
on polynomial degree is NOT sufficient: that degree can grow with N. Nor may
one infer B(d) from finiteness of the node set of each single curve; uniformity
across all same-field-degree sources is precisely the missing theorem.

The construction also keeps the singularity type of each individual normalized
branch from Gamma, because both alpha_N and H are local ambient isomorphisms.
The added nodes are identifications of DISTINCT parameters. The number c counts
common derivative vanishing, not those identifications. This explains why (7)
does not detect them. Plane-curve arithmetic genus allows the growing node count
to be offset by growing curve degree and changing infinity singularities; no
fixed source-infinity divisor is asserted.

No bound B(d), global monodromy exclusion, or other contradiction with (7) has
been proved in this packet. U1, U2, U3, W16 and JC2 remain OPEN. The theorem does
not justify a numerical completion percentage or a claim that the remaining
bound is easy. The new gain is the full fixed-degree construction and the exact
removal of d_j>1, not a solution obtained by renaming the last obstruction.

## 7. Exact controls, provenance and review

The companion check_fixed_degree_geometry.py passed 139 exact assertions with
SymPy 1.14.0. It implements point/SL2-jet interpolation as an invertible shear
straight-line program and verifies values, derivatives, inverses and the ULU
factorization. A confluent-Vandermonde computation independently checks the
Hermite interpolant. No huge unexpanded program is mistaken for a formal map:
each step is an explicit polynomial automorphism with its explicit inverse.

The collision controls use (x^2,y) and (x^3-x,y), deliberately NON-Keller maps.
They are etale at the chosen preimages, so they test finite-point interpolation
and transverse branches. The cubic test includes the third fibre point and
checks its inverse lies outside the selected source line. They do not construct
a Keller counterexample or prove the global geometry by finite experimentation.
Nonprimitive cusp parameters and critical restrictions are separate falsifiers.

Review must reconstruct: the finite polynomial normalization map; etale base
change at every branch, including singular ones; exact point-and-jet interpolation;
exclusion of every unwanted point in each target fibre; the actual open in the
normalization tower; and preservation of normal e versus residue f. Check BGV's
complete-boundary hypotheses separately from the elementary curve theorem.
The first failed implication reopens its actual scope; no formal graph status
is changed by this author packet or by checker success.

Primary sources read on 26 September 2026:
- Borisov--Gabber--Vasiu, arXiv:2609.05746v1, Corollary 11.4, printed p.55;
  its full statement and displayed proof were inspected via the primary PDF
  and page image. https://arxiv.org/pdf/2609.05746v1
- Stacks Project, Lemma 37.19.2, tag 03GV, normalization under smooth base change;
  statement and proof read. https://stacks.math.columbia.edu/tag/03GV

The repository literature directory was checked first and contains no matching
BGV PDF. A local download was attempted but failed because the execution
container could not resolve the host; no local PDF copy or archival upload is
claimed. The primary web PDF was accessible and inspected. Bibliographic read
depth is not an independent review of the BGV theorem or a novelty audit.

The curve restriction and polynomial interpolation methods are classical in
character. No priority claim is made for their general statements. The exact
counterexample/normalizer adapter and the fixed-field-degree use are proved
above, rather than inferred from an unrelated nonproper-set component count.
