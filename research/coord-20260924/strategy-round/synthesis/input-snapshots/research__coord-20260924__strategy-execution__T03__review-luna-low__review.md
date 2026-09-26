# Independent Luna Low audit: T03 nondividing target-degree residual

## Freeze

- Base commit: `de4c2a107186eeec260021c83740fa3a409a2290` (checkout `HEAD` matches).
- Candidate SHA-256: `48c230a321571d9a2985a15ee964013586695c5f3df7509c98c6b2690ec74fd3` (recomputed; matches freeze).
- Worktree patch digest: `4701e7b7d7206eb478e15e91866ae766f7d77cc42939c347eb457c4f24209b39` (as recorded in freeze).
- Freeze manifest SHA-256: `931859954c3a361c9efff60f377c3eb25a8266cc6b9f8fe7bdc34ad2c6c9044b`.
- Recomputed pinned proof/review SHA-256 values match `review-freeze.json`: S08 proof/review `64609102d8865b746fae33116b4fdd14eb2b739f1a2f7b5692c765878d8f6c6d` / `143a2a22c6d483d38e57fd862ffeb844206d811f14a60756b70a136979b9f394`; mixed folds proof/review `e075d5f233cd74d3d8e5f5ed7bd6fb1025f9a68fc71920e357a8411c12f9bb22` / `767de4b9d9c533d9f9227e66dcbd1845eea1276052f3d84cbb437bbbe5d38511`; S10 proof/review `37012be8aac1e9a784cc537e80b6a4306224def139c3f4884866d355876e1b56` / `7f3f41ea43d2576176457d0961179e484af7a72ff1b6b0058dd3d01f905d99fc`.
- Relied-on degree lemma author SHA-256: `ebffe512d38ab38cbb965811d100d8533f671f24173a8c99e98af49ec3096bc4`; independent review SHA-256: `e305446238f8e60cc54047e3675b2a885d836da891d40b741abe47a30a5688d9`.

## Verdict

**PASS** for the stated conditional target-frame obstruction and source transport. No actual-source exclusion follows.

## Reviewed scope

For a finite birational polynomial parametrization with sorted degrees `1<d<N`, `d∤N`, `N∤d`, and `g=gcd(d,N)>1`, every polynomial automorphism of the target has sorted coordinate degrees `D>=d`, `E>=N`, with `g|D,E`. Under target postcomposition, the original Keller source, normalizer, field degree, source action, and markings are the same objects under the induced target identification. Consequently this component cannot enter the reviewed S08 coprime `(r,s)` interface or the S10 componentwise `gcd(r,s_i)=1` interface by target automorphism. The conclusion is only a route obstruction for this conditional class.

## Audit and first bad bridge

**First bad bridge: none found.** The Jung–van der Kulk normal form reduces an arbitrary target automorphism to affine end factors and nonlinear elementary factors represented as `(U,V) -> (V, alpha U + f(V))`, `deg f=k>=2`. The initial affine factor gives `(d,N)`, `(N,d)`, or `(N,N)`. In the first nonlinear step cancellation could occur only at `N=kd` in the `(N,d)` ordering, excluded by `N∤d`; the other orderings have strict degree dominance. In the `(N,d)` case with `kd<N`, the pair returns to `(d,N)`. Thereafter each nonlinear step on a strict pair `(a,b)`, `a<b`, gives `(b,kb)`. The final affine factor preserves a strict pair or ties it; a top-degree cancellation in a tie exposes the retained lower coordinate. These cases prove the two lower bounds.

The gcd assertion is also preserved: the initial degrees are multiples of `g`; a nonlinear step either has strict dominance and produces a multiple of the larger input degree, or the sole possible cancellation is the already excluded divisibility equality. An initial affine tie consists of two linear combinations of the original pair, so canceling their common degree-`N` part recovers degree `d`; a final tie after a nonlinear step similarly exposes the preceding lower coordinate. Thus all resulting coordinate degrees remain divisible by `g`. This verifies the prior reviewed lemma’s divisibility suffix as used here.

For `F=(P,Q)` and a target automorphism `alpha`, put `F'=alpha∘F`. Its Jacobian is multiplied by the nonzero constant `det D alpha`; `C[P',Q']=C[P,Q]` because alpha and its inverse are polynomial. Hence the integral closure/normalizer and field extension are unchanged. Properness and the nonproper value divisor are transported by the target isomorphism. The induced homeomorphism of target complements transports the fundamental-group action, base paths, and peripheral/branch markings (up to the usual basepoint conjugacy); it does not alter the source or its retained/omitted primes. The inverse formulas in T03 give both polynomial inverse identities in each direction, hence all four scalar identities. No source-coordinate change is involved.

The consumer interfaces are stated accurately. S08 requires `r>=5`, coprime `(r,s)`, its simple critical cusp/fold profile, contact conditions, degree bound, and the original-source contracts. S10 requires a common `r`, each component’s coprimality, distinct `s_i`, and—only for its `r>=5` source consumer—the mixed-fold/cusp profile and bound. The common divisor blocks these interfaces after every target frame. This does not rule out another consumer or exclude a source from JC2.

The curve control `(t^4,t^6+t)` is finite and birational, has `(d,N)=(4,6)`, and `q'=6t^5+1` has five distinct roots. Its all-frame even-degree conclusion follows from the lemma. It shows simple criticality alone does not create a coprime frame; it is not a Keller source or an S08/S10 source example, and it establishes no actual-source restriction.

## Conditional suffix that survives

If an actual complete source component independently has a lawful coprime frame meeting every relevant hypothesis, the reviewed S08 path-frame/source implication and the mixed-fold extension remain valid at their exact scopes. If every S10 component independently meets its pairwise-distinct common-`r` and componentwise-coprime hypotheses, its reviewed product/one-active reduction remains available; its source consumer is limited to the stated `r>=5` profile. The auxiliary curve control does not transfer a source action.

## Non-claims

No actual Keller source in the nondividing class is produced or excluded. T03 does not show every A1-normalized source has this degree pattern, does not exclude the pattern from the actual source carrier, and does not establish unrestricted JC2 or the four inverse identities for an arbitrary Keller pair. Target automorphisms are covered; source-coordinate changes are not. S08/S10 hypotheses are not broadened.

## Reopening condition

Reopen the route only on a concrete new actual-source valuation/branch-budget result excluding or constraining this degree class, a proof that a particular actual component admits a coprime frame by a transformation outside the covered target-automorphism setting, or a new reviewed consumer whose hypotheses accept the nondividing class. A changed S08/S10 interface requires review of that exact new interface.
