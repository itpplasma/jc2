# Independent Luna review: constant, square-quartic, and sextic continuation

26 September 2026. **PASS WITH SCOPE.** Fresh independent review by the
assigned `gpt-6-luna` child model. No bad bridge found in the all-degree
constant-slope or square-quartic exclusions. The listed sextic continuation
also passes conditionally on its separate same-source field reduction. This
review records no promotion or shared-state change.

## Frozen inputs and reproduction

The constant-slope candidate is frozen at base
`8d79d4c75b1371c08145689836c485408e20c8ab`; its result SHA-256 is
`619454e92f1aeeba8f6e44128c7d3f6ab066b32810afe11eae528938b847508f`, verifier
SHA-256 `e84a0763b44c4ae57d633cd5042fdd0afd143cd16add629bedd7aeeb753f8c82`,
and freeze SHA-256 `27a52c23191f1a6388b05551f0a62526b376ac474cc53fc498b39b8dbcdd1f9b`.

The nested quartic candidate has the same base; its result SHA-256 is
`bc996596043862b8258c56081bb45eefb441ac805882f9fd4b6edfc925c0eaab`, verifier
SHA-256 `a51a8844c30c1ac3fa80821210733c0de0eebc8d653cadbf84b5c0bbc0ff302b`,
and freeze SHA-256 `9c3ee576ab82a8c2841795a6474cd751597478a01fea8b3a451ffc6024404f4c`.
Their frozen candidate patch digests are respectively
`900ef6ffb9f17e5cb2484141d53d703e38a51a909f3e573ba814df658dc761af` and
`41664e8aefa8868896a786c40f541cacb2a2ab5c2bcb51b45b8ab4350e51aa2c`.

The corrected-J2 aligned packet's result SHA-256 is
`352799ad3140c3868e95c5698e3579bdd44722070ae95365dfe19cb871eb2f6a`,
reproducer SHA-256 `67cbafa1b4aa15fe28fc496d3fc26a7091b442c6431d2bc2a93fc8824bdfbf21`,
and freeze SHA-256 `60d3b1c2f878ce73b43ceae17e27f6a3c7a5ae9696139d026b7c60a7e5561538`.
The sextic field-classification result/review-freeze hashes are
`25d4eb6205969248618054db52b59e0fac3a8ae96b777a694b8c3713293316e1` /
`2ad9f1507e59455c43cd9aa4b56b92f42a927f92974f955daa1097dad817c07e`; the
normalized eigenpair result/review-freeze hashes are
`5b5b6286274bb8d59f5813ab76c7bb02e81957447ccf197ebcb6d9a93bb82b15` /
`e968fced9310757179991b981683064c65cc1672f2b1661a242f6b0aa1c3d2b3`.

Verifier commands were attempted from their documented directories:

- `python3 verify.py` in the constant candidate directory: exit 1,
  `ModuleNotFoundError: No module named 'sympy'`.
- `python3 verify.py` in `quartic-refill`: exit 1, same missing dependency.
- `python3 reproduce.py` in `continuation-j2-aligned-20260925`: exit 1,
  same missing dependency.

The frozen constant packet records `timeout 120s python3 verify.py`, exit 0,
runtime 0.88 s. The quartic `verification.json` records its exact verifier
command with exit 0 / PASS. The corrected-J2 independent review records a
successful `python3 reproduce.py` run for both aligned profiles and confirms
the old weights fail. Those recorded runs were not reproducible in this
worker environment because SymPy is unavailable; I do not claim a fresh local
PASS for them.

## Constant-slope exclusion

The full chain identity makes the W-leading coefficient constant; the full
power identity then yields `U=a*t+b(s)` with `a` a nonzero constant. The
substitution `v=U` is a polynomial automorphism of the same source. At each
root of the polynomial potential, the invertible Jacobian of `(P,Q)` conjugates
the vector-field derivative to `diag(h*kappa,k*kappa)`, so every root is
simple with derivative `-hk*kappa^2`. Polynomial root counting forces a
nonconstant potential to be affine. Its linear vector field has eigenvalues
`h*kappa,k*kappa`; coprimality and `h,k>=2` make the polynomial eigenspaces at
those weights one-dimensional and linear, contradicting `t`-degrees at least
six. The constant-potential case, including zero and no-equilibrium cases,
is handled separately by expansion in polynomial coordinates. I found no
missing equilibrium case, unjustified transfer, or finite-degree assumption.

## Square-quartic exclusion

The same-source chart transport is valid: `u^3 F` belongs to the selected
chart ring, which bounds `deg(b)<=3`; the `chi^0` coefficient of `E(chi)` in
`u^(-1)C[u,chi]` forces `c=-b3` for every root position. At off-fibre
equilibria, the raw determinant identity gives `q'(rho)+K*rho=0` at each
nonzero root. For `b0!=0`, all roots are nonzero; root counting reduces the
polynomial to degree at most two, and the degree-two, degree-one, and
constant cases are each contradicted explicitly. For `b0=0`, the invariant
fibre's equilibrium line and common-factor cases are excluded. The remaining
fibre equilibrium gives `b1 in {h,k}`; writing `q=x^2 R`, root counting
forces `R` constant and then `b2=b3=c=0`.

In the remaining normal form, the rational coordinates `U,V` are invertible
formal coordinates at the origin. The full formal eigenspace at the relevant
weight is `C*U`; any polynomial eigenfunction would imply
`(L+C*x^3*t)P=c*x` (or the corresponding identity for Q), impossible because
the nonconstant factor is coprime to x. This establishes the transfer from
formal series back to polynomials without a degree cutoff. I found no missing
degenerate equilibrium or formal-to-polynomial bridge.

The corrected J2 caveat does not affect either all-degree proof. The corrected
packet supports only the aligned finite prefix through R2/J2 and the top three
membership rows at `(d,h,k)=(3,2,3)`, root zero, `e=2,3`. The old J2 weights
remain wrong in the parent/full-array/child displays; those particular old J2
audit claims must remain invalidated.

## Sextic continuation, limitations, and reopening

The reviewed field-classification result reduces the sextic source pair,
under its exact selected-chart hypotheses, to the necessary normalized field
with `{h,k}={2,3}`. The separately reviewed normalized eigenpair theorem
excludes two polynomial eigenfunctions of weights 2 and 3 with nonzero
Jacobian in that field. This is a valid global continuation for the same pair
once that source-field reduction/admission applies. Neither result supplies
universal chart admission, a full-array survivor, W16 closure, or JC2.

**Verdict:** PASS WITH SCOPE for the constant and quartic exclusions; PASS for
the conditional sextic continuation. Reopen on a concrete counterexample to
the chart transport, an omitted equilibrium stratum, the formal eigenspace
argument, or the same-pair source-field implication. Do not reopen solely on
the known J2 display defect; the corrected finite-prefix result already
isolates that defect and does not enter these exclusions.
