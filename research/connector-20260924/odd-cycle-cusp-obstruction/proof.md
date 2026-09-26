# Odd full-product cusp links: a uniform obstruction

24 September 2026. Status: **AUTHOR-PROOF; independent review pending**.
Source base: `612b3d6b92735ffec6d5ba4c898695a4e0d53cf2`.
Owner: ChatGPT connector, this directory only. No authoritative node is promoted.

## Claim, removed bounds, and actual-source scope

The reviewed seven-sheet theorem is extended to arbitrary odd local degree N,
arbitrary meridian length e, and every compatible odd cusp exponent n,
under the explicit trivial-fibre-monodromy hypothesis below. This is a local
link obstruction, not an admission theorem or a complete R7/JC2 proof.

Let n>=3 be odd, k=(n-1)/2, and use the positive two-meridian presentation

    G_n = <a,b | (ab)^k a = b(ab)^k>.

This is the group of the T(2,n) knot exterior. Multiplication is a right action
(apply the left permutation first). Let a,b act on N odd sheets. Each is a
single e-cycle with all other sheets fixed, and c=ab is one N-cycle.
Assume additionally c^n=1. Let M be the connected branched cover of S3 obtained
by filling EVERY meridian-cycle boundary with its actual meridian power.

**Theorem F.** Put s=2e-N. There are integers g>=0 and r>=1 such that

    r+4g=s,                 dim_F2 H1(M;F2)=2g+r-1.           (F)

In particular s is positive and odd. If s>1, then dim_F2 H1(M;F2)>=2.
Thus M cannot be a link in the actual plane Keller normalizer, whose local
link homology is finite cyclic by the reviewed Theorem A + componentwise MLAT.
This removes all degree/exponent cutoffs within this precise local class.

The source application requires the FULL local ramified target divisor to be
one (2,n) cusp and the displayed pair to be its two positive meridians on one
connected local sheet orbit. It does not ignore additional active branches
through that point, replace normalizer links by abstract neighbourhoods,
or conclude that arbitrary R7 supports admit this local profile.

## 1. The exact fibre and orbifold cover

Write x=c^k a. The meridian relation gives x=b c^k and hence
x^2=(c^k a)(b c^k)=c^(2k+1)=c^n. Equivalently

    G_n = <x,c | x^2=c^n>,       a=c^(-k)x.

The central element h=x^2=c^n is the regular Seifert fibre. Since its
permutation is the identity, the induced connected Seifert cover has fibre
degree one and base degree N. Moreover N divides n because c is an N-cycle.
In the base orbifold D2(2,n), the two cone generators can be taken as x and
c^(-k); gcd(k,n)=1, so the latter has the same cycles as c. Their product is
the boundary meridian a. In particular this is the meridian boundary, not a
freely chosen framing or a count from an unrelated presentation.

The permutation x is an involution. Let r be its number of fixed points.
As N is odd, r is odd and at least one. Over the order-two cone, fixed
points of x retain multiplicity two, while its two-cycles give regular
fibres. Over the order-n cone, the single N-cycle gives one fibre of
multiplicity n/N, which is odd (multiplicity one means regular).

For completeness these multiplicities follow from a boundary torus lattice:
a cycle of length l around a target cone of order alpha, with fibre degree
one, has base local degree l and upstairs multiplicity alpha/l. Equivalently
the primitive lifted meridian meets a regular lifted fibre alpha/l times.

## 2. The base genus and the actual branched fillings

The underlying base of the exterior cover is an orientable surface B.
The two branch permutations for its map to the disk have cycle counts
(N+r)/2 and 1. Riemann-Hurwitz for this surface with boundary gives

    chi(B) = N - (N-(N+r)/2) - (N-1) = (r+2-N)/2.

Boundary components correspond to cycles of a: there are N-e+1 of them.
Consequently chi(B)=2-2g-(N-e+1), and comparison gives

    r+4g=2e-N=s.

Filling the exterior to the BRANCHED cover does not create extra exceptional
fibres in this fibre-degree-one case. Indeed, on a boundary orbit of a of
length l, the subgroup of the peripheral lattice has basis (a^l,h): h acts
trivially and a acts transitively on that orbit. Its index is l. The actual
filling meridian is a^l, and its intersection with the lifted h is one in
this lattice. The filling extends the fibration by a regular fibre. Thus
M has closed orientable base of genus g, exactly r order-two fibres and
possibly one additional fibre of odd order n/N.

## 3. Homology without an Euler-number or framing guess

Remove the exceptional fibres, choose a section, and abelianize the usual
section/fibre presentation. The generators are 2g surface generators,
the fibre h, and one q_i per filled fibre. The relations are

    alpha_i q_i + beta_i h = 0,      sum_i q_i + b h = 0,

with gcd(alpha_i,beta_i)=1; b is the actual integer Euler twisting. We need
neither its value nor the individual beta_i. At an order-two fibre beta_i
is odd, so reduction modulo two kills h. The odd-order fibre, if present,
then kills its q_i. The r order-two generators satisfy precisely their
single sum relation. The surface generators have no further abelian
relations. Therefore dim_F2 H1(M;F2)=2g+r-1.

If s>1, equation (F) rules out 2g+r-1=0: that would force g=0,r=1,s=1.
The dimension is even, since r is odd, so it is at least two. A cyclic
integral H1 has F2-dimension at most one. This proves the obstruction.

## 4. Automatic fibre triviality in a useful subcase

If e<N and gcd(N,N-e)=1, the hypothesis c^n=1 is automatic. A central
permutation in a transitive action is semiregular: if one of its powers
fixes a sheet, centrality and transitivity make that power fix every sheet.
Its common cycle length divides N and the size N-e of Fix(a), which it
preserves. Coprimality forces that length to be one.

In particular, for odd prime N and (N+1)/2<e<N, EVERY such full-product
(2,n)-cusp orbit is excluded, without specifying n. This includes the
(7,5) profile and arbitrary larger odd prime local degrees; the threshold
profiles (5,3) and (7,4) are outside this strict inequality.
Composite N without this coprimality condition is not covered by this
argument. The nontrivial-centre extension is a separate obligation.

## 5. Evidence, controls, and provenance

`check.py` is an original exact cellular computation: lift the knot relator
at every sheet and attach every meridian-cycle filling disc, then compute
binary matrix rank. It does not encode the Seifert formula in its cellular
matrix. `verification.json` records 4,266 formula comparisons on 1,422
exhaustively enumerated relative pairs for the stated nine (N,e) choices,
with n=N,3N,5N. Integer Smith examples are recorded separately. These are
finite implementation checks, not the proof of (F).

Controls: overlap-one examples give no obstruction. A genuine N=9,e=6,n=3
representation has nontrivial fibre monodromy and is rejected by the exact
hypothesis check; blindly dropping that hypothesis is not allowed. No
independent agent review or formal-kernel verification is claimed.

Unchanged reviewed source inputs (at the pinned base):
- `research/autonomous-20260923/lat-multiple-missing-low/proof.md` and
  `review-luna/review.md`: integral boundary basis, local cyclicity.
- `research/coord-20260922/genus-drop-attack/proof.md` and its Theorem-A review:
  actual normalizer and rational-homology-sphere links.
- `research/coord-20260922/bp1-r7v-lat-engine-mu10/proof.md` and
  `review-luna-max/review.md`: predecessor, not a premise for (F).

Background primary sources checked: Hatcher, *Notes on Basic 3-Manifold
Topology*, section 2.1, printed pp.31-32, model fibre fillings; Huang,
*Notes on branched coverings of Seifert manifolds*, arXiv:1405.7790v3,
pp.1-2, primitive section/fibre lattices and fibre-degree-one covering
calculus. The required lattice and homology calculations are given above;
no new applicability claim is imported from those texts. Literature
novelty is not asserted. Canonical-literature integration and independent
review are requested before authoritative promotion.

The plane-specific input is the reviewed integral-boundary MLAT theorem.
The abstract branched covers themselves exist; they are not Keller maps.
This argument does not apply that surface lattice to dimension three.
