# Degree-uniform stability, without preserving the cusp jets

21 September 2026. **AUTHOR-PROOF; independent review pending.**
Extension of `proof.md` at commit
`4bfa5ced932d4f467c739cdd8a8e9ee1c78a76c0`, blob
`686b7e1b585d74be79ef2bf744ff0ea0a62f5a33`.
The seed agrees with the concurrent parent INFINITY-CORE proof, blob
`b841e930c8e8d9bcfc91ebbabf4078dc6efe584d`.
No independent-review status is conferred on either source.

## 1. Stronger theorem and quantifiers

Fix the literal polynomials

    p=t^6+t^4,
    q=t^9+3t^7/2+3t^5/8-19t^3/64-3t/32.

For ANY polynomial h(t)=sum_(k>=0) a_k t^k, put

    ||h||_* = sum_(k>=0) (k+1)^3 * 2^k * |a_k|.          (U1)

All these sums are finite. There exists a SINGLE delta>0 such that, for
EVERY h in C[t] of ARBITRARY degree with ||h||_*<delta, the curve

    C_h = image(t -> (p(t),q(t)+h(t)))                    (U2)

is finitely and birationally normalized by this parameter and cannot be the
COMPLETE reduced irreducible nonproper divisor of any polynomial Keller map
of original source degree mu>1. There is no condition on h'(alpha_+) or
h'(alpha_-), where alpha_+/-=+/-i*sqrt(2/3). Cusps are allowed to smooth.
There is no asserted smallness reduction for arbitrary input curves.

For each h the proof constructs the actual SIX-puncture fibre, a four-sheet
central region, and two two-sheet end regions. All groups and paths refer
to that curve. No cover or retained labels are transported from h=0.

## 2. Fixed compact regions and a uniform perturbation bound

Use the seed's real form t=i*u, target y -> y/i. Then p becomes u^4-u^6,
and the added ordinate is h(i*u)/i; its magnitude and derivative norms obey
the same estimates as h. Choose the reference fibre x_b<c=4/27 sufficiently
close to c, as in `proof.md` sections 5--6. In addition to the central disk
bundle W over a disk Omega containing [0,x_b], take two disjoint vertical
disk bundles V_+,V_- over a small base disk Lambda around c containing x_b.
Their fibres contain exactly the respective two branches coalescing at
u=+/-sqrt(2/3). They contain NO other punctures. Their fibre disks E_+,E_-
at x_b overlap the central disk D0 in precisely one inner-puncture disk each,
and D0 union E_+ union E_- is a disk enclosing all six punctures.

These regions exist for the seed: all four images over x=c are distinct,
and the two critical pairs are separated from the other four punctures on
a sufficiently small Lambda. On x_b the actual seed real intervals supply
the stated overlaps. Use rounded boundaries and a curve-free collar. Choose
the closures of Omega and Lambda inside |x|<1. Every parameter above these
base domains has |t|<2, since at |t|>=2,

    |t^6+t^4| >= |t|^6-|t|^4 >=48>1.

All three bundle boundaries have a positive compact distance from the seed
curve. These choices are made ONCE, independently of h and its degree.
For 0<=ell<=3 and |t|<=2, direct differentiation gives

    sup |h^(ell)(t)| <= ||h||_*,                         (U3)

because k(k-1)...(k-ell+1)*2^(k-ell) <= (k+1)^3*2^k.
This also bounds complex perturbations, not only real coefficients.
Choose delta below the fixed boundary separation margins. The SAME bundle
boundaries then avoid C_h, and their puncture counts remain 4,2,2. The fibre
overlaps at x_b keep the same pattern. Choose delta also small enough to
keep all six ordinates over this fixed regular fibre distinct.

The point at parameter zero remains smooth: (q+h)'(0)!=0. Its image is
distinct from those of +/-i over p=0. At p=c, the images of the four distinct
normalization parameters remain distinct as well. All these are finitely
many strict nonvanishing conditions at h=0 and are preserved by (U3).
If desired, the nonzero cusp second/third derivative determinant can also
be retained by decreasing delta. It is not needed for the group argument;
only unibranchedness at the selected image points is needed.

This is a proof of existence of delta from fixed positive compact margins,
not an unreported numerical estimate. Its value is not computed here. The
norm in (U1) is essential for degree-uniformity of these estimates; merely
bounding each coefficient by delta would not control values on |t|=2.

## 3. Finiteness and birationality, for every h

The p projection is unchanged and monic of degree six. The polynomial

    (q(T)+h(T)-q(0)-h(0))/T

is coprime to p(T)/T=T^3(T^2+1): its value at zero is the nonzero derivative
(q+h)'(0), and its values at +/-i are nonzero because the corresponding
ordinates differ from q(0)+h(0). Hence the specialized divided-difference
resultant is nonzero. As in the seed proof, this rules out a common factor
of the general divided differences over C(t). It proves generic injectivity
and C(p,q+h)=C(t), without a fixed degree for q+h. Integrality of t over C[p]
gives the finite normalization. Arbitrarily many degree-drop parameters are
therefore handled directly, not deleted as a presumed exceptional locus.

Each selected point y_+(h),y_-(h), at parameter alpha_+,alpha_-, has exactly
ONE normalization preimage: the other points of the fixed p=c fibre have
different ordinates. Thus it is unibranch on the full curve. The selected
points may be smooth, cuspidal, or, without the optional determinant bound,
more singular; that distinction does not affect the following proof.

## 4. A local-to-region lemma handling smoothed cusps

Let V be one of the two actual two-sheet end regions. Its projection is
finite, with only finitely many exceptional values, and over c its entire
curve fibre is supported at ONE unibranch point y. The relative fibre lemma
of `proof.md` section 3 shows that a nearby regular two-puncture fibre
surjects onto pi1(V-C_h). Both punctures approach y, so they lie in an
arbitrarily small local ball B_y contained in V. Consequently

    pi1(B_y-C_h) -> pi1(V-C_h) is surjective.             (U4)

This uses the ACTUAL end region of the perturbed curve. It makes no claim
that B_y is a fixed seed ball or that the whole seed ball remains a local
ball for the new point.

In particular a smoothed cusp causes no problem. Locally x=z^2,
y=z^3+lambda*z has a smooth projection fold at z=0 when lambda!=0 and a
node at x=-lambda. A ball containing both is NOT a local ball at the fold.
The region V deliberately retains that extra exceptional fibre. Surjection
(U4) follows by the relative fibre lemma and a sufficiently small ball at
x=0, rather than by falsely carrying a seed cusp-local group unchanged.

For basepoint b_i in the fibre overlap D0 intersect E_i, any two paths in
V-C_h from b_i to the local ball differ by a loop of V-C_h. Since the local
image in (U4) is its ENTIRE regional group, conjugation by that comparison
loop does not change the subgroup image. Thus (U4) is valid with the
actual normal-tube connector inside V, not just a convenient outside stem.

## 5. Same-tube generation and the original source contradiction

The central region W contains all four of its sheets at the smooth image
of parameter zero. Its complement image is <m>, the normal meridian there,
by the relative fibre argument. The central parameter component connects
the hub to each inner puncture. In the end regions it continues to the
selected critical parameter. Avoid the finite set of preimages of other
singular points with small complex detours, and lift these compact paths
to a single normal circle bundle over (C_h)_smooth. This gives tau_+,tau_-
from a common normal basepoint, each lying first in W and then in V_i.
Use small enough normal radii along the chosen paths; no uniform radius
on the noncompact curve is asserted.

At the central portion, comparison with fibre stems conjugates by a power
of m. At the end portion, (U4) says comparison conjugates by an element of
the corresponding regional/local group itself. The shared inner meridian
is m in that group, so both kinds of conjugation preserve its image.
Therefore the two regional groups are exactly the local images K_+,K_-
in these SAME actual tube frames.

The punctured disks D0,E_+,E_- generate the whole six-puncture fibre group.
D0 maps into <m>, which belongs to each end-region group; (U4) places the
end-region images in K_+ and K_-. The fixed monic global fibre surjection
therefore proves

    G_h=pi1(A2-C_h)=<K_+,K_->.                           (U5)

Assume now, for this particular h, that C_h is the complete nonproper
support of an actual Keller map. The selected-unibranch source inequality
from `proof.md` section 2 gives n_++n_->=d+1, with all OTHER singularity
terms nonpositive. Actual tube transport identifies both retained tests
with R, |R|=d. Thus the two local groups have a common retained fixed sheet.
This contradicts (U5) and transitivity on the ORIGINAL mu>1 sheets.
No source is obtained by deformation, and N=6 is never confused with mu.

There are three harmless local cases. If both selected points are smooth,
both regional groups are cyclic and equal to <m>, so the global group is
cyclic. If only one is smooth, the other local group generates globally.
If both are singular, the two-point Euler inequality supplies the common
fixed sheet. The same proof covers all cases without a singularity census.

## 6. Deepest and protected-rigid members in every higher degree

The explicit h_j of `proof.md` section 7 satisfy h_j'(alpha_+/-)=0 and have
degree 6j+3. Therefore every finite-support complex sequence (epsilon_j)_(j>=2)
with

    sum_(j>=2) |epsilon_j| * ||h_j||_* < delta            (U6)

gives an excluded deepest member q+sum epsilon_j h_j by the triangle
inequality. Its largest nonzero index L gives degrees (6,6L+3), reduced
(m',r,s)=(3,2,2L+1), and C/304 makes its literal protected space span(1,p).
For each L there are nonzero such coefficients. This is a single weighted
neighborhood with no degree cutoff, not only unrelated finite-dimensional
neighborhoods. It strengthens Theorem B's quantifiers.

One may also use the uncorrected positive parts J_j instead of h_j under
the same norm condition. Then selected cusps may smooth, but sections 4--5
still apply. The correction in (9) of `proof.md` is needed only to keep
actual cusp jets, not for this stronger exclusion theorem.

## 7. Status and first remaining universal implication

The new result is a degree-uniform analytic neighborhood theorem at the
fixed six-sheet projection. The norm, all-polynomial quantifier, degree-drop
cases, possible smoothing nodes, tube connectors and source inequality are
explicit. It is not an algebraic-family member adapter, a statement about
all complex coefficients, a general-N exhaustion, or a JC2 proof.

No source reduction placing an arbitrary special-infinity member into this
neighborhood is known in this packet. That is the first still-open producer
implication. The required independent review must focus particularly on
(U4), the two-stage connector comparison, and the fixed compact margin
argument. All statements remain AUTHOR-PROOF / NOVELTY-UNRESOLVED.
