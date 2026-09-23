# Independent Luna review: LC-k and its actual-source applications

23 September 2026. Fresh review of the committed R4 packet at checkout HEAD
`bc70f47eb81bd924429686c7fdc4c50a576f1903`. The checkout has an unrelated
pre-existing edit to `docs/frontier-index.md`; this review did not use or
modify it. The reviewed files match the assigned hashes:

- `proof.md`: `bbb35f1a05709166032c7f669350eb8dcb40eb2793aab38032e27448ad233290`
- `source-applications.md`:
  `07fbb8d75eac2816b42af7f009e0863caba98fef6aca5b23020c8a7a24aa4f7a`

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE for LC-k, Theorem G, Corollary F4, and the
odd-prime passport formulas**, subject to the exact local hypotheses and
actual-source ADM/BGV contract recorded below. No invalid bridge was found.
These are necessary local signatures and componentwise restrictions; they
neither construct a Keller source nor close R4 or JC2. The topological
calculation uses the smooth source link (S^3) and the unknot link of the
single smooth ramification curve. The ADM quotient is used only after lifting
to its smooth local uniformizing cover.

## Independent reconstruction of LC-k

Let (m) be the positive target meridian and (h) the regular fibre of the
Seifert-fibred torus-knot exterior. The link cover is connected and transitive.
Centrality of (h) makes its permutation semiregular: if a power fixes one
sheet, it fixes all. The (k) meridian cycles of length (e) are permuted
cyclically by the longitude, hence by (h) on cycle labels. On one such
cycle, (h^k) is a power of (m), of order β dividing (e). Thus the
common (h)-orbit length is (c=kβ). The (a=N-ek) meridian-fixed
sheets are (h)-invariant, so (c\mid a). The peripheral action has one
orbit of size (ek) for the ramification curve and (a/c) retained orbits;
this does not split the (k) meridian cycles into separately filled source
tori.

Filling by the source meridians gives regular cores on retained boundary
tori: their meridian/fibre intersection is one. On the ramification torus,
the lifted meridian is (m^e), the lifted fibre is (h^c), and the boundary
lattice has index (ek). Their target determinant is (ec), so the filled
(M)-core has fibre multiplicity (ec/(ek)=c/k=β). This uses the actual
meridian filling, not a homology-sphere substitution.

The resulting fibration is on the source (S^3). Its distinguished
(M)-core is an unknot. The classification of Seifert fibrations of (S^3)
allows at most two exceptional fibres. If β>1, (M) already uses one; if
β=1, two inherited exceptional fibres of orders (A,B>1) would make the
regular (M)-core a nontrivial torus knot. Hence at most one inherited
exceptional order α remains, it divides (p) or (q), and
\(\gcd(\alpha,\beta)=1\).

Write \(n'=N/c\). A regular target fibre has linking (pq) with a parallel
regular fibre; each has (n') preimage regular fibres. In the local
4-ball, take spanning 2-chains for the two target links with their mutual
intersections away from the branch curve. Their lifted chains have the
preimage links as boundaries, and each mutual intersection has (N
positive)-orientation preimages. Therefore the total linking is (Npq).
On the source (S^3), each pair of regular fibres has common-sign linking
\(\alpha\beta\), so
\[
(n')^2\alpha\beta=Npq,
\qquad N=\frac{pq\,k^2\beta}{\alpha}.
\]
This is the branched-link transfer in the local ball; it does not assert that
a Keller map is a global covering.

After removing the ramification core and retained cores, the source Seifert
base has genus zero, (1+a/c) boundary circles, and at most the cone
\(\alpha\). Its orbifold Euler characteristic is
\(1/\alpha-a/c\). It covers the target base (D^2(p,q)) with degree
\(N/c\), so
\[
 c/\alpha-a=N(-1+1/p+1/q).
\]
Using (a=N-ek\), (c=k\beta), and the linking formula yields
\(\alpha e=\beta((p+q)k-1)\), then the stated degree and surplus formulas.
The arithmetic filter is finite because, with (r=e/\beta\),
\(k=(\alpha r+1)/(p+q)\), where (r\mid e\) and
\(\alpha\mid p\) or (q\). The derivation also recovers the listed ordinary
cusp entries. I found no missing factor of (k) in the orbit count, filling
intersection, or base-cover degree.

The linking-transfer paragraph is correctly read in the local 4-ball: the
2-chains are spanning surfaces there, whose mutual intersections are points.
For clarity in any later republication, retaining the phrase “in the local
4-ball” avoids confusing this with intersections of two surfaces in the
3-dimensional link.

## Actual-source adapters

The singular-source application first lifts the ADM quotient germ
\((\mathbb C^2,\{u=0\})/\mu_g\) to its smooth uniformizing cover. The quotient
is unramified in codimension one, so the lifted finite germ has the single
ramification divisor \((e-1)\{u=0\}\); its residue degree is (gk), and
its local degree is (gN). Applying LC-k upstairs and dividing the degree by
the actual cover degree (g) gives
\[
 gk\in K_e(p,q),\qquad
 N=\frac{pq\,e g k^2}{(p+q)gk-1}.
\]
The one-singular-point bound on each original missing component is an
ADM/BGV source hypothesis. Other branches at the same image point do not
alter this local calculation: only divisorial ramification through the
selected source point enters its local branch locus; the other preimage
branches are unramified in this summand. This application does not replace
a singular link by (S^3).

For Theorem G, at each bad normalization value every smooth source point has
local residue degree at least two. If its fibre has (a_v) degree-one points
and (n_v) distinct points, its ramification contribution is at least
\((f-a_v)/2\). Distinct fibres are disjoint and the ADM/BGV contract gives
\(\sum a_v\le s\), where (s\le1\) for the stated actual component.
Polynomial Riemann--Hurwitz then gives
\((t-2)f+2\le s\); with (s\le1), two bad values are impossible. The
multiplicity-two cusp specialization follows from the LC-k arithmetic:
(k=1) is allowed exactly when (s+1\mid e\). These steps use the entire
residue polynomial, not only a selected fibre.

For F4, the actual quotient constraints force (gk=1) over each ordinary
cusp when (e=4), while the smooth-branch ADM input gives local residue
degree one over every smooth branch. Thus the whole residue polynomial has
no finite critical point, so its degree is one, and the component is smooth
along (M). The branch-profile hypothesis is essential: the displayed
smooth (e=4,k=3) germ over a ((2,5)) branch is a valid hostile control and
is outside F4's scope.

For the odd-prime passport result, every ordinary cusp is bad because
(1\notin K_e(2,3)). Theorem G makes its normalization value unique; all
finite ramification of the residue polynomial lies over it, forcing a single
point in that fibre and hence a pure power. Applying the lifted signature
with (r=g f), prime (e) forces (r=e), then (gf=K) and the stated
local degree/cost formulas follow. The reviewed source-index identity gives
the componentwise cost bound (W(M)\le\mu-1); for example (e=7,f=3)
therefore requires \(\mu\ge28\). These are necessary passports only; no
arithmetic entry is claimed realized.

The source applications inherit the precise ADM/BGV admissions: (M\cong
\mathbb A^1), its polynomial normalization map, at most one singular point
on it, and the specified cyclic quotient uniformizer at such a point. They
do not establish these facts for arbitrary normal surfaces. The cited Luna
review of the ADM admission packet covers the needed local quotient and
one-singular-point scopes; BGV's affine-chart theorem remains an explicit
external source dependency at the scope recorded in that review.

## Controls and replay

The (k=2) and (k=3) polynomial germs pass the stated ramification,
branch, and local-degree checks. The e=4 over ((2,5)) germ blocks an
unrestricted index-four extension. The smooth e=7, (k=3) model has local
degree 27 but is explicitly not an original-plane Keller source, so it
blocks an overbroad inference from local signatures. The S3 discriminant,
intersecting ramification branches, and singular-source homology-sphere
examples each violate a stated LC-k hypothesis.

I ran `timeout 120 sage -python -B check.py`; it returned PASS with 33,506
exact assertions, including Groebner local-length checks for the explicit
germs, the quotient-length controls, and bounded arithmetic/Riemann--Hurwitz
checks. These computations calibrate examples and algebra; they do not prove
the universal topological steps or source adapters.

The three-dimensional control in `docs/control-normalization.md` has a smooth
finite free normalization of rank three with a genuine lifted-derivation
pole. It does not meet this theorem's plane hypotheses: there is no selected
smooth curve germ with an (A^1\to A^1) residue polynomial and no torus-knot
link in a source (S^3) to which the unknot-marked Seifert argument applies.
Thus LC-k does not transfer to that control and supplies no dimension-free
inversion argument.

## Scope

The exact scope is the smooth finite germ with one smooth ramification curve
and a one-Puiseux-pair branch, plus the stated actual-source ADM/BGV
applications. Multiple Puiseux pairs, arbitrary singular normalizers,
actual realizability of surviving signatures, general R4, R5-R7, row 8c,
and unrestricted JC2 remain open. No authority status or global conclusion
is promoted by this review.
