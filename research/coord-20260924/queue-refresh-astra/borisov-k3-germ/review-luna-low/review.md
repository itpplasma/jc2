# Independent Luna Low audit: Borisov k=3 marked germ

24 September 2026. Fresh audit of the exact narrowed candidate. The audit
checks the degree-(9,6) primitive branch list and the conditional `N=7`
cover-complement exclusion. It does not review the upstream source entrance
beyond verifying that the candidate uses its pinned hypotheses as stated.

## Freeze verification

- Base commit exists: `3e89702f16759a9f54ebf6515aa87fe062489340`.
- Candidate `result.md` SHA-256 matches: `109774e0ef71461bdc9fb6f1eef3ce04207d427355fe6442874b56fb069f038e`.
- The tracked candidate patch file matches: `82dc721fd0a8d3ce818fd9da3047110870a3d843d728882d672a49c1e7c993e7`.
- The candidate path is absent at the base commit, as expected for this
  frozen new-file patch. The ordinary `git diff BASE -- result.md` is empty
  because the file is untracked; the manifest's explicit `candidate.patch`
  is therefore the applicable patch artifact and its hash matches.
- Both supporting computation hashes match the manifest. Running
  `python3 series-certificate.py` exited successfully and reproduced its
  stated exact coefficient and seven-example summaries.
- All listed dependency hashes, including the source-screen result/review,
  cyclic-chart proof/review, multi-active proof/review, torus-cusp proof/review,
  and frozen Borisov PDF, match `freeze.json`.

The working tree contains unrelated pre-existing untracked files. No candidate
or authority files were changed; only this review file was written.

## Verdict

**PASS.** The two narrowed claims are supported under the explicit hypotheses:

1. The complete list of topological characteristic data for primitive
   polynomial normalization parametrizations of exact coordinate degrees
   `(9,6)`, multiplicity four, with at least two Puiseux pairs is the seven
   rows in the candidate.
2. Given the pinned cyclic-chart and local orbit/saturation data, the marked
   local summand with `N=7` is impossible.

No first unsupported bridge remains inside this scope. The conclusion is
conditional on the exact complete-diagram/source entrance and does not assert
existence for `N=8,...,11`, an actual Keller realization, or JC2.

## Puiseux-completeness audit

The possible local orders and coordinate degrees are handled exhaustively.
Multiplicity four makes exactly one coordinate order four. When that is the
degree-six coordinate, its normalized form is `t^4(1+a t+b t^2)`; subtracting
a scalar multiple from the degree-nine coordinate preserves degree nine and
raises its local order. A two-pair branch first drops the gcd from four to two,
so its first characteristic exponent is even. An order not divisible by four
can first occur by degree nine. If the first order is divisible by four, it
must be eight. Cancelling the terms corresponding to exponents 9, 10, and 11
then forces `a=b=0`, contrary to degree six. Thus the first exponent is 6 or
10, as claimed.

For first exponent 6, the `a=0` case has odd characteristic terms only from
the `t^7` and `t^9` coefficients; if both vanish, the pair factors through
`t^2`. For `a != 0`, the exact Lagrange inversion expression and the
coefficient system at 7, 9, 11 give the displayed determinant, singular-rank
obstruction, and unique rational solution. Its 13th coefficient has precisely
the displayed roots. At `b=-5/18`, the exact 15th coefficient is nonzero;
at `b=1/4`, the pair factors through the degree-three polynomial `h` and is
locally nonprimitive. These conditions rule out every later odd exponent,
not just a bounded search. For first exponent 10, subtracting `x^2` leaves
the stated order-10 through order-12 polynomial. The 11th coefficient is
nonzero except at `b=-5/6`, where the 13th is nonzero.

When instead the degree-six coordinate has order greater than four, order
five is one-pair and order six makes that coordinate a multiple of `t^6`.
The degree-nine coordinate has the form `t^4 U(t)` with `deg U=5`; its first
nonzero odd term has degree 1, 3, or 5 and supplies exponent 7, 9, or 11.
With no odd term both coordinates factor through `t^2`. This exhausts that
coordinate-order case.

The examples certify attainability of all seven rows. They have exact degrees
and local multiplicity four. A nontrivial polynomial right-composition degree
can only be three because it divides both 6 and 9. At the marked point, an
unramified degree-three inner polynomial would leave outer coordinate orders
at most 2 and 3; a ramified one makes all local characteristic data even.
Both contradict the listed branch profiles, so the displayed pairs are
primitive. The semigroup generators `<4,beta1,beta1+beta2>` give conductors
`2 beta1+beta2-3`; direct enumeration agrees in all seven cases. The generic
polar intersection is conductor plus `m-1=3`. In particular, the order 14
of `y^2-x^3` in a `(4,6,15)` representative is consistent: it lies in
`<4,6>` and does not detect the later minimal generator 21.

## Conditional `N=7` cover audit

Under the frozen entrance, the selected finite normalizer germ has degree
`N=7` and is ramified only along its index-seven divisor `E`. The local
residue degree of `E` is one. The cyclic smooth cover has degree four over
this germ, and its boundary `D` maps to the target branch with degree four.
Thus `D` accounts for `7*4=28` sheets over a generic point of the branch,
equal to the total smooth-cover germ degree `4*N=28`. Any other divisor over
that branch would contribute positive generic degree, so there is none; in
particular the reduced inverse image is exactly `D` as a germ.

The reviewed cyclic-chart identity supplies Jacobian divisor `6D`, so this
germ has no other branch divisor. Restricting the finite germ off the target
branch is therefore an unbranched degree-28 cover. Its source is the
connected local complement of a smooth disk `D`, with fundamental group
`Z`. It follows that the target branch-link group has a finite-index cyclic
subgroup. Every branch in the list is singular, with positive Milnor number
(indeed at least 16). By the Milnor fibration, its link-complement group has
commutator subgroup a nonabelian free group, so it cannot be virtually
cyclic. This contradiction is valid for the selected germ alone; other
global points and index-one missing primes are not removed or reallocated.

The candidate correctly distinguishes this local Euler excess
`Delta_loc=N-7` from the cyclic-chart polar surplus `b`, and it does not use
the table's branch Milnor number as `mu(H)`. Its residual statement leaves
`N=8,9,10,11` unresolved.

## Scope boundary

The source entrance remains conditional exactly as pinned: the complete
Borisov framework is not asserted to be realized by a Keller pair. The
reviewed screen is used only for the quotient, degrees, residue, axis, local
orbit and Jacobian facts explicitly listed in the candidate. No inference
here establishes the higher-`N` local finite germ or global compatibility.
