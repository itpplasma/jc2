# T03 — A nondividing valuation residual for actual A1-normalized sources

24 September 2026. Discovery result; no source exclusion or promotion.

## MODE / RESULT

DISCOVER/FALSIFY. A reviewed degree theorem gives an exact target-automorphism
obstruction for one complete actual-source class. A separate polynomial-curve
control confirms that generic simple projection critical points can coincide
with an equal-degree frame.

## Claim and scope

Let D be a complete irreducible component of the nonproper value divisor of
an actual plane Keller source. For the S08 instance, assume D is the sole
active support; any other components are inactive decorations. Assume its
finite birational normalization is
\(\nu:\mathbb A^1\to D\), with target-coordinate restrictions
\(p(t),q(t)\in\mathbb C[t]\). Order their degrees as \(d<N\) and assume
\[
 d,N>1,\qquad d\nmid N,\qquad N\nmid d,\qquad
 g=\gcd(d,N)>1.
\]
The actual source retains the finite-normalizer, branch-separation, and
saturated-source contracts used by S08. This is a conditional source class;
no example is asserted to come from a noninvertible Keller map.

For every polynomial target automorphism \(\alpha\), let \(D_\alpha\le E_\alpha\)
be the sorted degrees of the two coordinates of \(\alpha\circ\nu\). Then
\[
 D_\alpha\ge d,\qquad E_\alpha\ge N,\qquad
 g\mid D_\alpha,\quad g\mid E_\alpha.
 \tag{1}
\]
Thus no lawful target-coordinate change puts this component in the coprime
degree frame required by S08. The S10 consumer also cannot use a union
containing this component: its common-r product and source consumer require
each component type to have coprime \((r,s_i)\).

This residual statement is independent of the finite intrinsic branch
multiplicity vector. A target automorphism is an analytic isomorphism at
every finite point, so it preserves local branch multiplicities, analytic
singularity types, branch counts, and mutual contact multiplicities. It
preserves smoothness but not the designation of a smooth point as a fold for
a changed projection. Equation (1) blocks admission even if that new
projection improves critical simplicity, intrinsic isolation, or the S08
degree threshold \(E_\alpha\ge 2\sum a_j+2D_\alpha+1\).

For the S08 consumer, D is the complete sole active support and the exact
fold/cusp, self-contact, branch-separation, and saturated-source hypotheses
remain required. For S10, the common-r product allows \(r\ge4\), pairwise
distinct \(s_i>r\), and \(\gcd(r,s_i)=1\); its \(r\ge5\) consumer additionally
requires the full S08 mixed-fold/cusp profile on every component. A component
in this residual class blocks that componentwise coprimality interface.
The result does not exclude the actual-source class. It says that the
S08/S10 coprime-frame route cannot remove it by a target automorphism.

## Exact automorphism and source transport

The used maps are polynomial automorphisms of the target plane. For
\(F=(P,Q)\) and \(\alpha\in\operatorname{Aut}(\mathbb A^2)\), put
\(F'=\alpha\circ F\). The Jacobian is multiplied by the nonzero constant
\(\det D\alpha\), and \(\mathbb C[P',Q']=\mathbb C[P,Q]\). Hence the
normalizer, field degree, missing primes, and actual source action are the
same objects with transported target markings.

If \(G=(g_1,g_2)\) is a polynomial inverse of \(F\), then
\(G'=G\circ\alpha^{-1}\) is an inverse of \(F'\):
\[
 F'\circ G'=\alpha\circ(F\circ G)\circ\alpha^{-1}=\mathrm{id},
 \qquad
 G'\circ F'=G\circ(\alpha^{-1}\circ\alpha)\circ F=\mathrm{id}.
\]
Reading the two vector identities coordinatewise transports all four scalar
inverse identities.

For (1), apply the independently reviewed nondividing-degree lemma to
\((p,q)\in\mathbb C[t]^2\). Its Jung–van der Kulk reduction handles every
target polynomial automorphism: after the initial affine factor the degree
pair is \((d,N)\), \((N,d)\), or \((N,N)\); the only first triangular
leading-term cancellation would require \(N=kd\), which is excluded.
Every later nonlinear factor strictly increases the ordered pair, and the
terminal affine factor either retains it or ties the degrees. The review also
checks that every resulting degree remains divisible by \(g\).

The exact reviewed scope is the one-variable characteristic-zero degree
lemma, not an actual-source exclusion:

- author proof: research/autonomous-20260922/a1-approximate-root-descent-low/result.md,
  SHA-256 ebffe512d38ab38cbb965811d100d8533f671f24173a8c99e98af49ec3096bc4;
- independent review: research/autonomous-20260923/target-degree-nondividing-review-luna/review.md,
  SHA-256 e305446238f8e60cc54047e3675b2a885d836da891d40b741abe47a30a5688d9;
- graph node C_20260923_NONDIVIDING_TARGET_DEGREE_INVARIANCE,
  status INDEPENDENT-PASS-WITH-SCOPE.

## Admission / residual table

| Target move on one component | Degree and branch effect | S08/S10 consequence |
|---|---|---|
| Affine linear frame from degrees \(d<N\) | If both new coordinates use the degree-\(N\) coordinate, degrees are \((N,N)\). If one does not, the pair is \((d,N)\). Finite intrinsic branch data are preserved. | Equal degrees fail coprimality; the other case retains the original common divisor \(g\). |
| First-coordinate-preserving automorphism \((X,Y)\mapsto(aX+b,cY+f(X))\) | The first degree stays \(d\). A constant or zero \(f\) leaves the second degree \(N\). If \(k=\deg f\ge1\), it is \(N\) when \(kd<N\), is \(kd\) when \(kd>N\), and is the exact degree after leading cancellation when \(kd=N\). The projection-critical points and local cusp jets are unchanged up to affine rescaling. | A dominating shear gives a multiple of \(d\); a subdominant or cancelling shear cannot raise the degree. It cannot repair a failed S08 threshold while retaining coprimality. |
| First-coordinate-changing elementary move | Recompute both valuations and the critical branches. At a degree tie, retain the full leading-coefficient cancellation; a numerical degree pair alone is insufficient. | No automatic preservation of R4, row-8c, or S08/S10 data is inferred. For the class above, the reviewed Jung normal form still gives (1) after every later move. |
| Arbitrary target polynomial automorphism | All degrees obey (1); local finite branch multiplicities and actual-source markings are transported. | No coprime frame exists, regardless of the resulting critical profile or high-degree bound. |

The shear row also gives a sharper bound-only check for an already coprime
frame: if \(s<2A+2r+1\), then \(q+f(p)\) either keeps degree \(s\), lowers it
after a tied leading cancellation, or raises it to a multiple of \(r\).
It cannot simultaneously raise the degree past the threshold and preserve
\(\gcd(r,s)=1\). This bound-only statement covers just first-coordinate-
preserving shears. A changed first projection requires fresh valuation and
critical-branch calculations; for the nondividing class above, all such
target automorphisms are covered by (1), while the initially coprime class
has no such conclusion here.

## Curve-only hostile control

Take
\[
 p(t)=t^4,\qquad q(t)=t^6+t.
\]
This map is finite because \(t\) is integral over \(\mathbb C[p]\), and
birational because the common factor of \(p(t)-p(z)\) and \(q(t)-q(z)\) is
only \(t-z\). Indeed,
\[
 p(t)-p(z)=(t-z)(t+z)(t^2+z^2),\quad
 q(t)-q(z)=(t-z)\left(\sum_{j=0}^{5}t^{5-j}z^j+1\right);
\]
the second factor is \(1\) at \(z=-t\), and is not identically zero at
\(z=\pm it\). Its degree pair is \((4,6)\), with gcd \(2\) and neither
degree dividing the other.

For a generic affine frame both coordinates contain \(q\), so the pair is
\((6,6)\); if one coordinate cancels its \(q\)-coefficient, the pair is
\((4,6)\). The projection \(q\) itself has five simple critical parameters,
since \(q'=6t^5+1\) has five distinct roots. Thus simple projection
criticality alone does not provide a coprime degree frame.

The elementary moves show the same tradeoff directly. For
\((p,q+f(p))\), if \(k=\deg f\le1\) the pair remains \((4,6)\); if \(k\ge2\)
it is \((4,4k)\). For \((p+g(q),q)\), a nonconstant degree-\(k\) polynomial
\(g\) gives \((6k,6)\). The reviewed all-automorphism lemma rules out a
later-word escape: every target-automorphic pair has both degrees even and
sorted degrees at least \((4,6)\).

Independent end-valuation check: with \(u=1/t\), in the chart at infinity
\[
 p/q=u^2-u^7+O(u^{12}),\qquad 1/q=u^6-u^{11}+O(u^{16}).
\]
The branch starts with orders \(2,6\), then the order \(7\) term makes their
gcd equal to \(1\). Direct substitution also gives
\(q^2-p^3=2t^7+t^2\). This value-seven ring element is not a target
coordinate consequence; the all-automorphism theorem concerns coordinate
pairs. The example is only a curve control, not an actual Keller source.

## Source pins, first gap, and continuation

The strategy input is pinned to commit 0993a6938316401812e1a04fd3f74966e276080c.
The checkout later advanced to de4c2a107186eeec260021c83740fa3a409a2290;
the S08/S10 source-manifest hashes below still match, and the intervening
row-8c addition is outside this dependency slice.

- S08 proof/review hashes:
  64609102d8865b746fae33116b4fdd14eb2b739f1a2f7b5692c765878d8f6c6d,
  143a2a22c6d483d38e57fd862ffeb844206d811f14a60756b70a136979b9f394.
- S08 mixed-fold extension proof/review hashes:
  e075d5f233cd74d3d8e5f5ed7bd6fb1025f9a68fc71920e357a8411c12f9bb22,
  767de4b9d9c533d9f9227e66dcbd1845eea1276052f3d84cbb437bbbe5d38511.
- S10 proof/review hashes:
  37012be8aac1e9a784cc537e80b6a4306224def139c3f4884866d355876e1b56,
  7f3f41ea43d2576176457d0961179e484af7a72ff1b6b0058dd3d01f905d99fc.

FIRST GAP: the actual-source hypotheses do not yet rule out the nondividing
class \(d\nmid N,\ N\nmid d,\ \gcd(d,N)>1\), and the curve control is not a
Keller source. The next producer must constrain the pole-degree semigroup
from the actual Jacobian/normalizer, or exclude this source class directly.

SURVIVING CONDITIONAL SUFFIX: if a complete actual source component has a
lawful coprime frame, the reviewed S08 path-frame and source contradiction
remain available at their exact simple-fold/cusp, isolation, contact, and
degree hypotheses. S10's common-r reduction remains available only when
all component degree and marked-source interfaces are satisfied.

NON-CLAIMS: no noninvertible Keller example is produced; no actual source
class is excluded; no claim is made that every A1-normalized actual source
has nondividing degrees; source-coordinate changes are not covered; and
finite branches need not keep the same projection-criticality after changing
the first target coordinate.

NEXT DISTINCT ACTION: seek an actual-source valuation or branch-budget lemma
that eliminates \(d,N\) nondividing with common divisor \(g>1\), while
retaining the complete finite-normalizer markings.
