# Two parallel blocks give cyclicity; the quartic reduction needs no primitivity

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF; independent topology/algebra review required.
Consumer: the canonical conductor dichotomy, C/269, and the decomposable-p
residual. This is a complementary continuation of the conductor assignment,
not a takeover of torsion/46's upstairs covering construction.

Pre-write main: 13e87c646000af90f7bcdd8a1992e1718b81c684, refreshed from
b20b69db92e750dfa46688e386759a8cd7a345d4. Concurrent deep-infinity,
root-of-unity and T123 changes were inspected and preserved. This proof
does NOT assume that a pulled-back Keller source is an affine plane.

## 1. A different universal-space consumer

Distinct slopes are necessary for the SPECIFIC general-position certificate
of C/193--194, and that criterion is not being changed. They are not
necessary for universal cyclicity when a monodromy loop exchanges two
parallel families. The two-family arrangement has a product fundamental
group before the base loop is restored; that loop forces the two commuting
factor images to coincide.

**Two-block theorem.** Let p,q,m be polynomials, p monic, with

    C(p,q)=C(t),      [C(p,m):C(p)]=2.

Define the full one-parameter incidence complement

    Y={(tau,u,v) in C^3:
       (u,v) is not in image(t -> (p(t),q(t)+tau*m(t)))}.

Then pi1(Y)=Z. No coprime-degree, primitive-monodromy or source assumption
is needed for this UNIVERSAL-space statement. The birationality and
quadratic intermediate-field assumptions above are essential interfaces.

## 2. The literal slice is a product of two punctured lines

Put K=C(p), E=C(t), r=[E:K]=deg p, and F=K(m). Then r=2k, where
k=[E:F]. On a suitable squarefree fibre p=u0, m takes exactly two distinct
values a,b, each on k roots. The values q(t_i) are all distinct because
K(q)=E. Exclude the finite branch/discriminant sets for these conditions.

On the plane u=u0 the removed incidence curve is exactly the union

    v=q(t_i)+a*tau      for i in block A,
    v=q(t_j)+b*tau      for j in block B.

The affine change

    X=v-a*tau,        Z=v-b*tau

is invertible, since a!=b. Consequently the complement of this slice is

    (C minus {q(t_i):i in A}) x (C minus {q(t_j):j in B}),

with fundamental group H=F_k x F_k. This is an explicit coordinate
isomorphism, not an abstract product-group fingerprint or an application
of a product theorem to an unverified target curve.

Choose the fibre tau=0 and a base point v0 outside all punctures.
Its meridian around q(t_i) maps into the first factor if i is in A and
into the second if i is in B. In the other factor it is a conjugate of
a small loop about a point that was not removed, hence is nullhomotopic.
For each factor, forgetting the other punctures maps the relevant
meridians onto a generating set. Thus the two blocks are marked factor
subgroups in THIS common fibre frame.

## 3. The slice surjects onto the universal group

The defining resultant

    f(tau,u,v)=(-1)^r Res_t(p(t)-u,q(t)+tau*m(t)-v)

is monic in v. Its discriminant is not identically zero, since the fibre
at (tau,u)=(0,u0) has distinct q-values. On the discriminant complement
of the affine base C^2_(tau,u), Y is a punctured-line bundle.

The positive real root-bound section

    v=2+sum |a_j(tau,u)|,
    f=v^r+a_(r-1)*v^(r-1)+...+a_0,

extends over the ENTIRE base and avoids the resultant. Base loops lifted
by this section therefore die in Y. A loop in Y can be perturbed off the
inverse image of the discriminant (complex codimension at least one).
The bundle exact sequence then shows that the chosen generic fibre group
surjects onto G=pi1(Y). This is the explicit monic fibre-surjection
argument compatible with C/125, not an inference from H1 alone.

Since that same fibre lies in the slice of section 2, H also surjects onto
G. Let N_A,N_B be the images of the two marked free factors. Then

    G=N_A*N_B as a generated group,   [N_A,N_B]=1,

and both N_A and N_B are NORMAL in G. Here the first equality means that
the two subgroups generate G; no assertion of a free-product is intended.
Equivalently G=N_A N_B because the subgroups commute.

## 4. One actual base loop fuses the commuting factors

The degree-r polynomial root cover has transitive monodromy. Its action
preserves the two blocks supplied by the intermediate field F, and is
transitive on those blocks. Hence a loop exchanges A and B. In fact the
full r-cycle at infinity exchanges them. It can be chosen in the u-plane
with tau=0, avoiding the finite p-, q- and m-discriminant sets.

Transport in this punctured-line bundle sends each fibre meridian to a
CONJUGATE of the meridian of the transported root. The conjugating paths
are words in the common fibre group, after lifting the base loop using
the root-bound section. The lift contracts in Y by section 3. Therefore,
in G, every original A-meridian is equal to a conjugate of a B-meridian,
and every original B-meridian to a conjugate of an A-meridian.

Normality is crucial: those conjugates still lie in N_B and N_A,
respectively. Thus N_A subset N_B and N_B subset N_A. Since they generate
G, N_A=N_B=G. Their already-established mutual commutation now gives

    [G,G]=1.

This step does not assume that conjugators are trivial or that merely
permuting an unbased graph supplies relations. It uses the actual base
loop in the same universal complement and the marked product slice.

The root-incidence map (tau,t) -> (tau,p(t),q(t)+tau*m(t)) is finite onto
its image, because t satisfies p(t)-u=0. Its image is a closed irreducible
hypersurface. The usual positive meridian/H1 calculation therefore gives
H1(Y;Z)=Z. As G has just been proved abelian, G=Z. This proves the theorem.

## 5. Canonical-family consequence, without changing the actual source

Let Gamma=(p,q) have the fixed coprime monic degrees 2<=r<s of the
canonical conductor construction, and let L=q+L0 be that FULL affine
space. Suppose m in L0 has [C(p,m):C(p)]=2.

The line q+tau*m lies in L. The two-block theorem proves that its universal
incidence complement has cyclic group. It contains a whole generic fibre
of the universal complement Y_L, so the same fibre-surjection argument
makes pi1(Y_L) a quotient of Z. The irreducible-incidence H1 calculation
makes that quotient Z, not a finite cyclic group.

The unchanged C/265--266 canonical member adapter then gives

    pi1(C^2 minus Gamma)=Z.

If Gamma is the COMPLETE reduced nonproper divisor of an actual plane
Keller map, the reviewed abelian-complement source consumer excludes it
in nontrivial source degree. No source is pulled back under p=P(g), no
new curve is assumed to be a Keller divisor, and no retained labels are
assigned to a hypothetical upstairs surface.

The hypothesis does NOT require a chosen polynomial right factor g itself
to be in I. For example, when p=P(g) with deg P=2, any direction
m=A(p)+B(p)g in L0 with B!=0 has exactly the required quadratic intermediate
field, even when g is not a legal conductor direction. Conversely mere
decomposability of p does not supply such an m in L0.

## 6. All quartic projections, including decomposable ones

Let r=4 and s>4 be odd, with the canonical I,L0,L above. Set

    F=C(p,L0) subset C(t),      h=[F:C(p)].

Then h is 1,2 or 4. If h=1, integrality over the normal ring C[p] gives
L0 subset C[p], hence canonical rigidity.

If h=2 and L0 is nonrigid, any direction outside C[p] generates F over
C(p). Section 5 applies, and the universal and member groups are cyclic.

If h=4, the direction functions separate every pair on the geometric
generic p-fibre. Otherwise two distinct embeddings of C(t)=F would agree
on its generators p,L0. Now EVERY transitive group on four letters is
transitive on unordered triples: take the complements of singletons.
If the triple-rank condition failed generically, all triples would have
rank at most two, so dim_(C(p)) span(L)<=2. The reviewed C/268 canonical
rank-two theorem would then force rigidity, contradicting h=4. Thus the
repaired C/193--194 certificate exists and C/266's universal/member suffix
again gives cyclicity.

We obtain the AUTHOR implication, with NO primitivity assumption:

    pi1(C^2 minus Gamma) nonabelian
      => L0=C[p]_(<s)
      => delta_bad >= s-1-floor((s-1)/4).                  (Q4)

The last step is the same exact CRT codimension argument as in C/269.
This is NOT the assertion that every nonrigid quartic family has a
DISTINCT-SLOPE certificate; the two-block case deliberately uses a
parallel product slice instead.

## 7. Exact control and remaining scope

For p=t^4-2t^2, q=t^5, the canonical direction m=t^2 from C/269 has a
quadratic intermediate field. At u0=8 the roots are +/-2 and +/-i*sqrt(2),
with slopes 4 and -2 and intercepts +/-32 and +/-4i*sqrt(2). The slice
is taken by X=v-4*tau, Z=v+2*tau to

    (X^2-1024)*(Z^2+32)=0.

The two values of g=t^2 are 1+sqrt(1+u) and 1-sqrt(1+u); a loop around
u=-1 exchanges them. The example that refutes the unrestricted
DISTINCT-SLOPE dichotomy therefore supports this genuinely different
cyclicity mechanism. Its previous role as a C/269 countercontrol is not
retracted.

If the cross-factor commutation is omitted, two identical generating
pairs of S3 can be exchanged while the group remains nonabelian. If
the exchanging-loop relations are omitted, F2 x F2 remains nonabelian.
These controls separate the two indispensable parts of the argument.

No claim is made for three or more parallel blocks without an actual
marked product construction, for all decomposable degrees, for heavy R1
source forcing, or for noncoprime/special-infinity member transfer.
The new proofs require fresh review; C/268--269 and C/265--266 are
unchanged scoped inputs, not reviews of this extension.

END OF TWO-BLOCK CYCLICITY AND QUARTIC REDUCTION NOTE.
