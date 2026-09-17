# Unorthodox angles

17 September 2026. Ideas that are NOT the current frontier, kept so they are not
re-invented and not forgotten. Each carries an honest verdict: what it would
buy, what makes it a long shot, and the cheapest experiment that would kill or
promote it. Nothing here is a plan; `PLAN.md` is the plan.

The filter from `AGENTS.md` applies: an idea is only interesting if the quantity
it proposes takes different values on two instances sharing the same weights.
Ideas failing that are marked.

## A. Connectivity of the Keller variety

For fixed degrees the Keller pairs form an affine variety `K_d` over C, cut out
by the polynomial equations `J(P,Q)=kappa`. Invertible pairs form a subset.
Invertibility is a closed condition (it is `mu=1`, and `mu` is upper
semicontinuous) and, by Bass-Connell-Wright's inverse-degree bound, also
constructible. Automorphisms exist in `K_d`. **If `K_d` were connected and
invertibility were clopen in it, JC2 for degree `d` follows immediately.**

Verdict: the most promising item here, because it is a standard
algebraic-geometry question that the JC2 literature does not seem to ask in
this form, and because it is per-degree - exactly the uniformity resolution
that Moh and GGHV lack. Cheapest test: compute `K_d` for small `d` where
everything is known (`d <= 4`) and check connectivity directly; then ask whether
`mu` can jump on a connected family. Long shot because semicontinuity usually
goes the wrong way and `K_d` may well be reducible.

## B. Reconstruct the counterexample from its non-proper set

We now know exactly what `A_f` must look like: `R_0 = C(A^s u^s - B^r v^r)^M +`
lower `(r,s)`-weighted terms, one point at infinity, components parameterized
with degrees `(m r, m s)`, uniruled, degree bounded by Jelonek. **Invert the
problem**: start from a candidate `A_f`, and try to reconstruct `(P,Q)` whose
non-proper set it is.

Verdict: genuinely unorthodox and decisive either way - a successful
reconstruction is a counterexample, a proved obstruction is a proof. Cheapest
test: take the smallest admissible `(g,r,s)` and the simplest `M`, write the
resultant equation `Res_y(P-u, Q-v) = R_0 x^N + ...` as an algebraic system in
the coefficients, and see whether it is obstructed at the first nontrivial
level. Long shot because the resultant system is enormous; but the constraints
now available make the search space far smaller than it was this morning.

## C. Point counting over finite fields

A counterexample over C with `mu >= 2` reduces mod `p` for almost all `p` to a
map `F_q^2 -> F_q^2` whose generic fibre has `mu` points. Over a finite field an
injective map is bijective, so non-bijectivity is detectable by counting.
**Enumerate Keller pairs over small `F_p` with `deg < p`** - the degree bound
avoids the Frobenius counterexamples that make JC false in characteristic `p` -
and count fibres.

Verdict: cheap, parallel, and falsifiable in an afternoon. It cannot prove
anything, but the constrained parameter region is now small enough that a
targeted search is meaningful, and any hit would be extraordinary. Check first
whether JC in characteristic `p` for `deg < p` is already a theorem; if it is,
this experiment is vacuous and should not be run.

## D. The Weyl-algebra transport

`J(P,Q)=1` says `(P,Q)` is a symplectomorphism of `C^2`. Belov-Kontsevich and
Tsuchimoto relate `Aut(A_1)` and symplectic `Aut(C^2)`. Transport the plane
problem into the Weyl algebra, where filtration arguments, Hochschild
cohomology and the Dixmier conjecture machinery are available and the tools are
completely different from Newton polygons.

Verdict: the repository already carries HC4/DC2 material, and `docs/target.md`
records that a positive plane result inverts the doubled potential. The honest
risk is circularity - the correspondence is often proved *using* the plane
case. Cheapest test: write down precisely which direction of the
correspondence is unconditional, and whether anything non-circular crosses.

## E. Mixed Hodge structure on the fibres

`M_P = A/delta(A)` is Friedland's module, and JC2 is equivalent to its finite
generation. R16-C0 has just computed its first torsion layer,
`M_P[P-c] = C^(n_c)/C`. Friedland's Theorem 1 says finite generation forces
trivial monodromy on `H_1` of the generic fibre. **Put a mixed Hodge structure
on that cohomology** and ask whether trivial monodromy plus the weight
filtration forces genus zero - which Chau's constraints then contradict.

Verdict: a real bridge between two things we already have, and MHS is exactly
the tool that turns monodromy statements into numerical ones. Long shot because
the fibres are affine and open, so the MHS is mixed and messy. Cheapest test:
compute the MHS for the smallest nontrivial family and see whether trivial
monodromy is compatible with the puncture counts Chau forces.

## F. Tropicalization of the resultant

Chau's `R_0` has an explicit `(r,s)`-weighted leading form. Tropicalize the
whole system: the Newton polygon data become a balanced tropical curve, and
balancing is a strong global condition that is not weight-homogeneous.

Verdict: our RNS structure is already tropical in flavour, which is both the
attraction and the risk of re-deriving what the corner machinery says.
Cheapest test: tropicalize the two-edge structure and check whether balancing
at the two axis points is compatible with `Res(x dy)=0` on the branches.

## G. Arithmetic degeneration over Spec Z

A counterexample over C is defined over a number field, hence over a ring of
`S`-integers, and reduces at almost every prime to a characteristic-`p` Keller
pair - where JC is FALSE in general. So the reductions must all land in the
characteristic-`p` failure locus, which is well understood (Frobenius-type).
**That is a strong arithmetic constraint on the coefficients.**

Verdict: underused and genuinely different in kind. The known char-`p`
counterexamples have a rigid shape; forcing every reduction into that shape may
be impossible for a fixed-degree family. Cheapest test: take the char-`p`
failure classification and ask whether a single lift to characteristic zero of
fixed degree can reduce into it at two distinct primes.

## H. Formalize the decision procedure, not the conjecture

JC2 at fixed degree is a bounded first-order sentence over ACF_0 and therefore
decidable. Moh and GGHV run that procedure by hand and by computer algebra.
**Formalize the procedure itself in Lean**, so that clearing a degree becomes a
verified computation rather than a paper.

Verdict: not a proof strategy, but it makes the next twenty-five degrees
cheaper and trustworthy, and it is the one thing here that is certainly
achievable. It would also make this project's negative results citable.

## I. Catalogue the published failures

Su's withdrawn 31-version preprint, Charbonnel's retracted v5, the flawed Lemma
4.10 behind a claimed `B > 33`. Each is a natural-looking argument that breaks
somewhere specific. **The set of natural-but-false lemmas is data about where
the difficulty concentrates.**

Verdict: the repository already does this internally through
`blocked_inferences`; extending it to the published failures is cheap and would
sharpen the filter. Not a path to a proof; a path to not wasting months.

## J. Berkovich geometry at infinity

`A_f` has exactly one point at infinity, and the dicritical components are
type-2 points of the Berkovich analytification. Non-archimedean analytic
geometry gives a canonical framework for "branches at infinity" that is more
rigid than Newton-Puiseux bookkeeping.

Verdict: probably a reformulation rather than a tool, and reformulations are
what Lang's theorem warns about. Listed because the one-point-at-infinity
rigidity is striking and might be easier to exploit in that language.

## Marked as failing the uniformity filter

- Any new edge or row identity in RNS. Weight-homogeneous, cannot separate
  instances. Already prohibited.
- Further fixed-support CAS enumeration. Region exclusion, accumulates one
  region at a time, and its parameter region is excluded anyway.
- Another minimal-counterexample reduction. Fixed point by Lang's theorem.
