# Degree raising on the first-E6 graph-dual stratum

21 September 2026. DISCOVER / author proof; independent review pending.
Research inputs pinned at `efeb35bf74540219f97b943f26a689bad245e3e3`.
Scratch only. No authoritative edits, new agents, or broader X_b claim.

## Contract and conclusion

For a degree-n polynomial f, let D_f be the discriminant of `f(z)+az+b`,
and let nu_f send a point of its complement to the n polynomial roots.
Assume f'' has exactly one double zero, all its other zeros are simple,
and D_f has only the corresponding E6, ordinary cusps, and ordinary nodes,
with these singularities distinct. The complete affine curve is in scope.

For every n>=6, the argument below proves:

* the literal root map `pi1(C2\D_f)->B_n` is an isomorphism, **conditional
  only on the actual degree-five seed root isomorphism**;
* independently of that seed root premise, the actual smooth-curve normal
  peripheral image under nu_f is the full centralizer of its half twist.

The seed premise means an actual complement/root-map theorem, not just the
abstract presentation result C/100--101. The controller's separate seed
source/ZVK audit is not replaced here. Ordinary-family root injectivity
from C/79--82 and the FRZ band-centralizer theorem are also established
external inputs. No seed path or interval computation is repeated.

The new mechanisms are: a local specialization kernel; transport of finitely
many nullhomotopies through degree raising; and an embedded vanishing-tree
construction for a rational-map model of the far remaining roots.

## 1. The stratum is a nonempty connected algebraic open set

Translate the unique double zero of f'' to 0, and discard the constant and
linear terms by an affine change of (a,b). Allow a nonzero leading coefficient:

    f(z)=sum_(j=4)^n c_j z^j,       c4*cn != 0.

This is an irreducible coefficient space A_n of dimension n-3. Put

    q_f(t,z)=[f(z)-f(t)-f'(t)(z-t)]/(z-t)^2,
    H_f(t)=f''(t) disc_z q_f(t,z),      J_f(t)=H_f(t)/t^4.

The quotient J is polynomial in t and the coefficients. The first-E6 open
set S_n is exactly `J(0)!=0` and `disc_t(J)!=0` inside A_n. Here the
ordinary squarefree-H argument applies away from 0. At 0, the two small
roots of q are `(-1 +/- i sqrt(2))t+O(t^2)`; all its other roots must be
simple and nonzero. Hence disc(q) has order 2, f'' has order 2, and H has
order exactly 4. Failure of the latter condition is precisely an additional
collision there. The leading-coefficient calculation of C/70 gives
`deg H=(n-2)^2`, with nonzero leading coefficient, so no puncture is lost
at infinity in this description. Thus S_n is Zariski open.

Here is a nonemptiness argument, included to avoid an assumed generic seed
in every degree. Work in all degree-n polynomials F with leading coefficient
nonzero, and impose that the coefficients F2,F3 vanish. A root-multiplicity
stratum with multiplicities m_i has codimension `k=sum_i(m_i-1)`.
Away from a root of multiplicity >=4 at 0, the two equations F2=F3=0
cut every such stratum transversely:

* If F0!=0, moving a root r gives, up to a nonzero scalar, the two-vector
  `(-(F0+r F1)/r^3, -(F0+r F1)/r^4)`. There are at least three distinct
  roots, so two of these vectors are nonzero and independent. To check the
  asserted root count, if only two distinct reciprocal roots u,v occurred,
  Newton identities F2=F3=0 would give p2=p1^2,p3=p1^3. The recurrence
  `p2=(u+v)p1-nuv`, `p3=(u+v)p2-uvp1` forces p1=u or v, or p1=0.
  The zero case contradicts uv!=0; either other case forces one reciprocal
  root to vanish, again impossible. A single distinct root is also impossible.
* If F0=0 but F1!=0, write F=zG. Then G1=G2=0. There are at least two
  distinct nonzero roots; their corresponding vectors are nonzero multiples
  of `(1,1/r)`. A single nonzero root would give G1!=0.
* Multiplicity 2 or 3 at 0 contradicts F2=F3=0. Multiplicity >=5 is excluded
  by c4!=0. Multiplicity 4 at 0 is the intended E6 event, at a=b=0.

For k>=3 outside that intended event, the intersection therefore has dimension
at most `(n+1)-k-2<=n-4`. Its projection to the n-3 higher coefficients
cannot be dominant. There are finitely many multiplicity patterns. At the
intended event, requiring f/z^4 to have simple nonzero roots is a nonempty
open condition. Excluding the finitely many proper bad images consequently
leaves a nonempty open set. The remaining patterns k=1,2 are a double root,
a triple root, or two double roots. The (a,b) directions are transverse to
their normal conditions (the relevant determinants are -1 or t-u), giving
exactly smooth points, ordinary cusps, and ordinary nodes. This proves
S_n nonempty. As a nonempty Zariski open in A_n, it is path connected.

## 2. An explicit relative E6 chart, including parameter dependence

Near the distinguished normalization point, suitable target coordinates have
`X=s^3 A(s,c), Y=s^4 B(s,c)` with A(0,c)B(0,c)!=0. A holomorphic cube
root and a nonzero scaling of Y give

    X=u^3,       Y=u^4+alpha(c)u^5+O(u^6).

Make the ambient shear `X1=X+(3 alpha/4)Y`, then reparametrize so X1=v^3.
Indeed `v=u+(alpha/4)u^2+O(u^3)`, so the coefficient of v^5 in Y is zero.
Split the convergent Y-series by exponents modulo 3:

    Y=E(X1,c)+v^4 C(X1,c)+v^5 D(X1,c),
    C(0,c)=1,       D(0,c)=0.

The ambient change `Y2=(Y-E)/C` gives

    Y2=v^4+v^8 B1(X1,c),      B1=D/(X1 C).

Finally invert the holomorphic map `h |-> h+B1(X1,c)h^2` near h=0.
Its derivative is 1, so the parametric inverse-function theorem supplies
an invertible ambient change Y3 with `Y3=v^4`. This is the exact product
model `(X1,Y3)=(v^3,v^4)`, not a singularity-count argument.

Ordinary nodes/cusps have the explicit relative charts of C/79. Its infinity
calculation also applies when cn varies: with u=1/t, F=u^n f(1/u),
G=u^(n-1)f'(1/u), the parametrization is `[-uG:G-F:u^n]`. It becomes
`Y=X^n` together with the infinity line `Y=0` after division by a unit.
The unit at 0 is `(-1)^n(n-1)^(n-1)/(n^n cn)`, still nonzero.

These charts and the compact P2 horizontal-field construction in C/79
give local embedded-pair trivializations throughout S_n. The singular
sections, infinity line, and smooth-curve normal bundles are preserved.
The literal root maps vary continuously on the total complement, so both
root injectivity and full peripheral image propagate along every path in
S_n, with their actual root markings up to simultaneous conjugacy.

## 3. The precise local specialization kernel

Fix f in S_n. A small generic perturbation `f_eta=f+eta z^2` splits the E6
into two ordinary cusps and one ordinary node; the rest of the curve and
infinity pair remain locally trivial. For small nonzero eta it is in the
ordinary family. Let L0 be the local E6 complement group, and let

    ell: L0 -> B4

be the actual four-root map. There is a specialization epimorphism

    sp: pi1(C2\D_f) -> pi1(C2\D_f_eta),
    ker(sp)=normal_closure(image ker(ell)).                (6)

Here are the local and gluing details needed for (6). Take a small bidisc
about E6, with projection to a, containing no other singularities. Its
b-fibre has three discriminant points, and all four roots concerned stay
in one fixed root disc. The two-cusp/one-node splitting stays in its
interior; the discriminant remains transverse to the a-boundary and does
not meet the b-boundary. Rounding corners gives a common boundary collar.
On that collar the pairs and the four-root maps are identified by isotopy
and homotopy. Outside this bidisc the projective pair is trivialized by
the ordinary finite/infinity charts, preserving that collar.

The local special group is generated by its three b-fibre meridians; their
four-root half twists generate B4. The nearby local complement has actual
four-root group B4. This last assertion can be checked within the bidisc:
set z=sqrt(eta)w, a=eta^(3/2)A, b=eta^2 B after normalizing the quartic
coefficient. On compact sets the family tends to the ordinary quartic
`w^4+w^2+Aw+B`. Its two cusps and node give all the local van Kampen
relations, and C/79's ordinary quartic root isomorphism identifies their
quotient with B4. Choose a compact projection core containing those three
events and all three fibre punctures. No other local projection event
occurs outside it: Rouche applied on a fixed small t-circle to f_eta''
and disc(q_eta) gives exactly two zeros of each, since their orders at eta=0
are both two. The quartic core already accounts for these four zeros. Ordinary
relative charts transport this core and its relations for small eta.

Consequently the local special-to-nearby map is exactly ell, when the
nearby group is identified by its literal roots. It agrees with the
boundary maps: the boundary root configurations are homotopic and the
nearby local root map is injective. Seifert--van Kampen expresses both
global groups as pushouts of the same outside and boundary groups with
their respective local groups. Replacing L0 by its quotient B4 therefore
quotients the global group by precisely the normal closure in (6).
This is not an assumption that a deformation preserves pi1.

The kernel of ell has a finite normal generating set. Indeed L0 is generated
by the three fibre meridians and B4 is finitely presented; present B4 on
their three images and take the images of its finitely many relators.
No assertion that a particular protected meridian tuple is an Artin chain
is required for this finiteness statement.

## 4. Compact degree raising and root injectivity

Suppose a monic f_m in S_m already has an injective literal root map.
Consider the degree-(m+1) polynomials

    g_epsilon(z)=f_m(z)+epsilon z^(m+1),     epsilon!=0.   (7)

We may perturb their coefficients arbitrarily slightly inside the centred
space A_(m+1), choosing a member of its dense open S_(m+1).

Choose representatives of the finite normal generators of ker(ell) from
Section 3 for f_m. Their images in the global complement are nullhomotopic:
their root images are trivial in B4 and hence in B_m, and the global root
map is injective. Choose finitely many nullhomotopies. Their images, their
based paths, and the local E6 neighbourhood lie in some compact target core.
Enlarge it slightly to a compact domain whose boundary is transverse to the
curve and avoids its singularities.

For this fixed compact core, choose a root circle containing all m roots of
`f_m(z)+az+b`, uniformly over a neighbourhood of the core. Rouche's theorem
puts exactly m roots of `g_epsilon(z)+az+b` inside it for small epsilon.
There is one extra root, uniformly near `-1/epsilon`; it is simple and
stays in a far disc disjoint from the first m roots. Thus no new discriminant
branch can enter the compact target core from a far multiple root.

The bounded normalization, its ordinary nodes/cusps, and its E6 converge
to those of f_m. The charts of Section 2 give a compact ambient isotopy
on a neighbourhood of the core. At its boundary, ordinary relative charts
and transversality give horizontal fields tangent to the boundary; patch
and integrate as in C/79. This transports the selected loops and their
nullhomotopies into the new complement. This argument only transports
finite compact data: it asserts no degree-changing isotopy at infinity.

The root maps on the core are homotopic to the old m-root maps with one
extra constant strand. The far strand moves in a disjoint simply connected
disc and can be contracted there. In particular the transported local kernel
generators are exactly kernel generators for the new local four-root map.
They are trivial in the new global group. Formula (6), followed by the
ordinary degree-(m+1) root isomorphism, now proves that the literal root
map for this chosen new polynomial is an isomorphism.

Section 2 propagates it to all S_(m+1). Starting with the actual degree-five
seed gives the assertion for every n>=6 by induction. The only seed premise
in this induction is literal degree-five root injectivity; neither seed
peripheral generation nor any degree-n group fingerprint is used.

## 5. The far-root rational map supplies actual peripheral generators

Here the argument is independent of root injectivity and of the old
peripheral subgroup. Let m>=5, take any monic f_m in S_m, and raise degree
as in (7). Put `d=m-1=n-2` and define

    Q_j(w)=(w^j-jw+j-1)/(w-1)^2,
    R(w)=-Q_m(w)/Q_(m+1)(w).

Both Q polynomials have simple roots: a repeated root of the numerator
other than 1 would satisfy w^(j-1)=1 and hence w=1, a contradiction.
They are coprime, because subtracting their numerator equations after
multiplying the first by w gives `-m(w-1)^2`. Their values at 1 are nonzero.
Consequently R has degree d, all its zeros and poles are simple, and

    R(infinity)=0,        infinity is unramified,
    R(1)=-(m-1)/(m+1),    R'(1)=(m-1)/(3(m+1)) != 0.      (8)

Choose a bounded smooth topological disc D in the tau-plane which contains
all critical values of R and R(1), but not 0. Its boundary avoids those
values. This is possible even if several critical values coincide. The
compact surface `V=R^-1(cl D)` is contained in the finite w-plane and avoids
all poles. It is connected: the complementary target disc has no branch
values, so its inverse image consists of d discs; their complement in the
domain sphere is connected. Equivalently, all rational-cover monodromy is
already represented over D.

For t=tau/epsilon and z=t w, the remaining-root equation is exactly

    q_g(t,t w)/t^(m-2)
      =Q_m(w)+tau Q_(m+1)(w)
       +sum_(j=4)^(m-1) c_j (epsilon/tau)^(m-j) Q_j(w).
                                                               (9)

It converges holomorphically near the compact graph of R over V. The
tau-derivative of its limit is Q_(m+1)(w), nowhere zero there. The implicit
function theorem therefore gives one holomorphic graph `tau=R_epsilon(w)`
on a neighbourhood of V. Local solutions glue by uniqueness. Its inverse
image V_epsilon of cl D has boundary isotopic to that of V and is connected;
the proper map to cl D has degree d. All d roots over D are represented,
by the argument principle and the degree-d remaining-root polynomial.

These conclusions survive sufficiently small coefficient perturbations of
g_epsilon. Choose such a perturbation in S_(m+1), using Section 1. For it,
all critical points of R_epsilon are simple and their values are distinct:
they are precisely ordinary node parameters of the discriminant. Two
critical points over one tau would give three double roots of the original
polynomial, which S_(m+1) excludes. The marked value

    tau_c=R_epsilon(1)

is the one ordinary cusp in this far region, and is disjoint from all node
values. The derivative in (8) remains nonzero, so the q root crossing the
distinguished root w=1 there is simple. This last assertion is also exactly
the ordinary-cusp condition.

Choose a base point tau_b in D away from those values. Draw pairwise
interior-disjoint based paths in D to all node values and to tau_c. Lifting
a node path to the two sheets that meet gives an embedded vanishing arc
between two of the d roots over tau_b. All these arcs have disjoint interiors
in the w-plane, since their images have disjoint interiors. Their graph on
the d roots is connected: their transpositions generate the monodromy of
the connected covering V_epsilon. Choose a spanning tree T from these arcs.
The lift of the cusp path ending at w=1 is an embedded arc from one root
to that distinguished point; it meets T only at its root endpoint.

The actual node loops thus give half twists on the embedded tree T. These
generate the full braid group on the d unmarked roots inside a regular
neighbourhood of T. The cusp loop gives a full twist on the attached arc to
the distinguished point. Together they generate the mixed braid group
`B_(1,d)`: forgetting the distinguished strand has kernel the free group
of its loops around the d unmarked points, generated by the conjugates of
this full twist under the tree braid group. This is the elementary
configuration-space forgetful fibration, with its explicit meridian basis.

This construction proves generation using embedded arcs, not merely their
permutations. The graph of R_epsilon is essential: arbitrary arcs with the
same endpoint permutations would not suffice.

To compare with the literal normalization, multiply the whole configuration
`(1,roots_w)` by `t=tau/epsilon`. Since D avoids 0 and is simply connected,
choose a logarithm of tau/tau_b. Dilation by its exponential gives a based
homotopy from a constant scaling to this variable scaling. Thus these are
the actual mixed-root braids `(t,roots_z q_g(t,z))`, in one common frame.

Finally, a smooth discriminant point has the literal factorization
`(z-t)^2 q_g(t,z)`. A sufficiently small normal push-off replaces the
double root by a two-point disc, separated from all roots of q. The normal
circle gives its positive half twist sigma. Collapsing that disc maps the
normal peripheral group onto the just-proved mixed image B_(1,d); a choice
of lift may differ only by powers of sigma. The FRZ centralizer description
identifies this collapse with

    C_Bn(sigma)/<sigma> = B_(1,n-2).

Since the normal circle is present, the peripheral image is the full
centralizer. All paths used above are finite compact paths, so one normal
radius can be chosen on their union. No numerical continuation or common-
path identification borrowed from an abstract group presentation is used.

This proves the peripheral assertion for one member of S_n for every n>=6.
Section 2 transports it to every member of S_n. Notice that no hypothesis
on the old peripheral group occurred in this construction.

## 6. Evidence, controls, and precise handoff

The source files below match the stated pin; a targeted `git diff` returned
no changes in C/79,82,92,97,100,101. Relevant SHA-256 values:

    C/79  7fab57a8065db0b3129bbbdad901c3d3dc65a8ece27d78997dc76a69b4d59ac7
    C/82  0be9d1f82b8d7d30bbb9795eeae2070739e6406f33785eaf71e1f6c15c48f99b
    C/92  41c6bd81bc8b1e794d9c9eb76d3901d20fcb30aedabf823b55563cba14ea635f
    C/97  d9dccb828e69d193d4cb36d163a8e1cc6b379d66e5186911f992d90494509804
    C/100 7bfb3b7411624cf1658419eb5467b23397b40304ca9f017d36e16f299fd15a3a
    C/101 8ce2932241fb0c26ac8b03263101eab117f126aa26b897f2579d53e7c469a9ce

The prefix is `research/frontier-global-20260920/`. C/92--97 are the named
conditional Euler/support consumer, not assumptions used to prove geometry.
The centralizer import is FRZ Theorems 4.1--4.4, pp. 84--86, read at the
[primary source](https://www.e-periodica.ch/cntmng?bot=1&pid=ens-001%3A1996%3A42%3A%3A39).
The downloaded section has SHA-256
`8c6d3d45c7edb1afde3ae0b2272afe95efa19eee8e7eb67946a0566e01af4334`.

Executed `python /tmp/astra-general-first-e6-check.py`, exit 0. It verifies
the coprimality and squarefreeness of Q_m,Q_(m+1), degree and zero/pole
regularity of R, and its marked derivative for m=5,...,12. It checks (9)
exactly for degree raising 5->6 through 10->11, the E6 shear coefficient,
and the root-stratum tangent formula. A deliberately wrong shear coefficient
is rejected. Checker SHA-256:
`eb13e75464d063159fbafaae5ef1f4e7b3b17d28dea40b091195557e213b474b`.
These finite identities are controls, not the universal topology proof.

An exact scope control is f=z^4: its sole double zero of f'' gives E6, but
its complement is the (3,4) torus-knot group, not B4, and its abelian local
peripheral group cannot surject onto the nonabelian half-twist centralizer.
Thus the degree-five root seed cannot be replaced by a pure E6 local model.
Nor is the proof a claim that arbitrary degeneration preserves pi1.

Suggested independent review separation: first check the explicit E6 chart,
local specialization pushout, and finite compact-nullhomotopy transport;
then check the far rational graph, embedded-tree generation, and actual
normal-root collapse. Neither check should silently assume the actual
degree-five source/root premise from the abstract presentation alone.

MODE / RESULT: DISCOVER / all-degree first-E6 extension by genuine geometry.
FIRST GAP: no additional bridge is left as an assumption in the extension;
fresh independent review is required, especially for Sections 3--5.
EXTERNAL PREMISE: actual degree-five root-map isomorphism, under its separate
source audit. The peripheral conclusion for n>=6 does not use that premise.
SURVIVING CONDITIONAL SUFFIX: the whole first-E6 ordinary stratum has actual
marked B_n and full-centralizer transport once the degree-five root seed is
accepted; C/92--97 still require their own actual local retained-label/source
compatibility before source-level exclusion.
NON-CLAIMS: higher flexes, multiple E6 points, arbitrary singular strata,
reducible products, Fable's geometry classification, or unrestricted JC2.
