# Independent audit of CI-04b joint pole sections

21 September 2026.  This is an isolated review only; no author file, PLAN,
proof graph, route ledger, script, or pre-existing review was edited.  No
promotion, commit, full gate, or Lean run was performed.

## Frozen candidate and dependencies

The requested exact base is

```text
e4b3cdcdaf1229d3bd0cbc51dff78f2cf73da9c9
```

The candidate packet blobs at that base are:

```text
CI-04b/01-target-and-bridge.md  62e6a336c8052c3c38ad96d60576814b8c6221bc
CI-04b/02-result.md             2cf4cdeb8c11677663f392828eeb90e9863f879c
CI-04b/README.md                dd67f32f9e889ad351393a006ef6c81bcb5ae782
CI-04b/receipt.txt              f1d2ed93ad3279e7ca6752622521975083fb05d4
CI-04b/abstract_search.py       b6854d94c899a3dd74454b43638ddf4f5bf06c5f
CI-04b/check_det_formula.py     b69a19c64db4397dd214303fb88318a5cefacbd9
CI-04b/check_random_lattice.py  131c9f8026ec81f8db0c1d4985039461b0c9f3a1
CI-04b/joint_ledger.py          d560b971c7d0f9fd6a71c5756e21c48c0b96faeb
```

The named source pins read for this bounded audit are:

```text
CI-04/02-result.md                                      3af8f84381c140573d30512222ec8d19741ca70
CI-04/review-fable-theorem-E-20260921.md                8619dd73858f3d38662780106fd425c38089f6f0
final-assembly-20260921/05-keller-to-divisor-interface  67a138f11e813e972568dcc2ae53c581ac466d24
literature/bgv-2026-endomorphisms-dossier.md            acc3674bdce721b40bf807d64652a43c1327c39b
C/immersed-source-extension-20260921.md                 be44ed7b1118e00ccc5ed23d9c3d26a2cad2afb6
C/201-actual-keller-source-interface.md                 6b172e8fac3217a752b022708681d8a88e5a352f
C/202-luna-review-actual-keller-source.md               e6c763738a67c59bb47d75887cf32fa24b9e2dea
```

The shared checkout had unrelated dirty paths at the freeze.  The candidate
files above matched the requested base; the review directory is the only new
path written by this audit.

## Verdict

**VERDICT: REPAIR** for the complete reviewed packet, with the following
scope split:

* Theorem S.1--S.3, S.4(a), the identity system, (star)/(double-star), and
  Lemma 4.1 PASS at their stated imported hypotheses.
* The finite enumeration is exact only after one missing WLOG sentence is
  supplied (below), and only inside its printed caps.
* The claimed universal incompatibility remains **FAIL WITH SCOPE**: the
  finite search does not prove the open discriminant implication.

### First bad bridge

The first unsupported bridge is in the *enumeration contract*, not in the
pole-section crossing argument: the code permits at most one VF cluster per
D-type dicritical, while S.4(b) only says that BGV gives at most one
non-contractible cluster **after contracting the contractible ones**.  The
packet does not explicitly prove that this contraction can be made WLOG while
preserving the joint morphism, the smooth SNC compactification, and the
intersection data used by the search.  Without that adapter, a joint
resolution may have several exceptional clusters over distinct smooth points
of the same missing prime, and the search omits them.

Exact repair: add the local reduction as part of S.4(b).  Over a smooth point
of `Y` the proper birational map `X~^0 -> Y` factors into point blow-ups of a
smooth surface; contract that entire exceptional cluster.  Its image is a
smooth boundary point of the missing `A1` prime, so the contraction preserves
the open `A2`, the two maps to `P1 x P1`, and the SNC boundary.  Do this at
all smooth points first.  BGV's at-most-one-singular-point statement then
leaves zero or one VF cluster per D-type, exactly the search model.  This is a
local standard factorization/contraction argument and does not alter S.1--S.3
or any displayed identity.

## Reconstruction of the requested bridges

### S.2(i) and S.3 crossing exclusion

For two P-pole sections meeting at finite `P=a`, choose the same high-`Q`
tube `U` used in Theorem E.  Their pieces meet in `U`, hence lie in one
connected covering component `U_i`.  The repaired Theorem E argument gives a
proper map `(phi,w):U_i -> Delta x disc` whose generic central fibre is one
point; two distinct section pieces would give two points over generic `a`.
Thus P-sections are disjoint.  At `P=infinity`, a polar component would be a
third SNC component.  The Q-symmetric argument is identical.

The same Lemma C/SNC argument excludes Ps--Dd and Qs--Dd intersections.
Two Dd components would make a cycle with their unique attachments to the
connected polar fibre.  If a Ps and Qs cross, S.2(v),(vi) make the union of
the two sections and all private VP/VQ clusters closed under adjacency; the
boundary tree then equals this union.  Hence there are no corners or Dd's,
and the crossing orders give `sum n_i = mu = 1`, contradiction for `mu>1`.
This bridge is valid once the repaired Theorem E input is accepted.

### S.4(a) contraction

For a VP cluster over `a`, the extended root `w=Q^{-1/n_i}` in the same
Theorem E tube gives the proper bimeromorphic morphism
`(phi,w):U_i -> Delta x disc`.  Its exceptional set is precisely that VP
cluster.  Factorization over a smooth target contracts it by boundary point
blow-downs; locally the remaining maps are `(phi,psi)=(s,w^{-n_i})`, so the
joint map remains regular and the open plane is unchanged.  VP and VQ
clusters are disjoint in the no-crossing `mu>1` case.  Therefore the WLOG
removal in S.4(a), and the divisibility formula
`E_i^2=-n_c/n_i`, are sound.

### (star) and (double-star)

Put `rho_E=r_E-(m_E+n_E-1)=lambda_E+m_E+n_E` on a corner.  Adjunction for
the reduced boundary gives `(K+B_red).E=val(E)-2`.  Substituting
`lambda_corner=rho-m-n`, `lambda_Ps=-n_i`, `lambda_Qs=-n'_k`, and
`lambda_Dd=e_j`, then cancelling the `m` and `n` terms with `(F_A),(F_B)`,
gives exactly

```text
rho_E w_E + sum_corner_neighbors rho + sum_Dd_on_E e_j = val(E)-2.
```

Summing over the corner tree and using
`sum val(E)=2(c-1)+b_p+b_q+#Dd` gives (double-star).  The formula includes
the `e_j` term (and therefore becomes `sum(e_j-1)` after summation); it is
not a genus or determinant assumption.

### Lemma 4.1

The section vectors make `L -> Z^2`, `x -> (x.A,x.B_Q)`, surjective, with
kernel `L_0`.  The Gram matrix of `S=ZA+ZB_Q` is
`[[0,mu],[mu,0]]`, while `S` maps to `mu Z^2`; hence
`[L:S+L_0]=mu^2`.  The finite-index orthogonal-sum formula gives

```text
det(L) = disc(S) disc(L_0) / mu^4 = -disc(L_0)/mu^2.
```

The displayed integral basis for `L_0` has `r-2` vectors and is generated by
eliminating Dd, then P-section and Q-section coefficients.  No primitivity
assumption is being smuggled in.

## Exact independent checks

`independent_oracle.py` is a fresh Fraction/Bareiss implementation; it does
not import the packet scripts.  It checks M1, the displayed `mu=3` candidate,
the same candidate with the recorded one-vertex VF Schur cluster, (star),
(double-star), the componentwise adjunction identity, the integral `L_0`
basis, and Lemma 4.1.  It also checks the receipt's adjunction-dropped
mutation (one `-2` corner, two reduced P-sections, two reduced Q-sections,
free D weight `+3`): the fibre equations hold, `det=5`, and `2` does not
divide the determinant.  Result: `FAILS = 0`; full output is in
`oracle-receipt.txt`.

The author's `abstract_search.py` was not claimed as an independent replay:
the local environment lacks SymPy (`ModuleNotFoundError: sympy`) and the
bounded result is retained only as the author's exact-computation evidence.

## Enumeration scope and surviving suffix

After the VF reduction repair, the search specification is a faithful finite
superset of the stated skeleton: corner form negative definite, integral
fibre multiplicities, section divisibility, corner resonance/adjunction,
`1<=e_j<=mu-1`, common Chau slope, negative-definite VF trees, and the global
unimodularity/signature/genus tests.  The caps remain genuine caps:
`r<=10`, corner/VF weights `>=-W`, VF size cap, and `mu<=6` in the runs
reported.  No finite result implies the open statement
`|disc(L_0)| != mu^2` for every `mu>1`; a candidate beyond the caps with
`|disc(L_0)|=mu^2` is not excluded.  The exact successor is therefore either
the repaired reduced-VF contract plus a new universal discriminant argument,
or an exact source construction outside the caps.

## Conditional suffix / non-claims

The packet supplies a useful universal skeleton and necessary identities only.
It excludes no Keller source and does not prove JC2.  The controls are
mutations, not source applications.  Theorem E, the actual-source interface,
BGV, and Chau statements are consumed only at their recorded scopes; no
novelty or stronger source theorem is inferred here.

Reopen the repair if the contraction over smooth points fails to preserve the
joint morphism/SNC pair, if missing primes can meet so that one VF fibre joins
two Dd components, or if the BGV singular-point bound is unavailable at the
exact normalization used.  Reopen the universal route only with a proof of
the discriminant implication or a beyond-cap exact counterexample.
