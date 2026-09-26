# One further nonlinear triangular factor

2026-09-22. AUTHOR-PROOF, independent review pending. Owner:
submersion_all_words_low. Base bd4c254e5d3f308c486f79cba26493db8985df54;
origin fetched before writing. No authoritative files changed.

## Exact checkpoint

On S: x²w=v(v−1), fix f(U,V)=U+U²V². For arbitrary complex
polynomials p,q,h with deg q>=1 and deg h>=2 put

    u=w+p(x), V=x+q(u), U=u+h(V), F=f(U,V).

Then F is NOT a submersion on S. There is no degree or coefficient
bound, and the statement includes all cancellations in this specification.
This removes the third nonlinear factor in the stated orientation from the
counterexample hedge. Its consumer is the reviewed double-cover criterion,
not any assertion about unrestricted Keller sources.

The carrier is the actual branch curve w=−1/(4x²) in the plane quotient
of S. The new information beyond the previous two-shear result is that
the added nonlinear shear forces opposite-end Laurent poles, including
the case where the preceding shear cancels its entire positive part.
The first meaningful checkpoint is this pole obstruction; it is achieved.

## Proof, including the cancellation case

Write c=1/4 and use lower-case u,v,a for the Laurent restrictions of
u,V,U. Let d=deg q>=1, e=deg h>=2. At x=0, u has pole order 2,
v has pole order 2d, and a=u+h(v) has pole order 2de. The last
assertion has no cancellation because de>=2. Therefore

    R=a+a²v²

has pole order 4de+4d at zero: its second summand strictly dominates
the first. Its coefficient is nonzero for all permitted coefficients.

At infinity, first suppose p is constant (including zero). Then u is
bounded, v=x+O(1), and a has pole order e. Hence R has pole order
2e+2 at infinity. Now suppose deg p=m>=1. Unless leading cancellation
occurs in x+q(u), v has positive pole order b=max(1,md). Since
eb>m, a has pole order eb and R has pole order 2eb+2b.

The only possible leading cancellation in v requires m=d=1. Write

    u=alpha*x+beta−c*x^(−2),
    q(t)=−t/alpha+delta,
    v=gamma+(c/alpha)*x^(−2), gamma=delta−beta/alpha,

with alpha nonzero. Here h(v) is bounded at infinity, so a has pole
order one with leading coefficient alpha. If gamma is nonzero, a²v²
has pole order two and R does too. If gamma=0, a²v² instead tends
to zero, with greatest exponent −2; the term a supplies an uncancelled
positive exponent one. Thus R again has a pole at infinity.

In every case R has poles at both zero and infinity. It therefore cannot
equal A*x^k+B with A nonzero and k nonzero. By the independently
reviewed double-cover criterion, F fails to be a submersion on S.
This proof does not depend on the two-shear result.

For completeness, f is a plane submersion: f_V=2U²V, while f_U is
one wherever U=0 or V=0. The three shears form an automorphism.
Thus the failure proved above occurs on the branch curve, not at a
critical point already present in the plane seed.

## Degenerate factors and exact first gap

If q is constant, combine p(x)+h(x+q) into one polynomial. The result
is the earlier two-shear family with constant second shear. If h is
constant, replace p by p+h and q(t) by q(t−h); this too is the earlier
family. Exclusion of retained degree >=2 in these degenerate cases follows
from the now independently passed two-shear theorem; its exact scoped
review is ../submersion-automorphism-seed-low/review-astra/review.md.
This unchanged review is reused, not supplied by this author.

The present new theorem does not handle a nonconstant linear final h,
arbitrary initial affine frames, terminal affine mixing, or subsequent
nonlinear factors. It is consequently NOT an all-word invariant.
The first gap in an induction is preserving the two-end pole conclusion
through an arbitrary next factor with all endpoint cancellations. Merely
knowing that R has two poles says nothing sufficient about the individual
coordinate pole orders after affine mixing. A normal-form reduction must
track those two individual valuation vectors and exceptional cancellations;
no such reduction is asserted here. In particular the seed is not invariant
under arbitrary affine changes of (U,V), so those factors cannot be discarded.

No degree-at-least-two submersion seed survived this checkpoint; hence
there is no candidate requiring a two-chart gradient or mate solve. No
finite CAS experiment, universal automorphism exclusion, counterexample,
or JC2 conclusion is claimed. The surface-specific double-cover branch
criterion gives no inversion argument for the higher-dimensional control.

## Source dossier

Read PLAN, the compact frontier tree, round-2 priority 2, the prior
two-shear checkpoint, the exact scoped review in
../surface-submersion-boundary-low/review-astra/review.md, and the
source/computation contract. The review explicitly reconstructs the
necessary and sufficient branch criterion used here. All new claims above
are author-level and require a fresh independent mathematical review.
