# Bounded review 138: the positive-branch trace blocker

19 September 2026. This note attacks the still-open implication

~~~
I_P=(1)  ==>  nu(P)=1
~~~

through the finite coordinate-trace detector. It is a research/control note,
not a proof of the Jacobian conjecture and not a replacement for the project
dashboard. It does not edit PLAN.md, the proof graph, or the route ledger.

## Frozen inputs and exact replay

The review loaded the current worktree at
HEAD=1da8f5b17a4dd81c3031acb327cca77dda90c5c3. Concurrent controller edits
were present in neighboring files; they were not used or modified. The named
inputs were frozen by these SHA-256 digests:

| input | SHA-256 |
|---|---|
| PLAN.md | 53c2ac1877c4db55e8209a2d028634ef8459480343df98c1f773594aaa905dbd |
| frontier-native-fiber-trace-20260919/01-fiber-kernels-and-retained-sheet-traces.md | 14ac61a22016e80dce504897ca422004b383462d9d4b573b5d07a98a881f56a5 |
| frontier-native-fiber-trace-20260919/check_fiber_trace.py | f8c4da08a622c66cb9fc7f8f85b3c81a1198841c59ed660ffa0294aa978cc996 |
| 112-positive-trace-lane/sharp-coordinate-trace-cutoff.md | 4f01ca971fa226950f6eb976938d98facf1544b66d6ce88016c5f3d547b839e3 |
| 112-positive-trace-lane/check_sharp_coordinate_trace_cutoff.py | 8fcfc8fa316a620f455e3b01e5ac54fbf1a597fd3ac0764386be8e1419b16ca5 |
| time-pole-degree-and-missing-sheet-budget-20260919.md | 884a8b3571f79983303e9787d056f6e5b3dc6fcd97d3e7e7f7a52bbf6961a8ac |
| time-degree-pair-certification-handoff-20260919.md | 7bb54c34903282b1c608a3a147174f9347cbdbad289716681d1651d930ccc6dd |
| 121-intrinsic-module-review/121-intrinsic-module-review.md | 237148f920a2c76254708c6064d0fc050531510f33da79ed54d8545690fa6796 |
| 122-trace-defect-review/trace-image-point-defect-review.md | 064eaffdbc14803ec376430bacbbd0da3ffb40a1a90946612ee0f0e47bfa17db |

The two existing exact controls were independently replayed without writing
repository files:

~~~
python3 research/r30-general-polar-rules/112-positive-trace-lane/check_sharp_coordinate_trace_cutoff.py
sharp coordinate-trace cutoff: PASS; N=2,...,8

python3 research/r30-general-polar-rules/frontier-native-fiber-trace-20260919/check_fiber_trace.py
status: PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW
sharp_non_keller_trace_families: 12
newton_controls: 18
fiber_cases: 7
idempotents_checked: 7
~~~

The replay checks exact rational/matrix identities only. It does not certify
the source-uniform Keller step below.

## Minimal Keller-dependent lemma that would close this branch

Let B=C[x,y], let P be a polynomial submersion, and write

~~~
delta(f)=J(P,f),       I_P={h in C[z] : h(P) belongs to delta(B)}.
~~~

If I_P=(1), choose Q in B with delta(Q)=1. Then

~~~
F=(P,Q),       J(P,Q)=1,
A=C[P,Q],     K=Frac(A),  L=C(x,y).
~~~

The Keller differential makes F: A2 -> A2 dominant and quasi-finite. Put
N=[L:K]. The reviewed time-degree identity identifies this N with the pole
degree nu(P) of the rational time Q (with the usual nonzero constant rescaling
if the mate has Jacobian kappa).

The exact missing lemma can therefore be stated as follows.

> **TR-Keller (minimal detector form).** For every polynomial Keller pair
> F=(P,Q) as above, and every 1 <= j <= N-1,
> Tr_(L/K)(x^j) and Tr_(L/K)(y^j) belong to A.

The question's requested range 1 <= j <= nu(P) is stronger; the displayed
range is the minimum needed by the detector. Theorem 2 of the native
fiber-trace packet proves the following conditional chain:

~~~
TR-Keller
  => all lower coordinate traces are regular at every target height-one prime
  => x and y are integral over A (Newton identities and normality of A)
  => F is finite.
~~~

Since J(P,Q)=1, this would make F finite etale. The standard triviality of
connected finite etale covers of A2_C then gives N=1, and hence nu(P)=1.
Thus TR-Keller is an exact positive-branch target, not a harmless auxiliary
regularity statement.

## The first unsupported implication

The first unsupported bridge is precisely

~~~
J(P,Q)=1  (equivalently 1 in I_P)
  => no polar conjugate of x or y over any target divisor
  => all lower coordinate power traces are regular.
~~~

The local trace proof does not supply this bridge. At a target DVR, if r > 0
conjugates of one coordinate have negative valuation, the retained affine sheet
only gives r <= N-1. Newton identities then prove the opposite detector
statement: at least one of the first r total power sums has a pole. They do
not say which moment is nonzero, nor do they make the moments regular. The
constant-Jacobian identity has not been converted in the reviewed material
into a valuation or residue identity that excludes these polar conjugates.
Consequently the open bridge is not the Newton step, normality, or the
finite-detector conclusion; it is Keller-specific cancellation before Newton.

The trace-defect/codifferent notes likewise give necessary local module and
residue containments for supplied finite-normalizer data. They do not furnish
the uniform source statement TR-Keller. The intrinsic I_P review also
explicitly stops before producing a nonzero cyclic obstruction in every
polynomial-mate case.

## Mandatory non-Keller pole controls

These controls do not refute TR-Keller, because their Jacobian is not a
nonzero constant. They rigorously refute weaker proposals that use only the
plane source, quasi-finiteness, a retained sheet, and initial power-sum
cancellation.

### 1. Quasi-finite retained-sheet family F_m

For every m >= 2, set

~~~
F_m(x,y)=(u,v)=(x, x y^m+y).
~~~

This map is surjective and quasi-finite: over u != 0, the generic fiber
has degree m, while over u=0 the equation is y=v, so there is no
positive-dimensional fiber. In K=C(u,v), multiplication by y has the exact
characteristic polynomial

~~~
T^m + (1/u) T - v/u.
~~~

Newton identities give

~~~
Tr(y^j)=0                    (1 <= j <= m-2),
Tr(y^(m-1))=-(m-1)/u,
Tr(x^j)=m*u^j                (j >= 1).
~~~

At the divisor u=0, the affine sheet y=v is retained and the other m-1
sheets escape. Thus all coordinate traces through N-2 cancel or are regular
even though the map is not finite; the first pole occurs exactly at the
detector endpoint j=N-1. Indeed the pole already proves y is not integral
over C[u,v], hence F_m is not finite. Its Jacobian

~~~
J(F_m)=1+m*x*y^(m-1)
~~~

is not constant. Therefore any proposed lemma omitting the actual Keller
identity is false, even with the strongest retained-sheet and quasi-finite
hypotheses used by the detector.

### 2. Root-of-unity cancellation G_N

For N >= 2, take

~~~
G_N(x,y)=(c,d)=(x y,y^N).
~~~

Here L=K(y), y^N=d, and x=c/y, so the extension has degree N over
K=C(c,d). The exact multiplication-matrix replay gives

~~~
Tr(y^j)=0,              Tr(x^j)=0       (1 <= j <= N-1),
Tr(y^N)=N*d,            Tr(x^N)=N*c^N/d.
~~~

Thus all 2(N-1) detector traces can vanish while the endpoint trace has a
target pole. The map is dominant and generically finite but has a
positive-dimensional special fiber, so it is deliberately not a
quasi-finite Keller control. Its role is to show that root-of-unity
cancellation itself carries no regularity conclusion; F_m supplies the
quasi-finite retained-sheet version. Its Jacobian is N y^N=N d, again
nonconstant.

The two controls leave exactly one possible escape for a proof: a genuinely
Keller-specific identity must prohibit the F_m-type first endpoint pole, not
merely reproduce the lower cancellations already seen in both families.

## Scoped verdict

**VERDICT: OPEN, with a rigorous negative control.** The finite coordinate-trace
detector and the two exact replays are sound at their stated scopes. No exact
source/Keller lemma forcing TR-Keller was found. The first unsupported bridge is

~~~
constant Jacobian + polynomial source
  => regularity of every lower coordinate trace at every missing divisor.
~~~

The non-Keller controls show why this bridge cannot be replaced by
quasi-finiteness, retained-sheet counting, or formal power-sum cancellation.
They do not provide a Keller counterexample and do not weaken the open status
of I_P=(1) => nu(P)=1. A future positive result must expose a new source-level
use of J(P,Q)=1 that rules out the endpoint behavior of F_m, with all target
divisors and polar conjugates retained.
