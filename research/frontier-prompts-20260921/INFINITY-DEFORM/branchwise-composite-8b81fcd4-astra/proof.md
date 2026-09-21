# Branchwise deformation of a composite projection: a uniform source obstruction

21 September 2026. Author: GPT-6 Astra Pro.
**AUTHOR-PROOF; independent reconstruction pending. NOT PUSHED.**
Initial main: `04ba2bb11782e916c9bb4a82451fcfc62c5bf6e0`.
Proof-writing dependency snapshot: `ab55ac1ffa3a6332af6d7d838b9d77007819807f`.
Final freeze and subsequent synchronization are in `checkpoint.md` and
`review-manifest.json`. Only this session subdirectory is proposed for addition.

## EXACT TARGET

**Structural theorem G.** Let p,q be the actual monic birational polynomial
parametrization of an irreducible curve, of degrees n<s. Suppose

\[
 d=(n,s)\ge2,\quad n=dr,\quad s=d\ell,\quad 2\le r<\ell,
 \quad p=A(H),\quad\deg H=d,\quad\deg A=r,
\]

with A,H monic. Assume these two exact finite conditions:

\[
 \begin{array}{ll}
 \mathrm{(G1)}& (H,q):\mathbb A^1(\mathbb C)\longrightarrow\mathbb A^2(\mathbb C)
                    \text{ is injective};\\
 \mathrm{(G2)}& A'(H(t_0))=0\ \Longrightarrow\ q'(t_0)\ne0.
 \end{array}                                                   \tag{G}
\]

Then the image of (p,q) cannot be the COMPLETE reduced nonproper divisor
of an actual polynomial Keller map of original field degree mu>1.
Section 7A proves this structural extension using the marked construction
below; it requires no restriction on the individual branch types where
A'(H) is nonzero. Conditions (G1)--(G2) are hypotheses on the given curve,
not properties attributed to every Keller divisor. The single target of
this packet is this source implication. The following all-parameter
family is a proved, explicitly certified subclass, including a full-ring
rigid member.

For every choice of integers and scalars

\[
 d\ge2,\quad 2\le r<\ell,\quad (r,\ell)=1,
 \qquad 1\le k<d,\quad(d,k)=1,\qquad a,c\in\mathbb C^*,
\]
put

\[
 H=t^d+a,\qquad p=H^r,\qquad q=H^\ell+ct^k,
 \qquad \Gamma=\operatorname{image}(p,q).                 \tag{T}
\]

**Theorem T.** The curve \(\Gamma\) is not the complete reduced nonproper
 divisor of a polynomial Keller map \(F:\mathbb A^2\to\mathbb A^2\) of
original field degree \(\mu>1\).

The theorem includes every finite contact degeneration in (T), not just the
ordinary-node locus and not just a finite list of degrees. In particular,
a singular analytic branch is allowed to meet other smooth branches.
The integers \(dr,d\ell\) are the degrees of a parametrized TARGET curve;
neither is identified with \(\mu\). The original cover, actual finite
normalization, retained labels, source-infinity boundary and sheet set are
kept throughout. All local groups use connectors in one common exterior.

The downstream consumer is the cyclic-complement fixed-retained-sheet
contradiction, applied to an action transported using C/168 §§2--5,
C/169--170, the actual-source interface C/201--202 and C/126. The proof does
not need an actual N-sheet local-core construction. It makes unnecessary
production of a full-ring protected direction at the exceptional finite
contacts of (T). It does not make the universal special-infinity producer
unnecessary.

## FIRST UNSUPPORTED BRIDGE

At the start of this continuation the requested C/298-to-cyclicity extension
was already reviewed separately in C/301. Repeating it would not address the
residual. The first new bridge here is instead:

> A polynomial deformation preserving each individual finite branch, and
> the separated punctures over the exterior of the original p-projection,
> supplies the marked exterior/collar diagrams needed to transport the
> ACTUAL action through a change of finite mutual contacts.

Sections 5--7 construct these diagrams and the original-source consequence.
Existing reviews of C/168--170 are inputs at their exact conditional scope,
not reviews of this geometry. All new conclusions remain AUTHOR-PROOF.

## 0. Coordination, falsification and scope

C/301 is the scoped review of the protected implication
\(W\not\subset\mathbb C[p]\Rightarrow\pi_1=\mathbb Z\). C/304 gives
\(W=\langle1,p\rangle\) throughout \(s\ge2n\). The adjacent
`normal-order-a0701b79-astra/` proof and its newer `boundary-proof.md` are
preserved. The latter intentionally allows a change of delta at one
parameter; our constant-all-parameter-delta maximality statement below does
NOT refute that different consumer.

Fable's `torsion/48-deepest-level-separation-directions.md` identifies a
concurrent author of the general fixed-p separation adapter. Its cited
`C/infinity-separation-conductor-20260921.md` returned 404 at the inspected
commit. This is not evidence of absence. Section 1 reconstructs the small
separation input needed here and claims no priority for that adapter.

The concurrent `cubic-composite-04ba2bb1-astra/` packet addresses
\(d=3,r=2,k=2,\ell\ge7\) by full-ring conductor multipliers. This packet
uses a different branchwise repair, includes \(\ell=3,5\), and allows
arbitrary \(d,r,k\) under (T). It does not edit that worker's files or
claim that their pending proof was reviewed. During final synchronization its
`proof.md` landed at `db14c632fc2ff5381d1af222099fbdbacbe3dbe1`
(blob `61143649865b8676b7d8783e6afc939f2db3e63e`). Its §§1 and 9 explicitly
leave four exceptional source classes: ell=3 or 5 at each of its cusp/smooth
and tacnode strata. G and T cover all four, without importing that paper's
classification or asserting cyclicity of the original exceptional
complements. This is the immediate cross-worker source application.
The N-sheet worker continues
to own direct local-core constructions.

The decisive hostile control is

\[
 H=t^3+\tfrac12,\quad p=H^2,\quad q=H^3+\tfrac14t^2.       \tag{C}
\]

Its cusp at \(t=0\) meets the smooth branch at \(t=-1\). The exact
full-ring separation space is only \(\langle1,p\rangle\), not merely
the old radial protected space. Thus the premise that a useful full-ring
direction always exists is false even in (T). Theorem T replaces that
premise rather than silently assuming it. Section 8 gives the exact
certificate and the conductor cutoff controls.

## 1. Fixed-p separation and the finite discriminant budget

This section supplies algebra, not a claim that a formal infinity coordinate
change is a global polynomial target automorphism.

Let p,q be monic of degrees \(2\le n<s\), with \(\mathbb C(p,q)=\mathbb C(t)\).
There is a unique Laurent branch \(T(z)=z+O(1)\) satisfying
\(p(T(z))=z^n\). Set \(Q(z)=q(T(z))\). The other roots over \(u=z^n\)
are \(T(\zeta z)\), \(\zeta\in\mu_n\). For each divisor \(b>1\) of n define

\[
 e_b=\max\{j:[z^j]Q\ne0,\ b\nmid j\}.                  \tag{1}
\]

This maximum is finite: if all those coefficients vanished, the b-fold
rotation would identify q-values of distinct roots over generic p, contrary
to birationality. For a root of unity of exact order b,
\(\deg_z(Q(z)-Q(\zeta z))=e_b\).

Define V_infinity by requiring \(\deg m<s\) and

\[
 [z^j]m(T(z))=0\quad\hbox{for }j\ge e_b,\ b\nmid j,
 \quad b\mid n,\ b>1.                                  \tag{2}
\]

Thus each nonzero difference of direction values has strictly lower
Laurent degree than the corresponding original q-difference. Negative
exponents in (1)--(2) are included. They cannot be replaced by positive
Puiseux terms or by an unproved short jet cutoff.

### 1.1 The exact index formula

Write R=\(\mathbb C[u]\), u=p(t), and \(\widetilde A=\mathbb C[t]\).
This is free of rank n over R, with basis \(1,t,\ldots,t^{n-1}\).
For a primitive q, \(A=R[q]\) is free with basis \(1,q,\ldots,q^{n-1}\):
q is integral, its minimal polynomial has coefficients in the integrally
closed ring R, and its degree is n. If E(u) is the determinant of this
basis inclusion, Smith normal form over R gives

\[
 \Delta_{\rm fin}:=\dim_{\mathbb C}(\widetilde A/A)=\deg E. \tag{3}
\]

The quotient is supported at the finitely many singular points, and
localization/completion identifies its length with the sum of their delta
invariants. This is the literal normalization quotient, not a semigroup
surrogate. The trace discriminants transform by the square of the basis
change determinant:

\[
 \operatorname{disc}(q)=E^2\operatorname{disc}(p(t)-u).
\]

The second factor has degree n-1 in u: its resultant with p' has fixed
nonzero leading term and n-1 critical roots counted with multiplicity.
The first is the product of all ordered differences of q-values, up to a
nonzero sign. For each first root, the other roots have orders distributed
with \(\varphi(b)\) rotations of order b. Dividing its z-degree by n yields

\[
 2\Delta_{\rm fin}+n-1
   =\sum_{b\mid n,\,b>1}\varphi(b)e_b.                  \tag{4}
\]

This proves the budget without importing an unverified infinity type.
The elementary trace determinant is the discriminant of Stacks 0BVH;
normalization-quotient delta and its completion are Stacks 0C3Q.

For every direction satisfying (2), and every finite complex parameter,
the differences for \(q+\lambda m\) have unchanged leading coefficients
and degrees. All generic p-fibre q-values remain distinct, so every member
is primitive; its given affine normalization is the same \(\mathbb A^1_t\).
Formula (4) makes its total finite delta constant for EVERY parameter.
The same holds for any finite-dimensional affine family of such directions.

### 1.2 Certified finite separation calculation

Every rotation difference has degree at most s. The ordered sum in (4) is
at least n-1. Consequently every individual separation degree is at least

\[
 L=(n-1)-(n-2)s.                                       \tag{5}
\]

Scanning exponents s down to L therefore finds (1) for every primitive
input. This is a proved exhaustion bound, not a numerical degree census.
Formal residue substitution gives, for j not zero,

\[
 [z^j]f(T(z))=\frac1j[t^{-1}]f'(t)p(t)^{-j/n}.           \tag{6}
\]

Indeed \(dz/z=p'(t)dt/(np(t))\); integration of
\(d(f(t)p(t)^{-j/n})\) proves the displayed equality. The constant term is
irrelevant to (2). The checker uses rational power-series coefficients
computed by \(P A'=\alpha P'A\), where \(P=w^n p(1/w)\) and
\(A=P^\alpha\). Thus it never approximates roots or assumes a conductor.

### 1.3 Exact boundary of this particular mechanism

Suppose a polynomially parameterized family \(q_\lambda\),
\(\lambda\in\mathbb A^M\), has fixed monic degree s, \(q_0=q\), is
primitive for every parameter and has the same finite delta for every
parameter. Then

\[
 q_\lambda-q\in V_\infty\quad\hbox{for every }\lambda.   \tag{7}
\]

To prove this, the generic separation degrees are each at least their
values at zero. Equality of the positive-weight sum (4) forces equality
term by term. Therefore every coefficient above the old leading separating
exponent vanishes identically as a polynomial in lambda. Its coefficient
at the old exponent can vanish nowhere: at such a parameter some separation
would drop, none could increase, and (4) would fail. A polynomial on complex
affine space having no zeros is constant. Those leading coefficients are
therefore the original ones, which is precisely (2).

This is a maximality statement only for fixed p, full affine polynomial
parameters, ALL-member primitivity and ALL-member constant finite delta.
It is not a necessary condition for cyclicity, and does not prohibit the
adjacent boundary adapter with an exceptional delta-changing member.

## 2. The precise separation-to-cyclicity input

For a primitive pair p,q let I impose membership in the original FULL
embedded completed local algebra at every finite singular point other than
an ordinary node. Such a point can have several analytic branches. Define
V=V_infinity intersect I.

**Lemma 2.** If \(m\in V\setminus\mathbb C[p]\), then
\(\pi_1(\mathbb A^2\setminus\Gamma)=\mathbb Z\).

This is the same fixed-p separation consumer addressed by the concurrent
adapter, reconstructed here to fix its exact use in Theorem T. It is not
promoted by C/301's review of its smaller radial-protected application.

### 2.1 Local profile near the actual member

At each original nonnode P the germs of m belong to its actual ring
\(A_P\subset\prod_j\mathbb C[[t-a_j]]\). They have equal residues on
its branches. The new marked local ring is contained in A_P, hence its
normalization quotient has length at least delta_P. Distinct normalization
branches remain distinct because all members are primitive by §1.

Every original transverse node persists by the two-variable implicit
function theorem on \(p(t_1)-p(t_2),q_\lambda(t_1)-q_\lambda(t_2)\).
For sufficiently small lambda these nodes and the marked nonnodes remain
in disjoint neighborhoods. They already contribute the full original
finite delta. Formula (4) forces equality, so there are no extra branches
or singularities anywhere in the finite plane, and the marked completed
local subrings equal A_P. Branch multiplicities consequently remain fixed.
This is the full-space profile argument of TEMPLATE-REPAIR/03 §§2--4,
C/265, with (4) replacing the coprime budget.

### 2.2 No persistent triple in the whole affine line arrangement

For a generic p-value u consider the lines
\(v=q(t_i)+\lambda m(t_i)\), where p(t_i)=u. The q-values are distinct.
On each irreducible component of the finite ordered-distinct-triple root
cover, a triple is either identically parallel, or its concurrence
determinant is not identically zero. For exactly two equal slopes this
follows by expanding the determinant. For three unequal slopes, a vanishing
determinant gives a rational concurrence parameter
\(-[q(t_1)-q(t_2)]/[m(t_1)-m(t_2)]\).

If constant, it makes that member nonprimitive, contrary to all-parameter
primitivity. If nonconstant, its image after deleting all exceptional loci
contains a Zariski-open subset of the parameter line. It therefore produces
new three-branch finite points for arbitrarily small nonzero parameters,
outside the finite p-values of the original marked nonnodes, contradicting
§2.1. There are finitely many triple-cover components, so one common u
makes the ENTIRE affine arrangement have only distinct ordinary double
intersections between its parallel classes.

### 2.3 Marked product and actual block fusion

Let \(h=[\mathbb C(p,m):\mathbb C(p)]\ge2\) and
\(b=[\mathbb C(t):\mathbb C(p,m)]\), so n=hb. Its generic p-fibre has h
parallel classes of b lines. Each new class meets the union of the preceding
classes in exactly the product of their degrees, at distinct finite points.
Oka--Sakamoto's product theorem therefore gives the abstract product
\(\prod_{j=1}^h F_b\).

The marking is not inferred from that abstract isomorphism. The natural
map induced by deleting all other classes is onto the product: on the
common generic vertical fibre, each actual meridian maps only to its own
class and these meridians generate that class factor. A finite product of
finitely generated free groups is Hopfian, so the natural surjection,
combined with the abstract product isomorphism, is an isomorphism. Here
Hopficity follows from residual finiteness: a nontrivial reduced free word
is separated by extending its partial path to finite permutations; finite
products remain residually finite; a surjective endomorphism permutes the
finite set of subgroups of each fixed finite index and cannot have a
nontrivial kernel separated by one of them.

In particular the actual class subgroups are normal, mutually commuting,
and generate in ONE fibre frame. The arrangement slice is the full affine
slice u=constant in the (lambda,u)-base, not merely the vertical line used
to name its meridians.

The resultant in v is monic over the full affine (lambda,u)-base. A
continuous section outside all roots is provided by one plus twice the sum
of the absolute values of its coefficients. Over the discriminant
complement there is a punctured-line bundle. Restoring a generic vertical
divisor over each discriminant component kills the base meridian modulo
the fibre image; the base is simply connected. Thus the full generic
fibre group, and therefore the arrangement group, surjects onto the
universal complement group G.

Take the ACTUAL large u-loop at lambda=0. It acts as a regular n-cycle on
the roots of the monic polynomial p(t)-u, hence transitively on the h
intermediate-field blocks. Its root-bound-section lift is nullhomotopic
in the full universal space. Transport carries each fibre meridian to a
conjugate in the transported block; normality of the factor images absorbs
these conjugators. All factor images in G are therefore equal. Since at
least two commute, G is abelian.

The incidence hypersurface is irreducible (it is the finite image of
\(\mathbb A^1_\lambda\times\mathbb A^1_t\)). Its meridians normally
generate the complement group: fill the hypersurface in simply connected
affine space and use transverse small disks to remove a nullhomotopy's
intersections. Meridians of an irreducible hypersurface are conjugate.
As G is already abelian, it is cyclic. Winding its reduced defining
polynomial sends a positive smooth meridian to 1 in Z, so G is infinite
cyclic. This does not infer pi_1 from H_1 alone.

### 2.4 Actual-member identification at the noncoprime scope

Choose a finite generic eta and coordinates \(b=v-\eta u,\ell_0=u\).
The dual rational functions \(\alpha=q'/p'\), \(\beta=q-\alpha p\)
satisfy \(d\beta/d\alpha=-p\); separability and \(\mathbb C(p,q)=\mathbb C(t)\)
make the dual parametrization birational. Thus bitangents, flexes, tangent
lines through singular points and singular-point joins give only finitely
many forbidden directions. The derivative pencil, after its fixed gcd is
removed, has finitely many repeated-root parameter values, by the critical
values of its nonconstant rational quotient.

For such an eta, write g for the common derivative factor and
\(G_0=\deg g=\sum (\text{branch multiplicity}-1)\). The original
bifurcation support has
\(N_0=\#\operatorname{Sing}\Gamma+s-1-G_0\) distinct values. By §2.1,
near zero the marked singularities/nodes and the simple roots of
\((q_\lambda'-\eta p')/g\) persist, and all their values remain distinct.
There is no escape: the finite delta budget is exhausted, and this residual
derivative has fixed degree and nonzero leading coefficient.

The actual directional resultant
\((-1)^s\operatorname{Res}_t(q_\lambda-\eta p-b,p-\ell_0)\)
is monic of degree s in ell_0. No whole b-line is in its discriminant at
any parameter because every member is primitive. The local distinct-graph
profile just proved shows that the reduced global discriminant has generic
b-degree N_0 and that both its leading coefficient and its b-discriminant
are nonzero at zero. These are precisely the hypotheses of the abstract
C/122 §1 line lemma; its proof is read with C/243 and C/266's no-escape
warnings. Inclusion of the original member therefore identifies its group
with G=Z. Coprimality has been replaced at EACH of its old uses, not dropped
by analogy. This proves Lemma 2.

## 3. A right-factor direction producer with a conductor repair

This lemma also gives a full-ring producer outside the special family (T).
Suppose \(d=(n,s)\), \(1<d<n\), \(n=dr,s=d\ell\), and the ACTUAL p has
\(p=A(H)\), with monic H of degree d and A of degree r. Then

\[
 \{C(H):\deg C<\ell\}\subset V_\infty.                 \tag{8}
\]

Indeed the p-roots split into r blocks of d roots with the same H-value.
Within a block all C(H)-differences vanish identically. Between different
blocks the leading H-values are \(\alpha z^d\) for distinct r-th roots
of unity alpha. The leading q-values are \(\alpha^\ell z^s\), which are
distinct since (r,ell)=1. Every direction in (8) has smaller degree. This
argument allows arbitrary lower coefficients in q; no right factor of q is
assumed.

If H belongs every original full finite nonnode algebra, Lemma 2 applies
to H itself, since \(0<\deg H<n\). A sufficient local test is that all
preimages of each such point have one H-value h and A'(h) is nonzero:
the convergent inverse of A at h expresses H as a power series in p with
the same branch choice on every preimage.

Here is an explicit repair when this test, or full-ring membership, fails.
Let P range only over points where H is not in the full local algebra.
For each normalization preimage a_j take a CERTIFIED conductor exponent
c_j. For each value h among their H(a_j), put

\[
 b_h=\max_{j:H(a_j)=h}\left\lceil
       c_j/\operatorname{ord}_{a_j}(H-h)\right\rceil,
 \quad M(U)=\prod_h(U-h)^{b_h},\quad e=\deg M.           \tag{9}
\]

Every \(M(H)D(H)\) belongs I: at an offending point all its branch tuples
lie in the original conductor, while at all other points it is a polynomial
in an element already in the ring. If \(e\le\ell-2\), choose j=e or e+1
which is positive and not divisible by r. Then
\(m=M(H)H^{j-e}\) has degree dj<s and cannot belong C[p], because its
degree is not divisible by dr. Equations (8)--(9) and Lemma 2 give cyclicity
and the complete-source exclusion. If e=ell-1 the same conclusion holds
when this last-degree direction is not in C[A], in particular when r does
not divide e. This is a sufficient test, not a claimed universal bound.

The control (C) has ell=3 and defeats the inexpensive full-ring producer.
The next sections treat it without asserting that (9) is always cheap.

## 4. Exhaustive generic-member construction for (T)

Consider the full affine coefficient space

\[
 q_C=H^\ell+ct^k+C(H),\qquad C\in\mathbb C[U]_{<\ell}.
                                                               \tag{10}
\]

Equation (8) gives all-member primitivity and constant finite delta. More
explicitly, inside a fixed H-block the differences are
\(c(t_i^k-t_j^k)\), nonzero because (d,k)=1. Across H-blocks the leading
terms differ as in (8). The separation degrees for one p-root are k for
the other d-1 roots of its block, and s=d ell for n-d roots outside it.
Consequently

\[
 2\Delta_{\rm fin}+dr-1=(d-1)k+d^2(r-1)\ell.             \tag{11}
\]

### 4.1 The original individual branches are all preserved

The only zeros of \(p'=rdt^{d-1}H^{r-1}\) are t=0 and H=0. At a root
of H, t is nonzero and the original derivative \(q'=ck t^{k-1}\) is
nonzero. These branches are smooth. At t=0, since a is nonzero,
\(H\) is a convergent function of \(p\) by the inverse of \(U\mapsto U^r\)
at a. Subtracting that function's ell-th power from q gives exactly
\(ct^k\), while \(p-a^r\) has order d. Thus this individual branch has
Puiseux type (k,d), is smooth for k=1, and has
\(\delta_0=(k-1)(d-1)/2\). Every C(H) belongs its individual analytic
ring. At all remaining parameters the branch is smooth, so its individual
ring is the normalization ring and again contains every C(H).

Thus every direction in (10) preserves EACH individual finite analytic
branch; it need not have equal residues across branches at the SAME point.
That distinction is the purpose of the construction.

### 4.2 Only the stated branch and ordinary nodes occur generically

There is a nonempty Zariski-open subset of (10), meeting every analytic
neighborhood of C=0, with the following exact finite profile: the one
unibranch (k,d) point at t=0 when k>1, and otherwise only ordinary nodes.
Here is an exhaustive proof, including the critical p-fibres.

The p-critical values are 0 and a^r. At u=0 the d roots of H=0 have
pairwise distinct q_C-values, because the values ct^k are distinct. The
condition that q_C' vanish at one of these roots is a proper affine
hyperplane in the coefficients of C; it does not contain C=0. At u=a^r,
all possible collisions between different H-blocks are likewise proper
hyperplanes, since evaluation at distinct H-values is separated already
by 1,H. Remove these finitely many hyperplanes. The origin branch is then
isolated in its image and no collision occurs at either critical p-value.
Its type remains (k,d) by the exact local expression above.

Away from these values, ordered distinct pairs of p-roots form a finite
etale cover of an open u-line. Pairs in the same H-block never collide.
For a pair in different blocks, varying just C=Lambda H gives concurrence
parameter

\[
 \Lambda=-\frac{q(t_i)-q(t_j)}{H(t_i)-H(t_j)}.            \tag{12}
\]

On each irreducible pair-cover component this is a nonconstant rational
function: on every end over infinity its degree is d(ell-1)>0. Such a
function has finitely many finite critical values. Removing them and the
finite values arising at the excluded fibres gives simple collision
zeros, hence transverse tangent vectors, on every component. Equivalently
the full algebraic pair-incidence over (10) has a proper tangency
 discriminant. This proves that the no-tangency locus in the full space
is nonempty and open; it does not assume generic transversality at infinity.

For triple images, two equal H-values are impossible by the within-block
separation. Three distinct H-values impose two independent affine linear
conditions on C, because evaluation of 1,H,H^2 has rank three (ell>=3).
Each triple-root cover is one-dimensional. Its triple-incidence therefore
has dimension at most dim(parameter space)-1, and its constructible image
has proper algebraic closure. There are finitely many components. Remove
these closed subsets. Fourfold and higher images contain triples and are
also removed. For r=2 there are only two H-blocks, so the triple exclusion
is automatic.

Finally, away from zeros of p' every individual branch is immersed. All
zeros of p' were treated explicitly above. These arguments exhaust finite
unibranch singularities, pair tangencies and images with at least three
preimages. There is no remaining finite singularity type. Nonempty open
conditions in the irreducible affine space intersect, proving the claim.

For reference, (11) minus the one branch delta gives the generic node count

\[
 N=\frac{d(r-1)(d\ell-1)}2.                             \tag{13}
\]

This count is a consequence, not the exhaustion argument. No bounded
computer search establishes §4.2.

### 4.3 The generic complement is cyclic

At such a generic member the only possible nonnode is the t=0 branch,
where H is a convergent function of p. Thus H belongs its FULL finite
nonnode algebra. Equation (8) and Lemma 2 give

\[
 \pi_1(\mathbb A^2\setminus\Gamma_C)=\mathbb Z.          \tag{14}
\]

This is a statement about the target curve, not an assertion that it is the
nonproper divisor of another Keller map.

## 5. The marked geometric adapter, including infinity

Fix the ORIGINAL member C=0 of (10), without assuming its finite contacts
are generic. Choose disjoint small balls B_P about all its finite singular
image points, with transverse boundary links. Name each analytic branch
by its original normalization parameter. Choose a smooth original normal
meridian outside these balls and common paths in the exterior from a
single basepoint to all ball collars. No independent rewhiskering of a
local group is permitted.

Choose a generic sufficiently small C_* supplied by §4 and use the path
C=tau C_*, 0<=tau<=1. The following constructions provide the actual
hypotheses of C/168 §§4--5 and C/170, rather than assuming them from a
delta count.

### 5.1 Individual branch-pair maps

At a singular individual branch of the original curve, C_*(H(t)) is a
convergent function of p(t), by §4.1. At a smooth branch every analytic
function of its normalization parameter is a convergent function on that
branch. In either case choose a convergent ambient extension f_j(u,v)
of C_*(H(t)) near that original branch. Such an extension at a smooth
branch follows from the local smooth coordinate; at t=0 it is the explicit
inverse-power function of p. Then

\[
 (u,v)\longmapsto (u,v+\tau f_j(u,v))                  \tag{15}
\]

maps the original parametrized branch to the deformed branch EXACTLY.
For C_* sufficiently small its Jacobian is invertible on the chosen
neighborhood. Translations of the branch origin are included. Different
branches of one singular point can have different f_j and different
residues. We use separate pair maps, not a nonexistent common analytic map
of their singular union.

Shrink the branch neighborhoods and balls once so that these maps cover
the entire chosen local normalization disks and the boundary annuli for
all tau in the compact interval. Each branch pair and its normal circle
bundle is therefore identified along this path. The singularity of an
individual branch neither splits nor changes knot type.

### 5.2 Collision-free ends over the ACTUAL p-projection

For |u|>R choose the n roots of p(t)=u locally. There are no critical p-values
there. The moving punctures are

\[
 v_i(\tau,u)=q(t_i(u))+\tau C_*(H(t_i(u))).
\]

For roots in one H-block the perturbation of their difference is zero.
For roots in different blocks its ratio to their original difference is
O(|u|^{-1/r}), uniformly in tau and on the finite root cover. Increase R
so the modulus is less than 1/2. Hence all moving punctures are distinct
for all tau, and there is no escaping collision on any infinity end.

This gives a direct ambient isotopy over the exterior u-annulus. One
explicit construction chooses, in each v-plane at each tau, disjoint disks
around the moving punctures of radius less than one quarter the minimum
pairwise distance. A smooth bump vector field equals
\(\partial_\tau v_i\) at the ith puncture and is supported in these
disks. A smooth positive minorant may be used instead of the nonsmooth
minimum. The formula is symmetric under the root permutations, hence
descends from the root cover. Its flow fixes u and carries each labeled
puncture to v_i(tau,u). For fixed u and compact tau the support is bounded,
so the flow exists throughout; on compact u-subsets all bounds are uniform.
This supplies a diffeomorphism of the entire exterior, not merely a
comparison of local semigroups or link pictures. Normal orientations and
branch labels vary continuously from the identity.

### 5.3 One compatible finite exterior and common collars

Between |u|=R and the ball boundaries, the original curve is a compact
embedded smooth surface with boundary after restriction to a sufficiently
large v-cylinder. Monicity of p bounds all normalization parameters over
bounded u, and then q_tau bounds v uniformly. Thus this cylinder contains
all its relevant pieces. Smallness of C_* makes the new pieces normal
graphs over the old ones: immersion persists, and compactness excludes
new double points away from the chosen balls. All finite new contacts lie
inside those balls.

At every ball boundary the original branches are disjoint smooth links
and transverse to the sphere. Their small deformations have a simultaneous
labeled collar isotopy. Extend the velocities of these links to their
normal tubular neighborhoods, taper them off, and use a partition of unity
on the smooth exterior. On the overlap with |u|>R use the field from §5.2.
The fields have the same prescribed velocity on the curve, so the patched
field does also. It is compactly supported on the remaining finite piece.
Before matching a local map (15) to a fixed sphere, use transversality to
reparametrize its smooth boundary annulus: the inverse image of the sphere
is a small graph over the original normalization boundary circle. Moving
that circle to the graph keeps the singular core fixed. This deals with
the fact that (15) initially maps the ball to a nearby, rather than the
identical, ball.

The patched flow supplies ONE exterior pair identification matching all these
collars and the infinity identification.

For each individual branch-pair map (15), adjust its extension on its smooth
boundary annulus to this chosen common collar map. This is a relative
isotopy extension on a tubular neighborhood: the two boundary isotopies
start at the identity and trace the same parametrized link, so their
relative normal-bundle isotopy extends over the annulus. Extend the
correction slightly inward and taper it to zero before the singular core.
Concretely, pull the common collar map back by the individual pair map.
Their difference is a path of self-maps of the original individual link
pair starting at the identity. Apply this path with a collar coordinate
cutoff, equal to the full parameter at the sphere and zero before the
singular core. This extends the relative correction without choosing an
independent boundary mapping class. Thus it does not change (15) near that
core. The correction depends
continuously on tau and is the identity at tau=0. No knot mapping class or
Dehn twist is inserted independently.

The result consists of individual branch-pair identifications, their
peripheral tori, and the common full-link collar map, all obtained along
the SAME path. Deleting other branches commutes with these identifications
on based fundamental groups: use the same collar homotopy and the same
exterior connector for each deletion. This is the actual diagram required
in C/170. In particular the diagram is stronger than equality of singular
counts, unbased group isomorphism, or arbitrary conjugate local subgroups.

## 6. Transport of the actual action, without a fictitious source

Assume for contradiction that the original Gamma is the complete reduced
nonproper divisor of a polynomial Keller map F of degree mu>1. C/201--202
supplies its finite normal cover Y, the open original source X=A^2, no
isolated omissions, and a full source-SNC boundary with S^3 plumbing
boundary. Over the original complement the cover is connected and gives
an actual transitive action rho_0 on its original mu sheets Omega.

At a ball B_P write L_P for the complement group, K_j for the group after
deleting all analytic branches but j, and N_j for the normal closure of
an actual meridian of branch j. The source boundary argument in T123
`higher-singularities/01` §§1--3, as reviewed in C/126, says that distinct
missing analytic branches cannot meet over a finite point. Each local
cover orbit is owned by at most one missing target branch. Therefore the
moving supports of rho_0(N_j) for different ANALYTIC branches are disjoint.
This applies even when the branches belong to one global irreducible Gamma;
it does not split a cusp's transverse-slice loops into fictitious branches.

The local deletion map

\[
 q_0:L_P\longrightarrow\prod_j K_j
\]

is onto and has kernel normally generated by [N_i,N_j], i not equal j.
The Wirtinger proof is explicit: forcing cross-branch commutation identifies
consecutive under-arcs at mixed crossings; the remaining self-crossing
relations are precisely the knot presentations after the other branches
are deleted. Reverse maps fix every arc generator. Hence disjoint source
supports give a unique factor action \(\bar\rho_P\) with
\(\rho_0|_{L_P}=\bar\rho_Pq_0\), as in C/168--169.

For the deformed branches in this SAME ball, §5 identifies each individual
K_j and its peripheral marking. Compose the new deletion map q_* with
\(\bar\rho_P\). This new deletion map is onto even when the branches
now intersect at several points: each single deletion is onto by general
position; the normal closure of a meridian of piece j maps to the normal
closure of a knot meridian in K_j, which is all K_j, and to the identity
in every other factor. These supported images generate the product.
Thus the new local action has EXACTLY the same image in Sym(Omega).

The marked collar/deletion diagrams of §5 make this local action agree
with rho_0 transported on the common exterior. Using the chosen common
connectors, van Kampen glues them to

\[
 \rho_*:\pi_1(\mathbb A^2\setminus\Gamma_{C_*})
           \longrightarrow\operatorname{Sym}(\Omega),
 \qquad \operatorname{im}\rho_*=\operatorname{im}\rho_0. \tag{16}
\]

Equality follows because exterior and local piece images generate both
images, and each such image was preserved in the same based frame. This
is not just normal generation or conjugacy of unrelated local subgroups.

The actual retained local systems can also be kept. On a local orbit only
its owner branch can be missing; the other branch factors preserve the
retained set. Along an individual branch, prime continuation in the actual
finite normalization preserves retained versus missing status, and the
actual boundary torus therefore preserves its retained set. These are the
C/169 peripheral hypotheses, not an inference from fixed cardinality.
The same deletion/peripheral diagrams carry these sets to the perturbed
pieces and glue them with the unchanged exterior sets, by C/170. In
particular the chosen exterior meridian has EXACTLY its original action
and its original retained fixed sheet.

No finite or polynomial Keller source for Gamma_C* has been constructed or
assumed. Its group is being used only to represent the unchanged original
image on the unchanged Omega. All source boundary and retention assertions
remain assertions about the original F.

## 7. Completion of Theorem T

By §4.3 the domain of rho_* in (16) is Z, generated by a positive smooth
meridian. The original irreducible divisor has a retained smooth preimage:
if h defines Gamma, h(F) is a nonconstant polynomial by dominance. Its
zero set has a curve component; etaleness prevents its contraction, so its
image is dense in Gamma. Choose the exterior smooth basepoint in this
image, avoiding the finitely many exceptional points and the contact balls.
Etaleness at its retained preimage makes its primitive meridian fix one
original sheet. Section 6 preserves that actual meridian and sheet.

A transitive cyclic action whose generator fixes a sheet has just one
sheet: transitivity makes the generator a single cycle. Thus mu=1,
contradicting mu>1. This proves Theorem T for all parameters and integer
ranges stated in (T).

If needed, the already-reviewed degree-one suffix returns the four inverse
identities for a source to which the contradiction has reduced degree.
No arbitrary Keller source has been shown to have a divisor of form (T).
Consequently the unrestricted target in docs/target.md is not established.

## 7A. Structural extension: proof of theorem G

Use the full affine family q_C=q+C(H), deg C<ell. Section 3 gives strict
infinity separation for every direction, all-member primitivity and the
constant finite delta budget. Condition (G1) means that different
normalization parameters with the same H-value NEVER have equal q_C-values;
this property is unchanged throughout the family.

Every individual finite branch of the ORIGINAL member is preserved. At a
parameter with A'(H) nonzero, the inverse of A expresses H as a convergent
function of p, giving the exact local coordinate change (15). At a
parameter with A'(H)=0, condition (G2) says q' is nonzero, so the branch is
smooth and C(H(t)) again extends convergently from it. These two alternatives
are exhaustive, including all ramification points of H. Thus the branchwise
construction in §5.1 does not need a monomial germ or one distinguished cusp.

We next verify every generic-profile assertion needed to replace §4.2.
The finite critical parameters of p split into H'=0 and A'(H)=0. At a
zero of H', the derivative q_C'=q' is unchanged. The original singular
branches there have A'(H) nonzero by (G2), so their exact analytic types
are preserved by the local target change above. At a zero of A'(H),
nonvanishing of q_C' removes a proper affine hyperplane (or removes
nothing if H'=0); it holds at C=0. Hence a generic member has exactly the
original singular normalization parameters and no additional singular
individual branch.

There are finitely many p-critical VALUES and finitely many distinct
normalization points over them. For pairs among these points with the
same H-value, (G1) prevents collision for every C. For different H-values,
evaluation of C separates them, so equality of q_C-values is a proper
hyperplane. Remove those finitely many hyperplanes. Each singular branch
is now isolated at its image; in particular every finite nonnode remaining
there is unibranch, and H belongs its full completed local ring because
A'(H) is nonzero. Smooth points of these critical fibres have distinct
images as well.

Off the critical p-values, the root-pair and root-triple arguments of §4.2
apply literally: same-H pairs never collide by (G1); different-H pair
concurrence along Lambda H is a nonconstant rational function of degree
s-d at every infinity end, so only finitely many parameter values are
critical on each pair-cover component. For a triple with distinct H-values,
evaluation of 1,H,H^2 has rank three; a triple with a repeated H-value is
impossible. The resulting proper algebraic bad loci leave a nonempty
Zariski-open parameter set, meeting every analytic neighborhood of zero.
Every other singularity is an ordinary node. This proves generic-profile
coverage for arbitrary finite branch types under (G), not by assuming that
an arbitrary deformation is equisingular.

At a generic sufficiently small C_*, H therefore belongs the full finite
nonnode ring, and it is a non-shear direction by deg H=d<n. Lemma 2 makes
the target complement cyclic. For the ORIGINAL member, §5.2 applies because
(8) gives the same strict ratio estimate on every exterior root pair:
within an H-block the perturbation difference is zero, and across blocks
it has degree at most s-d below the original degree-s separation. The
compact exterior and the individual branch maps just verified give §5.3's
same-path collar identifications. The actual-source action transport of
§6 and the fixed-retained-meridian argument of §7 now force mu=1.
This proves G at every stated hypothesis, without any genericity assumption
on the ORIGINAL finite contacts.

The family (T) satisfies (G1): equal H and q imply equal t^d and t^k,
and coprimality (d,k)=1 makes the parameters equal, including t=0.
It satisfies (G2): A'(H)=rH^(r-1) vanishes only at H=0; there t is nonzero
because a is nonzero, and q'=ck t^(k-1) is nonzero. This checks the full
source application of T as a subclass of G.

A nonmonomial calibration outside the displayed form (T) is
H=t^3+t+1, A(U)=U^2-U, p=A(H), q=H^3+t. Here t=q-H^3 proves (G1),
and the exact gcd of 2H-1 with q' is one, proving (G2). The checker
verifies both identities; no finite node enumeration is used for this
application of G.

The injectivity hypothesis is not a decorative substitute for birationality.
Take H=t^2-1, p=H^2, q=H^3+tH. The parameters 1 and -1 have H=q=0,
although the pair (p,q) is birational and q'=2 at both parameters.
For every deformation by C(H) their images still coincide. Their
p-derivatives vanish and their q_C-derivatives are nonzero for generic C,
so their two smooth branches stay tangent: generic nodes cannot be asserted.
Moreover H'/q' is 1 at one branch and -1 at the other, while p' is zero
at both, so H is not in the FULL ring at the original contact even though
its residues agree. This is an exact coefficient-level control against
deleting (G1) or treating equal residues as full algebra membership.
Theorem G does not declare this control a Keller counterexample.

## 8. Exact rigid and positive controls

### 8.1 The two composite examples

For H=t^3+a, p=H^2, q=H^3+ct^2 with a,c nonzero, set
\(z=p^{1/6}\). Exactly,

\[
 H(T(z))=z^3,\quad T(z)=z(1-az^{-3})^{1/3},
 \quad Q(z)=z^9+cz^2(1-az^{-3})^{2/3}.
\]

Thus \(e_2=9,e_3=2,e_6=9\). Conditions (2), or their exact matrix, give

\[
 V_\infty=\langle1,t,t^3,t^6\rangle.                   \tag{17}
\]

For a=c=1 the only nonnode is the isolated cusp at zero. Its branch ring
is \(\mathbb C[[t^2,t^3]]\), so membership removes the t coefficient;
\(V=\langle1,H,p\rangle\). The checker certifies twelve transverse nodes
and no other singularities by the complete divided-difference eliminant
and the rational partner certificate in `certificate.json`.

For a=1/2,c=1/4, the origin and -1 have common image (1/4,1/8), with
H-values 1/2 and -1/2. These are its only preimages: the exact gcd of
p-p(0) and q-q(0) is \(t^2(t+1)\). The derivative gcd of p,q is t, so
-1 is smooth. Its p-derivative is nonzero while the cusp has vertical
p-tangent; their intersection multiplicity is two. The mixed point has
delta 1+2=3 and the rest of the finite curve has ten ordinary nodes.

At the cusp, a direction in (17) must have zero t coefficient. It is then
a polynomial of degree at most two in H. Equality of its residues at H=1/2
and -1/2 removes its linear H coefficient. Consequently

\[
 V_\infty\cap I=\langle1,p\rangle,
 \qquad H\in I_{\rm individual}\setminus I.            \tag{18}
\]

These necessary constraints are also sufficient because 1,p belong every
full local ring. This is an exact full-ring rigidity result, not merely
a failed dimension test. Theorem T nevertheless excludes (C) as a COMPLETE
Keller nonproper divisor by branchwise transport.

The complete primitive divided-difference resultant in the mixed control
has exceptional factors \(x^4(x+1)^2\) and a squarefree residual degree-20
factor. On that residual the penultimate subresultant is linear in y with
unit leading coefficient. It gives a unique non-diagonal partner, and the
Jacobian determinant has gcd one with the residual. At the exceptional
parameters its common factor \(x^2(x+1)\) vanishes: one MUST solve the
original equations there, rather than substitute into the cancelled
partner formula. The initial exploratory all-node shortcut detected this
failure; the final certificate treats the mixed point separately.

The second low-degree handoff is H=t^3+4, p=H^2, q=H^5+512t^2.
The origin cusp and t=-2 smooth branch have common image (16,1024).
Their intersection multiplicity is two, so the conductor exponents of the
FULL mixed ring are (4,2). This also follows directly from the three
independent columns 1,p-16,q-1024 in the six-dimensional normalization
jet space; all products of two maximal-ideal generators vanish modulo
these exponents, and the conductor formula is checked from the cusp
conductor 2 plus intersection multiplicity 2, and the smooth conductor
0 plus the same intersection multiplicity.

The checker computes the literal coefficient jets, not just equal residues:
V_infinity is C[H] of H-degree <5 plus C*t, while its intersection with
this full mixed ring is exactly span(1,p,p^2). One vanishing factor in
H(p-16) fails membership; the square H(p-16)^2 repairs membership but has
degree 15, equal to q. At lambda=-1 it cancels the leading term and drops
the degree to 9. Thus this second residual is also beyond the full-ring
fixed-degree producer. It satisfies G nevertheless, so the source action
repair applies without that forbidden degree change.

### 8.2 Literal infinity rings and certified conductors

For either composite example, with w=1/t,

\[
 X=p/q,\quad Z=1/q,\quad
 Y=Z-X^3=(2ct^2H^3+c^2t^4)/q^3.
\]

Their orders are ord X=3 and ord Y=16, with nonzero coefficients. The
change (X,Z) to (X,Y) is a plane formal automorphism. Relatively prime
orders give one Puiseux pair (3,16), conductor (3-1)(16-1)=30, and
infinity delta 15. One can see the conductor directly without estimating
from ranks: after setting X=v^3, the monic Weierstrass branch has basis
1,Y,Y^2 over C[[v^3]], with distinct residues of their orders modulo 3;
its value semigroup is generated by 3 and 16 and its largest gap is 29.
Successive leading-term subtraction, complete in the v-adic topology,
contains every series of order at least 30. This ideal is unchanged by
passing between v and w.

C/304's polynomial-part dictionary has only the candidate H beyond 1,p
in degree (6,9). Exactly,

\[
 H/q-X^2=ct^2H/q^2
\]

has order 13, a gap of the (3,16) semigroup. Thus H/q is not in the
literal embedded infinity ring, and
\(W_\infty=W=\langle1,p\rangle\) in both examples. The checker also
computes the actual embedded-ring coefficient matrix at the certified
cutoff 30; it does not decide membership from leading orders alone.

For comparison with the prior normal-order packet, B=16 and 2s-B=2 here.
Its radial-plus-strict-low-degree space adds at most t to W_infinity, and
the cusp removes t. That producer too is silent. No claim is made here
about every later boundary extension of that packet.

### 8.3 Required controls and boundary mutations

* For p=t^4+t, q=t^6+t^5 the certified conductor is 6 and the old useful
  direction t^2-t+1 survives. The same-valuation t^2 does not. This is a
  calibration, not a newly excluded sector.
* For p=t^4+t, q=t^6+(3/2)t^3 the exact identity
  Z+(3/4)Z^2-X^3=(1/8)w^15/(1+(3/2)w^3)^3 gives type (2,15) and conductor
  14. The protected space is only 1,p. Cutoff 7 falsely admits t^2;
  cutoff 14 rejects it. Its fixed-p separation e_2=-3 also requires
  negative Laurent terms. Adding t^2 changes finite delta from 3 to 4,
  so strictness cannot be erased from the all-parameter budget theorem.
* For p=t^2,q=t^7 the literal infinity ring is C[[w^5,w^7]], conductor 24.
  It contains p/q but not p^2/q. Thus W_infinity is not a C[p]-module.
* Finite-only directions fail for p=t^3,q=t^6+t^4,m=t^4: q-m=p^2 is
  nonprimitive. The nonlinear family p^2+(1+lambda^2)t^4 degenerates at
  lambda=i as well. Merely changing parameterization does not fix it.
* Infinity-only directions fail for p=t^9,q=t^10,m=t^4: infinity is smooth,
  but t^4 is not in the original finite branch ring C[[t^9,t^10]].
* Dropping r>=2 makes H a p-shear. For p=t^3+1,q=p^2+t^2 a lawful target
  shear gives the cusp (t^3,t^2), whose torus-knot group is nonabelian
  (its standard presentation maps onto S_3). No cyclic conclusion is made.
  Dropping c!=0 or (d,k)=1 allows nonprimitive parameterizations; dropping
  a!=0 loses the inverse of U^r at the origin and the branchwise proof.
* Abstract transitivity alone supplies no retained fixed sheet: the regular
  action of Z on mu>1 points is transitive. Independent conjugation of
  local images can also change their generated subgroup: in S_3 two
  identical transposition subgroups generate C_2, whereas conjugating only
  one to a different transposition yields S_3. This is why §5 keeps ONE
  exterior/collar/connector system and §6 proves image equality there.

The script supplies rational algebra controls, not a topological oracle,
an independent review, or an exhaustion of arbitrary sources.

## 9. Residual and exact evidence boundary

**Established in the supplied algebraic argument / AUTHOR pending review:**
the right-factor producer (8), its conductor repair (9), the all-degree
family construction (10)--(14), the marked branchwise geometric adapter
§5, the structural extension §7A, and their actual-source compositions G and T. The full-ring rigid
control (18) and all literal matrix/resultant certificates are exact.

**Reviewed imported scope, not new self-review:** C/301's conditional
protected-cyclicity theorem; C/122's abstract line lemma; C/290's marked
parallel-slice mechanism at its stated scope; C/168--170's conditional
source-action transport; C/126 and C/201--202's actual-source hypotheses.
The general separation application and §5 need a fresh reconstruction.

**First still-open universal implication:** an arbitrary actual complete
irreducible special-infinity Keller divisor has not been forced into structural class (G), its explicit subclass (T),
the right-factor/full-ring class (8)--(9), another reviewed cyclic class,
or a geometrically constructed actual-sheet core. Indecomposable p,
different right-factor degrees, failure of (G1) or (G2), unbounded rigid
negative-tail constraints, and individual-branch restrictions outside these
classes remain possible residuals.
Reducible complete supports are not covered by Theorem T. The inequality
\(\delta_{\rm bad}<h_\infty-h_R\) remains only a sufficient test and is
not asserted on this residual.

No full JC2 claim, universal direction-existence claim, finite final degree
list, independently reviewed status, or Lean certification is made.

## References and import scope

1. Oka, M.; Sakamoto, K. *Product theorem of the fundamental group of a
   reducible curve*. J. Math. Soc. Japan 30(4) (1978), 599--602.
   DOI: 10.2969/jmsj/03040599. Original J-STAGE PDF theorem page 599 and
   presentation page 601 inspected, including screenshots. Used only for
   the abstract product under the maximal distinct finite-intersection
   hypothesis. The natural marked product is proved in §2.3.
2. Stacks Project, tags 0BVH and 0C3Q: trace discriminant of a finite free
   algebra; normalization quotient defining delta and compatibility with
   completion. The basis-change and degree identities are proved in §1.1.
3. Repository C/122 §1; C/243; TEMPLATE-REPAIR/03 §§1--5 and C/265--266;
   canonical-parallel-slice-rigidity with C/290; infinity-protected notes
   with C/298, C/301 and dictionary/C/304. All actual statements and the
   named scope warnings were read. The C/298 checker was inspected; this
   packet runs its own separate rational checker and does not claim a replay
   of every repository test.
4. Repository C/168 §§2--5, C/169--170; T123 higher-singularities/01 §§1--3
   with C/126; C/201--202. These supply the local action quotient and actual
   source, not the exterior geometry newly constructed in §5.

The literature and novelty ledgers were read. No priority or published
novelty claim is made; §1 acknowledges the concurrently assigned separation
work. New shared bibliography entries, if needed, are proposed only in
`integration.md` because this session does not own shared files.
