# The actual peripheral envelope: a uniform index theorem and its precise limit

Date: 21 September 2026. Author: GPT-6 Astra Pro.
Status: **AUTHOR-PROOF / independent review pending. NOT PUSHED.**
Assignment: `C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION`.
Initial live main: `2657acd48a9351cdb3c1a2cc207c6fba19f4527e`.
Construction checkpoint: `82a7b29a4d2297072d098838974b07fe7e1942ef`.

This packet does **not** close the assigned producer. It proves a uniform
geometric statement about the *actual* based curve complement, then gives an
all-degree algebraic falsifier of a tempting way of composing that statement
with C/284--285. The first theorem is not a finite enumeration or an assumption
that a good corridor exists. The falsifier is not a polynomial Keller map.

The separate active `session-astra-two-critical/` lane is not edited or
reproduced. Its projection/realification work and the Codex corridor owner
remain independent. Here the attack uses compact neighborhoods and Nori's
weak Lefschetz theorem, rather than projection critical-point counting.

## EXACT TARGET

For every original polynomial Keller source and complete irreducible canonical
R1 divisor at the node-plus-unibranch scope of the assignment, produce one
connector per bad point inside its actual retained normal tube, so that the
resulting local images generate the actual connected-cover permutation image.
The consumer is C/284--285. The full universal target remains OPEN.

## FIRST UNSUPPORTED BRIDGE

The proved neighborhood index bound below includes the tube group Gamma;
the proved generation statement includes the actual node comparison loops.
Removing these additional generators while keeping one local group per bad
point in the retained frame is not proved. The algebraic envelope-equality
replacement is refuted by controls.md, not by a Keller counterexample.

## 1. Exact objects and statements

Let C be the reduced image of a finite birational polynomial normalization

    nu: A1 -> A2,     t |-> (p(t),q(t)),
    deg p=r, deg q=s,     2 <= r < s,     gcd(r,s)=1.

Take monic p and q as in the assignment. Assume the finite singularities
are N ordinary nodes and k unibranch singular points y_1,...,y_k. The latter
may have arbitrary analytic types. Write delta_bad for the sum of their delta
invariants. Put

    V=A2\C,  G=pi1(V,b0),
    Gamma=image[pi1(P,b0) -> G],

where P is one sufficiently small actual oriented normal-circle tube over
C_smooth. Radii can vary; only a compact core and finitely many paths will
be needed. Choose every local-group whisker tau_i in this same P, and put

    K_i=image[pi1(B_i\C,b_i) -> G] using tau_i,
    E=<Gamma,K_1,...,K_k>.

E is called the peripheral envelope in this packet. It is an ordinary
subgroup, not a normal closure. Replacing any tau_i by another path in P
conjugates K_i by an element of Gamma; consequently E is unchanged.

**Theorem A (actual node-handle generation).** For k>=1, compatible choices
can be made together with one actual comparison loop g_j per ordinary node
such that

    G=<K_1,...,K_k,g_1,...,g_N>.                         (A)

The g_j are not asserted to be tube loops or to preserve retained labels.
For k=0 replace the empty local list on the right by a positive smooth
meridian m. At a node the two branch meridians, in the first branch frame,
are m and g_j m g_j^(-1), up to the choice of orientation of g_j.

**Theorem B (actual finite-index envelope).** With any tube-compatible
whiskers,

    [G:E] <= floor(rs/(rs-2N))
           = floor(rs/(r+s-1+2 delta_bad)).             (B)

In particular E=G if 4N<rs. For every representation rho of the actual
complement group,

    [rho(G):rho(E)] <= [G:E].                           (B-rho)

This includes, without replacement, the original Keller-source sheet action.

**Corollary B1 (canonical R1).** Use the literal canonical definition

    I={f in C[t]: its full formal germs belong to the original completed
                   local algebra at every non-nodal finite point},
    L0=I intersect C[t]_(<=s-1),
    L0=C[p] intersect C[t]_(<=s-1).                      (R1)

Then

    [G:E] <= floor(rs/(r+3s-3-2 floor((s-1)/r))).         (B1)

In particular **E=G for every such canonical R1 curve with 2<=r<=5**,
without a bound on s or on analytic singularity type.

B1 does NOT assert that <K_i>=G. Even E=G is insufficient for that
inference; `controls.md` proves this by an explicit uniform marked-group
construction satisfying retained, node, Euler, and stabilizer tests.

## 2. Infinity geometry on the original target

Compactify the original target by P2 and resolve only its boundary and the
unique infinity branch of C. Denote the resulting smooth projective surface
by S, its boundary by D_infty, and the strict transform by Cbar. No finite
singularity is changed. In particular

    S\D_infty=A2,    S\(Cbar union D_infty)=V.

The projective curve has degree s and its normalization is P1. In the chart
at its infinity point the coordinate orders are s-r and s. These are
coprime. The subtractive Euclidean resolution, including the final
multiplicity-one separation from the boundary crossing, has multiplicities
m_a satisfying

    sum_a m_a^2=s(s-r),   sum_a m_a=2s-r-1.

For completeness the first identity follows inductively from
S(a,b)=a^2+S(a,b-a)=ab when a<b, with S(1,1)=1; the second follows by the
same subtraction with terminal value one. Higher coefficients cannot change
these leading coprime orders or the final transverse separation. Thus Cbar
meets D_infty at one smooth transverse point and

    Cbar^2=rs,
    N+delta_bad=(r-1)(s-1)/2.                           (2.1)

The latter follows from the plane genus formula and the infinity delta
(s-r-1)(s-1)/2. These are the calculations of C/01--02; the proof here
spells out which compactification is used. The number r is a coordinate
projection degree, not the Keller degree mu.

## 3. A based neighborhood calculation retaining the node handles

Delete mutually disjoint small branch neighborhoods from the normalization
P1 at the preimages of the N nodes, k unibranch points, and the infinity
point. Its remainder A is a sphere with 2N+k+1 holes. The normal-circle
bundle over A is a compact core of P. Choose a cut system on A, lift its
stems to P, and use these very lifts for all cusp and node branch collars.
The normal bundle on A is topologically trivial, but no choice of its
trivialization is used to change a whisker later.

A small neighborhood U of Cbar is assembled from this bundle's disk
thickening and the local balls at the deleted points. Work throughout in
U\(Cbar union D_infty). The following is ordinary based van Kampen, or
van Kampen for groupoids when an intersection has two components.

* At a unibranch point the local ball meets the core through one connected
  torus collar. Its full local group contributes K_i with the chosen tube
  stem. In particular it contains the transported positive normal meridian
  m. Its boundary longitude is also in K_i; a framing change multiplies
  this longitude by a power of m and does not alter this membership.
* At a node the complement of the two transverse coordinate axes has group
  Z^2, generated by its positive branch meridians. There are TWO distinct
  branch collars in the intersection with the core. Adding the first gives
  the usual amalgamation; adding the second requires one comparison loop
  g_j. Explicitly, take the stem to the first collar, a path inside the node
  complement to the second collar, and the reverse second stem. Normal
  meridians are therefore conjugated by this actual loop. The two tube
  base loops around the node preimages lie in <m,g_j>: in product node
  coordinates each is the other branch meridian, possibly multiplied by a
  normal-framing power of m. No assertion g_j in Gamma is made.
* At infinity Cbar and D_infty are transverse coordinate axes. Its local
  complement has group Z^2. Both generators are already supplied by the
  one boundary collar: a normal meridian and the normalization's infinity
  boundary loop. It contributes no comparison loop.

The fundamental group of the circle-bundle core is generated by m and lifts
of the puncture loops of A. Cusp puncture loops are in the respective K_i;
node puncture loops are in <m,g_j>; the infinity loop is a product of these
up to a power of m. Hence the image of the neighborhood group is precisely
generated by the K_i and the g_j (include m separately when k=0).

Nori, Corollary 2.4, applies on the smooth projective S to the irreducible
Cbar with Cbar^2=rs>0 and the closed divisor Cbar union D_infty. It makes

    pi1(U\(Cbar union D_infty)) -> pi1(V)

surjective. This proves (A). The theorem does not infer vanishing relations
from an incidence graph: it retains the actual comparison loops caused by
its disconnected node overlaps.

## 4. Separate the nodes, not the unibranch singularities

Let h:H->Cbar->S be the partial normalization that separates exactly the two
branches at each ordinary node and changes nothing at the unibranch points
or at infinity. H is an irreducible reduced projective curve homeomorphic
to P1, though it may still be singular. Locally its map to S is an
embedding: at a node use one smooth branch, and at a unibranch point use
the original entire plane-branch germ. Thus it induces injections on
Zariski tangent spaces.

Nori's neighborhood construction, sections 1.8--1.12, supplies a connected
complex surface U_nu, a Cartier embedding H in U_nu and a locally invertible
holomorphic map

    q:U_nu -> S,    q|H=h.

One can shrink this neighborhood to the finite collection of the original
branch charts glued along their shared normalization collars. This is NOT
a polynomial change of target and NOT a new Keller source. Its only use is
to compute a subgroup of the original G under the actual map q.

In this neighborhood,

    q^* Cbar=H+F.

F is the other, or ghost, branch in each of the two separate node charts.
It meets H transversely once at each of the 2N node preimages; there is no
such component at a unibranch point. Therefore

    F.H=2N,
    H.q^*Cbar=Cbar^2=rs,
    H^2=rs-2N=r+s-1+2 delta_bad>0.                     (4.1)

The equality H.q^*Cbar=Cbar^2 uses the birational pushforward h_*[H]=[Cbar].
This is a Cartier-degree calculation, not the degree of the differential
normal bundle of a singular parametrization. Confusing those two bundles
would incorrectly introduce finite cusp corrections.

The line bundle O_(U_nu)(H)|H has degree H^2>0, and is ample on the
irreducible projective reduced curve H. Also Div(h)=Cbar: the cokernel of
O_Cbar -> h_*O_H is supported at finitely many points and cannot change its
first Chern divisor. Consequently (Div h)^2=rs.

All WLT hypotheses are now explicit: H is compact and connected, Cartier in
a smooth complex surface; its Cartier normal bundle is ample; q is locally
invertible; S is smooth and projective. The removed closed set in S is
Cbar union D_infty; WLT permits it to contain Cbar.

## 5. Identify the WLT subgroup in the SAME frame

Write

    U_nu^o=U_nu\q^*(Cbar union D_infty),
    J=image[pi1(U_nu^o) -> G].

The tube core used in section 3 lifts along the distinguished H branch, so
Gamma is contained in J. The same local unibranch balls lift biholomorphically
and keep the same tube stems. Hence every K_i is contained in J and E<=J.

Conversely construct U_nu^o using this lifted core and the local charts.
Each separated node preimage now has just ONE attaching collar. Its chart
complement is the complement of H plus its transverse ghost branch, so it
has group Z^2. Its two generators are the normal meridian and the loop
around that node preimage on the normalization. Both are already in Gamma.
The unibranch charts contribute exactly the K_i. The infinity chart likewise
contributes only its normal meridian and infinity base loop, both in Gamma.

There are no paired-node identifications in U_nu: that was precisely what
partial normalization removed. Thus no comparison stable letter is needed
in this van Kampen calculation. These memberships prove J<=E, so

    J=E.                                                (5.1)

Nori's WLT(A,C) now gives

    [G:E] <= (Div h)^2/H^2=rs/(rs-2N).

The index is an integer, giving (B). For any homomorphism rho, the map of
left coset sets G/E -> rho(G)/rho(E) is surjective; this proves (B-rho).
Nothing identifies two different groups merely because they have the same
finite quotient.

When 4N<rs the displayed ratio is less than two, so E=G. Equality 4N=rs
would only give index at most two; strictness must not be dropped.

## 6. Canonical rigidity and the low-r consequence

The canonical full local-algebra definition in (R1) gives

    dim_C(C[t]/I)=delta_bad.

Indeed, choose a sufficiently deep conductor cutoff at each bad point. The
polynomial map to all the finite normalization jets is surjective by CRT;
quotienting by the original local-algebra jets leaves codimension delta_bad.
Restricting to polynomials of degree below s gives

    dim L0 >= s-delta_bad.

Under literal R1 the left side equals 1+floor((s-1)/r), whence

    delta_bad >= s-1-floor((s-1)/r).                     (6.1)

This repeats the short canonical dimension argument so the corollary does
not inherit an unnecessary monodromy hypothesis from C/269 or C/283. The
all-coprime reduction C/290 supplies R1 for the intended survivors, but is
not needed to prove this implication assuming R1 itself.

Substitution in (B) gives (B1). Put

    D0=r+3s-3-2 floor((s-1)/r).

For 2<=r<=5,

    2D0-rs >= (6-r-4/r)s + 2r-6+4/r > 0.

For r=2 this lower bound is 2s; for r=3,4,5 both the coefficient of s and
the constant term are positive. Thus rs/D0<2 for every s>r, proving E=G
uniformly in this range. The finite arithmetic replay is not the proof.
For example r=6,s=101 gives D0=274 and rs=606: this particular estimate no
longer forces index one. No hidden all-degree cutoff is inferred.

## 7. Exact composition with the actual Keller source

Now retain the original polynomial Keller source F, its finite normalization,
complete divisor C, original action rho:G->Sym(Omega), and retained set R
of C/284--285. None of sections 2--6 changes F, substitutes a family member,
or reconstructs its action from target data.

Every tau_i used above lies in its same actual tube. C/284--285 therefore
applies without alteration:

    sum_i |R intersect Fix(rho(K_i))|=(k-1)|R|+1,
    R intersect intersection_i Fix(rho(K_i)) != empty.

If N=0, (A) says the K_i generate G. Since r>=2,s>r imply positive finite
delta, there is then at least one bad point. The common retained fixed sheet
contradicts transitivity when mu>1. This node-free consequence is not claimed
as novel: it lies in the classical exceptional-set-homeomorphic-to-C
obstruction; see the literature record.

For N>0, (A) includes additional node handles. Formula (B), even when E=G,
includes Gamma. Neither set of additional elements is proved to fix the
common retained sheet. Gamma preserves R SETWISE, not pointwise. They
cannot be erased from the generation statement.

The exact attempted replacement

    E=G + the source-like retained/Euler/node tests
        => some one-per-bad-point tube conjugates jointly generate

is refuted at marked-group level in `controls.md`. That control has E=G,
not merely a finite-index or normally generating envelope. It also supplies
literal local and infinity torus-group peripheral maps. It does not provide
the global curve map or a polynomial Keller source and thus does not refute
the assigned actual-source assertion.

## 8. Coverage, review, and first unresolved implication

Theorems A and B cover every node-plus-unibranch curve at the stated coprime
finite-birational scope, including non-real moduli, coincident projection
critical values, multiple unibranch singularities and arbitrary branch
Puiseux data. They use no ordered-real-corridor assumption. Collisions which
change a node into a nonordinary multibranch point leave this scope; no
multibranch Euler formula or universal source coverage is claimed here.
Special/noncoprime infinity requires a new intersection calculation and is
not included in (B).

Fresh independent review is required particularly for the precise subgroup
identification (5.1), the Cartier-degree versus differential-normal-degree
distinction, and the source-frame composition. No review has been supplied
by this author or claimed from an old PASS label.

**FIRST OPEN IMPLICATION:** remove the actual node-handle/tube-monodromy
obstruction using polynomial curve geometry together with the Keller source,
so that one local group per bad point suffices in the same retained frame;
or prove a source-global contradiction without this generation statement.
The marked control shows why finite index, envelope equality, centralizing
peripheral monodromy, local knot maps, and the stated source-like algebraic
counts alone do not close that implication. The required plane-source
boundary realization is absent from the control and remains available as a
potential separating premise.

The parent stays OPEN. There is no claimed JC2 proof, inverse construction,
new degree bound, exhausted moduli list, or independent review in this packet.

## 9. References and provenance

The exact Nori imports and the prior-art boundary are recorded in
literature.md; dependency revisions are in dependencies.json. WLT(A,C),
Corollary 2.4 and the neighborhood construction are classical imports,
not original claims. The present marked subgroup identification and the
canonical corollary have NOVELTY-UNRESOLVED status. The reference snapshot
in the user's prompt was not used as live main. See checkpoint.md for the
actual refresh sequence and execution state.
