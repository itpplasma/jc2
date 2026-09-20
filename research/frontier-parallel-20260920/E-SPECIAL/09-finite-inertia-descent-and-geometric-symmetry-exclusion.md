# E-SPECIAL 09: finite inertia descends EVERY geometric pointed symmetry

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**. No CAS,
repository gate, Lean run, or independent-review execution is asserted.

Initial continuation main: `bd97494aaccfab5645367f86e6c9a0bdb5bde9fa`.
Note 08 commit: `2113d67cd7ebc94615863a04a1de3bef66078959`, blob
`f3c4e4bac261f454afa23dad2695f2714ddd059e`.
Pre-write main, refreshed twice: `d98ef466c83b52e9cf5dd1ef390681ccaf93be5e`.
The intervening commit changes instructions and integrates reviews, including
note 05's localized control; current AGENTS, PLAN and workflow were reread.
It does not change the proof of note 08 or the reviewed note 06 consumer.

## 0. Quantified result

Let F=(P,Q):U=A^2_C -> A^2_(t,q) be a polynomial Keller map with J(P,Q)=1.
Fix P,Q BEFORE constructing its generic curve. Assume:

* every closed P-fiber is irreducible;
* the COMPLETE nonproper-value locus D_F is finite over A^1_t;
* the smooth projective completion C/k of the actual generic P-fiber,
  k=C(t), has genus g>=2.

Let S=C minus U_eta be the COMPLETE reduced affine boundary, and set

    H=Aut_kbar(C_kbar,S_kbar).

These automorphisms need NOT initially be defined over k, and the geometric
unit group is NOT assumed constant.

**Theorem GD (geometric descent).** Every element of H is defined over k
and extends to a polynomial automorphism of the ORIGINAL plane preserving P.
For its root of unity a and the polynomial centroid zeta of the complete
finite omitted-value set, its target action is

    (P,Q) -> (P,a Q+(1-a)zeta(P)).                      (GD)

All finite values, including rational special fibers and ramified splitting
values, are covered by the proof.

**Corollary GE (geometric symmetry exclusion).** Under these source
hypotheses,

    Aut_kbar(C_kbar,S_kbar)={1}.                        (GE)

Indeed a nonidentity element descends by GD and gives a polynomial inverse
by the reviewed fixed-line consumer; an inverse makes the P-fibers affine
lines, contradicting g>=2. Equivalently, producing ANY nonidentity geometric
pointed symmetry for the reduced high-genus source is now sufficient for the
inverse: separate k-rational descent is no longer an open hypothesis.

This is a strictly larger symmetry sector than note 06. It does NOT assert
that all high-genus curves or all reduced Keller survivors have a symmetry.
It does NOT remove actual boundary preservation from the hypothesis.

## 1. The finite geometric group and its polynomial target action

For a smooth projective curve of genus at least two in characteristic zero,
Aut(C_kbar) is finite. One justification uses its separated finite-type group
scheme: its tangent space is H0(T_C)=0 since deg T_C=2-2g<0, and in
characteristic zero the group scheme is smooth. Thus it is zero-dimensional
and finite. A subgroup preserving S is finite as well.

Choose one finite Galois extension K/k over which all points of H and all
points of S are defined. Put G=Gal(K/k). Geometric integrality makes

    L_K=L K, L=C(x,y),       Gal(L_K/L)=G.

The Galois action on H is conjugation. Note 08, GDR/GDC, proves for EVERY
h in H, despite possible new units on U_eta,K,

    h(q)=a_h q+b_h,
    a_h in C^*, a_h a root of unity.

It uses the original unit group B^*=k^*, the norm of h(dq)/dq, and the exact
sum-of-squares identity for permuted boundary-divisor coefficients.

The actual nonproper locus is nonempty in the present high-genus setting.
Otherwise the original Keller map is finite etale over A^2 and has degree
one, contradicting g>=2. Its monic reduced equation is

    Delta(t,q) in C[t,q],     d=deg_q Delta>=1.

The roots are ALL finite omitted q-values, not merely branch values of an
arbitrary order. Set zeta=-[q^(d-1)]Delta/d. Since h preserves S and the
q-poles, its affine action permutes these values. The centroid therefore
forces

    b_h=(1-a_h)zeta(t) in C[t].                         (1.1)

All h and all their Galois conjugates consequently preserve the same
polynomial target algebra. Their source-field coefficients may still lie
in K. The following construction removes that last ambiguity.

## 2. Base change the ORIGINAL smooth source, without deleting any value

Let T be the normalization of A^1_t in K. Then T is a smooth connected
affine complex curve, and T->A^1 is a finite Galois cover with group G.
It may be ramified at finite t. Write C_T=O(T).

Use the ACTUAL fiber product

    U_T=U x_(A^1_t) T=Spec(C[x,y] tensor_(C[t]) C_T).

The Keller identity makes P:U->A^1 smooth: dP has no zero. Hence U_T->T is
smooth, U_T is a smooth complex surface, and it is normal. It is integral:
it is flat over T and its generic fiber is geometrically integral, so every
component dominates T and there is only one generic component. Every closed
fiber over s in T is literally U_(t(s)), smooth and irreducible. In particular
it is nonempty and reduced. We have not replaced U_T by a convenient
localization or modified the special fibers.

G acts on U_T through the second factor and fixes the original x,y. If an
inertia element i fixes a point s of T, then it is the identity on the
ENTIRE SCHEME fiber (U_T)_s: the residue field at s is C and the first factor
is unchanged. This statement is where retaining the smooth original fiber
product, rather than an unrelated normalization or resolution, matters.

## 3. Extend H through the same finite normalization over T

Let A be the integral closure of C[t,q] in L, X=Spec A, and retain the
actual open immersion U->X. Let M=X minus U. The map X->A^2 is finite.

Let A_T be the integral closure of C_T[q] in L_K, and X_T=Spec A_T. It is
the normalization of X x_(A^1) T. Normalization is finite here because these
are finite-type complex algebras. Over the open U x_(A^1) T the base change
is already normal by Section 2, so the normalization restricts to an
isomorphism there. Thus U_T is an OPEN subset of this same X_T.

For h in H, formula (1.1) shows h(C_T[q])=C_T[q]: h fixes K pointwise and
its affine q-action and inverse have polynomial coefficients. Integral
closure is intrinsic, hence

    h(A_T)=A_T.                                        (3.1)

It remains to prove h preserves U_T at every finite parameter, rather than
only its generic fiber. Write M_T=X_T minus U_T.

First, M_T is finite over T. It is contained in the inverse image of
D_F x_(A^1) T under the finite map X_T->T x A^1_q, and this inverse image is
finite over T because D_F->A^1 is finite.

Second, M_T has no isolated components. This uses that U_T is affine and
X_T is a normal surface. If z were an isolated missing point, choose a
neighborhood W of z meeting no other missing point or divisor. Finitely
many affine generators of O(U_T), restricted to W minus {z}, extend across
z by normal codimension-two extension. Their relations hold after extension
because they hold densely. They define W->U_T. Its composition with
U_T->X_T equals the inclusion W->X_T on W minus {z}, hence everywhere by
separatedness. This contradicts z being missing. Therefore the entire
closed boundary is a union of curves.

Every such curve is horizontal over T: a curve finite over T cannot be
contained in one zero-dimensional fiber. Consequently

    M_T=closure in X_T of its generic fiber.             (3.2)

At the generic fiber, H preserves exactly the complete omitted finite points:
the q-poles are separately preserved by the affine q-action, and the full S
is preserved by hypothesis. Combining (3.1) and (3.2) proves

    h(M_T)=M_T,       h(U_T)=U_T                          (3.3)

for every h in H. Thus H acts regularly on the original-source base change,
including every rational special fiber and every finite branch value of T.
No smoothness of the finite normalization X_T was assumed. Omitted e=1
sheets are included in M_T and in its generic-fiber preservation.

G also acts on U_T, and its conjugation on H is the original finite Galois
action. We have a finite semidirect action H semidirect G on U_T.

## 4. Torsion rigidity along an entire reduced fiber

**Lemma FR.** Let Z be an integral complex variety over a smooth curve T,
let s in T have a nonempty fiber, and let h be a finite-order automorphism
of Z over T. Suppose h restricts to the identity on the SCHEME fiber Z_s.
If the fiber is locally cut out by a nonzero base uniformizer z, then h=id.

Proof. Choose a point w of Z_s. It is fixed by h, so h acts on the
Noetherian local domain R=O_(Z,w), fixes z, and is identity modulo zR.
Let n be its order. Suppose inductively h(f)-f lies in z^r R for every
f in R, r>=1. Since h is identity modulo z and fixes z,

    h^n(f)-f = n(h(f)-f) modulo z^(r+1)R.

The left side is zero and n is invertible. Thus h(f)-f belongs to
z^(r+1)R for all f. Induction puts it in the intersection of every z^r R,
which is zero by the local Krull intersection theorem. Hence h is identity
on R and on its fraction field, therefore on the integral variety Z.

The induction is elementary: write h(f)=f+z^r b and add its n iterates;
each h^j(b) equals b modulo z. It does not presume analytic completeness or
algebraization of a formal group action. QED.

Finite order, base-uniformizer preservation, and identity on the scheme
fiber are essential. The controls in Section 8 separate them.

## 5. Every FINITE base inertia centralizes H

Fix s in T above a finite c in A^1 and let i be in its inertia group I_s.
For h in H form

    gamma=i h i^(-1) h^(-1).

Galois conjugation preserves H, so gamma lies in the finite group H. It is
an automorphism OVER T. Inertia i is identity on the fiber (U_T)_s, and h
maps that fiber to itself. Therefore gamma is identity on that whole scheme
fiber. Lemma FR applies and proves gamma=id. Thus

    I_s centralizes H                                  (5.1)

for EVERY s above EVERY finite base value, not just a selected nonsingular
or unramified subset.

Let N be the normal subgroup of G generated by all these inertia groups.
The finite quotient curve T/N has no finite ramification over A^1. It is
therefore a connected finite etale cover of A^1. Such a cover has degree
one. Here is an elementary Riemann--Hurwitz check, so no fundamental-group
identification is hidden in this step.

Compactify a connected degree m cover to a finite map of smooth projective
curves \bar T0 -> P1. It is unramified over A^1, and if b>=1 points lie over
infinity, tame ramification there totals m-b. Riemann--Hurwitz gives

    2g(\bar T0)-2=-2m+(m-b)=-m-b.

Since g>=0, m+b<=2. Hence m=b=1. The original cover is trivial. It follows
that N=G. Equation (5.1) consequently implies

    G centralizes H.                                  (5.2)

Ramification at infinity is fully accounted for by m-b. We did not erase a
finite bad value. Over a punctured base such as G_m this conclusion would
be false.

## 6. Descent to the actual polynomial ring

For R_U=O(U_T)=C[x,y] tensor_(C[t]) C_T, G acts only on C_T. Averaging over
the finite group shows

    R_U^G=C[x,y],                                      (6.1)

since C_T^G=C[t]. In detail the Reynolds projection on the tensor product
is identity tensor the Reynolds projection on C_T, and its image is the
embedded original C[x,y]. Finite flatness of C_T over C[t] makes that
embedding faithful.

By (5.2), every h preserves these invariants. It therefore descends to a
polynomial automorphism of the ORIGINAL plane, with inverse descending in
the same way. It fixes P and has target action (GD). The descended action is
faithful: if it is identity on L and h already fixes K, it is identity on
L_K=L K. This proves GD.

This closes both obstructions that were separated in note 07: once a
geometric field lift preserves the ACTUAL complete boundary, neither an
extension of its field of definition nor any finite parameter produces a
remaining descent obstruction. It does not make an arbitrary branch-value
symmetry lift or remove the boundary-preservation test.

## 7. Inverse consumer and four identities

For completeness, the final consumer is the already reviewed one from
note 06. If a descended h is nonidentity, its finite cyclic action on A^2
is polynomially linearizable. In polynomial coordinates (u,v), invariance
of P and dP at the fixed origin forces eigenvalue 1. A nonidentity finite
matrix in characteristic zero therefore has the form

    (u,v) -> (u,rho v),       rho !=1.

In these coordinates P_v(u,0)=0. Since dP never vanishes, P_u(u,0) never
vanishes. It is a one-variable polynomial, hence a nonzero constant, and
P(u,0)=alpha u+beta. Therefore F restricted to the actual line v=0 is
injective. Gwozdziewicz's Theorem 1.1 applies to this polynomial Keller map
and supplies a polynomial inverse.

More explicitly let theta:A^2_(u,v)->U be the linearizing polynomial source
isomorphism, Ftilde=F composed with theta, and Gtilde its polynomial inverse.
Then G0=theta composed with Gtilde satisfies separately

    G0_1(P(x,y),Q(x,y))=x,
    G0_2(P(x,y),Q(x,y))=y,
    P(G0_1(t,q),G0_2(t,q))=t,
    Q(G0_1(t,q),G0_2(t,q))=q.

If F=tau composed with F_original for the stored target automorphism tau,
then G_original=G0 composed with tau; substituting in both compositions
proves the same four identities for the original input. No formal inverse
or rational inverse is substituted for this polynomial consumer.

An inverse makes C=P1 and its affine fiber A1, contradicting the g>=2
hypothesis. Hence H is trivial, proving GE.

## 8. Controls and exact limits

**Infinite-order fiber-trivial actions.** On A^2_(z,w) over A^1_z, the
nonidentity automorphism (z,w)->(z,w+z) fixes the central fiber pointwise.
It has infinite order. Thus identity on one fiber alone does not prove
Lemma FR; the finiteness of H is load-bearing.

**Reduced fiber versus scheme fiber.** The involution (z,w)->(-z,w) over
t=z^2 is identity on the reduced central fiber z=0 but not on the scheme
fiber z^2=0. It is nontrivial of order two. This is why the smooth original
P-base change and the scheme-fiber statement cannot be replaced by a reduced
support calculation on an arbitrary singular or multiple-fiber model.

**Deleting finite base values.** The map G_m_s->G_m_t, t=s^n, is a
nontrivial finite etale cover for n>1. The inertia-generation argument over
A^1 would fail if t=0 were deleted. Our cover T includes every finite value
and its compactified Riemann--Hurwitz calculation includes infinity.

**Actual boundary is indispensable.** The q=w^2 control with missing set
{0,1,i,-i} has lifts w->+/-i w of q->-q, neither preserving the missing
set. Its field lifts cannot enter Section 3. A normalization or branch locus
alone is not the whole source record.

**Original unit/source controls.** Note 08's anisotropic torus shows that
geometric units may be nonconstant even when original units are constant;
the norm proof handles that possibility. The t=y^2-x^n localized E control
and note 05's literal-Jacobian-one cusp source have nonconstant ORIGINAL
units and are not polynomial planes. Their finite symmetries do not
contradict GE. On the full plane the first control also has a critical
point, so its ramified base change need not be the smooth U_T used here.

**Positive Keller control.** P=x,Q=y has genus zero, so it is not excluded
by GE. Its generic affine curve has infinite automorphism group. A generic
involution y->-y+1/x need not extend, consistent with the absent high-genus
and nonempty-centroid hypotheses. We have not asserted that every generic
symmetry of an automorphism extends.

**No symmetry producer.** A high-genus pointed curve may have trivial
geometric automorphism group. Hyperellipticity of the unpointed curve alone
does not guarantee that its involution preserves all actual punctures.
Neither the existence of algebraic q-flow correspondences nor affine
symmetry of Delta supplies a field automorphism preserving the boundary.

## 9. Primary inputs and read depth

* Stacks Project, Section 109.7, tag 0DST, especially Lemma 109.7.4:
  https://stacks.math.columbia.edu/tag/0DST
  Primary HTML statement and tangent/derivation argument read in this run.
  Applied to the smooth projective genus>=2 curve; negative tangent degree
  is checked above. No claim about finite groups for an unmarked rational
  curve is imported.
* Stacks Project, Section 53.2, tag 0BXX, Theorem 53.2.6 and Lemma 53.2.9:
  https://stacks.math.columbia.edu/tag/0BXX
  Primary HTML read for the smooth projective curve/function-field and
  scalar-function adapters. Characteristic zero and geometric integrality
  are retained throughout.
* Stacks Project, Section 53.12, tag 0C1B:
  https://stacks.math.columbia.edu/tag/0C1B
  Primary Riemann--Hurwitz statement read. The finite cover used in Section 5
  is between smooth projective complex curves and is tame; the entire
  infinity ramification is m-b.
* Kraft--Russell, Families of Group Actions, Generic Isotriviality, and
  Linearization, arXiv:1204.3196v1, Section 3, Lemma 2:
  https://arxiv.org/html/1204.3196v1
  Primary statement and proof reread. Taking its parameter variety to be a
  point and G finite cyclic gives precisely the two-dimensional polynomial
  linearization used here; no higher-dimensional extension is used.
* Gwozdziewicz, Injectivity on one line, arXiv:alg-geom/9305008v1,
  Theorem 1.1:
  https://arxiv.org/pdf/alg-geom/9305008
  Both pages were read and visually inspected in this run. The required
  algebraically closed characteristic-zero field, polynomial Keller map,
  and an actual affine line with injective restriction are all supplied in
  Section 7. This is a classical inverse consumer, not a new inverse theorem.

The finite-normalization/open-embedding input and original source units are
those already used by reviewed note 06. The new norm-rigidity input is
AUTHOR-PROOF note 08, not independently passed by reuse here. The source
base-change extension, inertia centralization and descent are proved above.
No unreviewed E-GENERIC jet-vanishing theorem is assumed.

## 10. Remaining gap and finite review contract

The first remaining universal gap is producing a nonidentity GEOMETRIC
boundary-preserving automorphism, or one of the separate complete/partial
lift or polarized-isotriviality hypotheses, for every reduced high-genus
Keller survivor. This note supplies none of those producers.

It does remove the previously separate hypothesis that a supplied pointed
symmetry be defined over C(P), and proves an actual all-finite-value source
descent rather than merely proposing one.

Fresh Luna obligations: verify note 08 independently; rebuild the smooth
integral U_T and its inclusion in the normalized finite base change; check
boundary purity/horizontality and all e=1 sheets; prove Lemma FR directly;
check the finite semidirect group and inertia commutator on the scheme
fiber; verify inertia generation using the full A1 and the infinity count;
check invariant-ring descent and faithfulness; and replay the fixed-line
four-identity consumer and every control. A repair of a load-bearing step
requires a fresh subsequent review. No review or gate receipt is asserted.
