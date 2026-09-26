# Q4: the full marked nodal quotient

24 September 2026. **AUTHOR-PROOF; independent review required.**
Author: q4_marked_quotient. Source base:
`ef77dcf055aff0aba66da8d315bf4ddb1cf5f5a6`.
This packet changes no authoritative project status.

## 1. Exact claim and imported certificates

Use the literal bb5 family

    p(t)=t^4+4t,
    q_a(t)=Pol(w^7-(3a/10)w^5+a*w^3+(70-6a)w), w^2=p(t),
    F_a(x,y)=Res_t(p(t)-x,q_a(t)-y), C_a={F_a=0}.

Let alpha be ANY complex root of the degree-eleven Q4 polynomial displayed
in `../bp1-r6-q4-source-filter/proof.md`. Let G_a be the full affine
complement group pi_1(C^2 minus C_a). There exist a small parameter disk A
about alpha, a common based free fibre group F4, and meridians r,s in F4 of
the two actual tacnode branches, transported through ONE local connector,
such that for every a in A minus E,

    G_a = G_alpha / normal_closure([r,s]).             (Q)

The quotient is induced by the identity on this common F4. It preserves
positive generic meridians, and the externally marked cusp and node
subgroups. Since the reviewed bb5 theorem gives G_a=Z, this is a marked
cyclic quotient. Every representation of G_alpha in which these two
actual branch meridians commute factors through it, with unchanged image.

The exact dependencies are:

* bb5 `proof.md` sections 1--3 and `review-opus/review.md`: F is monic of
  degree four in y, and

      disc_y F_a = u (x+3)(x^2-3x+9)^3 f10(a,x)^2,
      lc_x(f10)=2250000(a-28/3)^2, u nonzero constant.

  The finite set E is the zero set of lc(f10), disc_x(f10), and its
  resultants with x+3 and x^2-3x+9. Outside E the group is Z.
* Q4 source-filter proof and its Luna Max review: at alpha,
  f10=(x-x0)^2 f8, f8 squarefree, all ten roots counted with multiplicity
  avoid the three critical values of p, and lc(f10) is nonzero. At x0,
  p(t)-x0 is separable and its four q-values have multiplicities 2,1,1.
  The colliding graph branches have contact exactly two. The other
  discriminant points are one fold, two ordinary cusps, eight nodes.

These reviewed exact certificates apply separately to all eleven complex
embeddings. No topological Galois transport is used. This proof does not
assume that the family exhausts R6(c).

## 2. Fixed disks and a shared external frame

At alpha the discriminant has twelve distinct finite roots: x0, eight
node abscissae, two cusp abscissae, and the fold abscissa. Choose pairwise
disjoint closed x-disks D0,...,D11 around them, D0 around x0. Their
boundaries contain no discriminant root. Shrink D0 so it contains no
critical value of the fixed polynomial p.

Choose a small closed parameter disk A about alpha, with alpha the only
point of E in A. Polynomial root continuity (or Rouche on the disk
boundaries) makes the following hold uniformly on A. Each outside disk
contains exactly its old discriminant point: the fold and cusps are fixed,
and each of the eight simple f10 roots continues uniquely. D0 contains
two f10 roots counted with multiplicity; at every a != alpha in A these
are distinct. There are no roots elsewhere: the x-degree and nonzero
leading coefficient of f10 persist, and the disks already account for
all its ten roots. In particular there is no extra relation appearing
from an untracked finite critical value or a root escaping to infinity.

Take a base abscissa b outside all disks. Choose once and for all paths
from b to marked boundary points of the disks, avoiding their interiors,
with the usual disjoint interiors of a geometric lasso system. These
paths and all disk boundaries are FIXED as a varies. Write K for this
compact external skeleton. It avoids the discriminant for EVERY a in A.

The four unordered roots in y define a continuous map

    H: A x K -> UConf_4(C), H(a,x)={q_a(t):p(t)=x}.

This uses no analytic choice of individual roots on K. All roots stay
bounded on the compact product, so a constant y-basepoint Y outside a
sufficiently large disk is available. Along a parameter path from alpha
to a at x=b, transport the punctured fibre with its basepoint Y. This
identifies its fundamental group with the fixed F4 at alpha. Use that
SAME transport for every lasso.

For an outside disk Dj, j>0, its fixed based lasso L_j lies in K. The map
H restricted to the parameter path times L_j is a homotopy of loops in
configuration space whose basepoint follows H(a,b). Consequently its
braid class after basepoint transport is exactly the original class in
B4, not merely a braid with the same exponent sum or an independently
chosen conjugate. Explicitly, the two boundary loops of this homotopy
are related by conjugation with the one common configuration path at b;
that is precisely the conjugation removed by the fibre identification.
The same conclusion holds for the lasso around D0 and its outer stem.

Since the action of based braids on the based punctured fibre is the
Artin action, each external relation subgroup

    N_j = << g_i^-1 beta_j(g_i) : 1<=i<=4 >> in F4

is IDENTICAL at alpha and a. Their combined normal closure N_ext is
therefore identical. Paths need not be straight and the outer stem may
entangle all four strands. None of this entanglement has been discarded.
Transport of geometric local meridians along those same paths also
preserves the externally marked subgroup images.

## 3. Isolating both spectators inside D0

On a slightly larger disk than D0, the four roots t_i(x) of p(t)=x are
analytic single-valued functions, because p is unramified there. Label
indices so z_1(alpha,x0)=z_2(alpha,x0)=y0, where
z_i(a,x)=q_a(t_i(x)). The other two values are distinct from y0 and from
each other. Shrink D0 and A further. There are then THREE fixed pairwise
disjoint vertical disks: V containing z_1,z_2, and V3,V4 containing z_3
and z_4 respectively, for every (a,x) in A x D0.

This is stronger than isolation in a single fibre. The entire local
configuration lies in

    UConf_2(V) x V3 x V4.

The last two factors are contractible. Thus every internal loop braid
lies in the SAME embedded B2 inside B4; there is no spectator braid or
pair-spectator winding. Fix a boundary abscissa d of D0 and a geometric
meridian basis there adapted to these vertical disks, based at Y.
Transport this whole frame to b along the single fixed outer stem. Let
r,s be the transported meridians of the two punctures in V. The remaining
two adapted meridians complete a basis of F4. This definition retains the
whole outer connector, denoted gamma if expressed in a standard B4 basis.

Put h_a(x)=z_1(a,x)-z_2(a,x). It has a zero of order two at x0 when
 a=alpha, by the reviewed contact certificate. The other differences
are nowhere zero on this product. The discriminant factorization hence
identifies its zero divisor in D0 with the two roots of f10 there.
For a != alpha in A, these zeros are simple, so each is an ordinary node
of two unramified graph branches; it cannot be a simple branch point.

For a positive loop the braid of two analytic labelled graphs is
sigma^(2k), where k is the winding number of their difference. This
follows, for example, by translating their midpoint inside V: the
unordered-pair difference squared winds 2k, which is the generator
coordinate of B2. Thus at alpha the D0 braid is sigma^4. At a != alpha
the two node lassos have braids sigma^2 and sigma^2. Choose their internal
stems from the same d within D0. Any ambiguity of internal transport
conjugates in B2; this cyclic group's conjugation fixes sigma^2. Under
the common outer connector the two based node braids are therefore the
same gamma-conjugate of sigma^2. Their product is the original
boundary braid gamma sigma^4 gamma^-1, consistently with section 2.

## 4. Full van Kampen presentation and quotient direction

Use the reviewed affine van Kampen statement for a reduced equation monic
in y, as reconstructed in the bb5 review. It presents the FULL affine
complement group by the regular fibre F4 and fixed-point relations for
lassos about ALL distinct discriminant roots. Monicity excludes vertical
components and vertical asymptotes. No projective infinity relation is
added, and no base stable letter remains after filling all finite base
lassos. This statement does not require a generic projection.

In the adapted local basis use the convention

    sigma(r)=s, sigma(s)=s^-1 r s.

It fixes the other two meridians. Writing c=rs gives
sigma^2(r)=c^-1 r c and sigma^2(s)=c^-1 s c. Thus its fixed relations are
exactly [r,s]=1. The fixed relations of sigma^4 are equivalent to
(rs)^2=(sr)^2. In particular their normal closure N_tac is contained in
the normal closure N_com of [r,s]. Apply the SAME connector automorphism
to these statements; both containment and equality survive.

By sections 2--3, the two presentations in the common F4 are exactly

    G_alpha = F4 / (N_ext N_tac),
    G_a     = F4 / (N_ext N_com).

There are two identical node relation subgroups, so their combined normal
closure is still N_com. Since N_tac is contained in N_com, these equations
prove (Q), including its direction and marking. This is the new decisive
global bridge. Constancy of the boundary braid alone would not prove it;
identity of EACH external braid under the common transport was required.

The argument works at each alpha separately. Choosing a != alpha in A
puts a outside E, so bb5 implies G_a=Z. For any representation rho of
G_alpha with [rho(r),rho(s)]=1, the factorization through G_a has exactly
the same image, because the quotient map is onto. Finite transitivity
is consequently preserved.

## 5. Source consumer, controls, and scope

For the COMPLETE irreducible nonproper divisor C_alpha of an original
plane Keller map, the reviewed arbitrary-contact branch separation in
`research/connector-20260923/multi-active-saturation/proof.md` section 2
and its Luna review supplies disjoint moving supports for these two
smooth analytic branches in their common local frame. Hence their
meridians commute. The original source monodromy therefore has cyclic
image by (Q). The following explicit extension of the bb5 consumer's proof excludes
such a source. Its published reviewed statement assumes an abelian
complement; here only its image is known abelian, so record the adapter.
For U=C^2 minus F^{-1}(C_alpha) and V=C^2 minus C_alpha, finite-cover
transfer gives F_* tr=mu id on H_1(V,Z). The target H_1 is freely generated
by component meridians, and source H_1 by source component meridians.
Since F is etale, each source meridian maps to the meridian of the target
component it dominates. Transfer therefore forces an affine source
component over C_alpha. Its generic retained sheet is fixed by the
positive target meridian. A transitive abelian permutation group acts
freely, so this meridian's image is the identity. Component meridians
normally generate the full complement group; hence the monodromy is
trivial and transitivity gives mu=1, a contradiction.
This is the same transfer argument reconstructed in
`research/unblock-round-20260920/02-luna-review-abelian-complement.md`,
with its group hypothesis explicitly weakened to abelian IMAGE; this
adapter is part of the new review obligation, not a wider old verdict.
The composition uses the original source throughout; the nearby curve's
cover is not asserted to arise from another Keller map. The primary new
theorem (Q) requires none of these source premises.

The isolated-tacnode degree-nine control in
`../bp1-r6-q4-tacnode-braid/result.md` remains valid: it imposes no N_ext.
This proof adds all external relations simultaneously, which that control
does not supply. The permutation pair r=(12), s=(13)(24) satisfies the
fourth-power Artin relation and fails commutation, so the additional
quotient relation cannot be omitted. No claim that G_alpha itself is Z
is made. The precise consumer is the commuting-branch quotient.

The decisive two-dimensional input is the full plane-curve complement
presentation. The three-dimensional normalization control has no such
F4 plane-curve presentation with the stated branch-separation consumer.
No arbitrary R6 admission, inactive-decoration extension, numerical
Q4 braid computation, or solution of unrestricted JC2 is claimed.

No new bounded algebraic experiment is required: the exact algebraic
certificates already have independent reviewed oracles. The new argument
is a topological proof using them. Its next gate is a fresh independent
review of external braid preservation, the pair/spectator isolation,
quotient direction, and (separately) the stated source composition.
