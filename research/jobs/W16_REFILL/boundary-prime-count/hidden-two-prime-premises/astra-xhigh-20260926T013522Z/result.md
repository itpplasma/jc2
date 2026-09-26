# Singleton boundary: premise audit and source-field rigidity

26 September 2026. Worker 5.7; consumer `W16_SCOPE_ASSEMBLY`.
**AUTHOR-LEVEL — genuine narrowing, independent review required.**
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The coverage audit is substantially dominated by the reviewed common-frame,
normalization, and source-degree theorems. None establishes two actual missing
primes. The new implication pursued here is that a singleton boundary makes
every target-field automorphism preserve the original source plane. Thus the
already-reviewed faithful source-stabilizer theorem applies to the entire
field automorphism group, not just its source-preserving subgroup.

The lead's concurrent [branch-logic audit](branch-logic.md) supplies a separate
logical correction: a universal r>=2 producer is unnecessary for proving a
conditional exclusion under `Source AND r>=2`. Such a theorem can be assembled
with a separate singleton exclusion. The singleton gap reported here must
not be used to block otherwise valid conditional multi-prime research.

## Exact carrier and singleton narrowing

Fix one hypothetical polynomial pair in the assigned scope:
`S=C[x,y]`, `R=C[P,Q]`, `J(P,Q)=kappa in C*`,
`K=Frac(R)`, `L=Frac(S)`, `mu=[L:K]`. Let `A` be the integral closure of
literal `R` in `L`, `Y=Spec(A)`, and `X=Spec(S)` its actual source open.
Assume the **complete** complement is a single prime `D=Y\X`.
Set `Gamma=pi(D)`, `e=e(D/Gamma)`, and
`f=[C(D):C(Gamma)]`. No Kummer extension replaces `L`.

Then

```text
D ~= A1;  Gamma is irreducible and singular;
mu >= e*f + 1,   e >= 2;
Aut_K(L) = 1.
```

Equivalently, if `M/K` is the normal closure, `G=Gal(M/K)`, and
`H=Gal(M/L)`, then `N_G(H)=H`. A generic meridian of `Gamma` has cycle
type `e^f 1^(mu-e*f)` in the degree-mu action. In particular, singleton
does not mean one cycle or total ramification; there is a retained sheet.

**Proof of the numerical assertions.** BGV Corollary 11.4 gives `D=A1`.
Choose an irreducible equation `h` for `Gamma` in the polynomial ring `R`.
Its same-source pullback `h(P,Q)` is nonconstant, so has a nonempty zero
curve in `X`. Because `F` is quasi-finite, each such curve dominates
`Gamma`; its closure in `Y` is a retained height-one prime over `Gamma`.
Its normal ramification index is one, since `F` is étale on `X`.
The fundamental degree sum over the target DVR therefore gives
`mu=e*f+sum_retained f_C >= e*f+1`. In particular `mu>1`.

The independently reviewed integral-generator continuation proves that an
actual finite normalization of degree greater than one has a ramified
height-one prime: otherwise, deleting finitely many target points yields a
connected finite étale cover of the simply connected punctured complex
plane `C^2\Z`, forcing degree one. Every ramified prime lies outside `X`.
Here the only candidate is `D`, so `e>=2`. At a generic complex point of
`Gamma`, `D` supplies `f` points of ramification index `e`; retained primes
supply the remaining simple points. This proves the meridian cycle type.

**Proof of source-field rigidity.** Any `sigma in Aut_K(L)` fixes `R`
pointwise and preserves its integral closure `A`, hence acts on `Y` over
the target. It preserves ramification indices of height-one primes. The
unique ramified height-one prime is `D`, so `sigma(D)=D`. Consequently it
preserves `X=Y\D` and induces a polynomial automorphism of the *same* `S`
fixing `P,Q`. The reviewed faithful-stabilizer theorem says this automorphism
is identity; therefore so is `sigma` on `L`.

For clarity, that theorem's decisive suffix is: the source automorphism
has finite order because `L/K` is finite; a finite-order plane polynomial
automorphism has a fixed point; invertibility of `dF` makes its derivative
identity there; a finite-order characteristic-zero germ tangent to identity
is identity. The primary fixed-point premise was independently checked in
the cited review. The new bridge above is preservation of `S`, which the
earlier theorem required as input. Finally
`Aut_K(L) ~= N_G(H)/H`, proving the normalizer condition.

This argument also works when **every** actual missing prime is ramified:
the complete missing support is then intrinsic under `Aut_K(L)`. It does
not apply merely because *some* primes ramify. Unramified missing primes
must not be relabeled retained because their meridians have fixed sheets.

## Primary-source singleton audit

The local BGV PDF is arXiv:2609.05746v1. I read Theorem 11.2 and the relevant
proof, Corollary 11.4 and its proof, and Corollary 11.8 (printed pp.52–57).
Theorem 11.2 assumes a connected affine normal surface with open `A2` and
irreducible complement. It produces an `A1`-fibration, permits arbitrary
positive multiplicity `q`, and permits a cyclic quotient singularity. It
does not exclude such a surface from being an actual finite normalizer.
In our notation its ambient `X` is `Y`, and its boundary `Y` is `D`.
[Primary version](https://arxiv.org/pdf/2609.05746v1).

Chau, *Non-zero constant Jacobian polynomial maps of C2*, Ann. Polon. Math.
71.3 (1999), Theorem 4.4(E3), printed pp.304–305, says every irreducible
component of the deficient-fiber/nonproper-value set is singular. I read
the theorem, its proof, and the surrounding definition/parametrization
context in the local PDF. A generic invertible linear source change makes
both outputs monic in the required variable after nonzero scalar output
rescaling. These operations retain nonzero constant Jacobian and preserve
singularity of the target image. This is a lawful invocation of the theorem,
not a chart-to-source transfer.
[Primary article](https://bibliotekanauki.pl/articles/1294068.pdf).

The actual nonproper set is `pi(Y\X)`: away from that image the finite
normalizer map is the source map; a point on `D` can be approached from the
dense source open, while its target converges and its source cannot stay
in a compact subset of `X`. Thus in the singleton case the nonproper set
is exactly `Gamma`, and Chau applies. Crucially it applies to **Gamma**,
not to its boundary parametrization `D=A1`. Consequently it gives a valid
singleton exclusion *if Gamma is smooth*. No result inspected here proves
that extra hypothesis. I found no applicable unconditional singleton
exclusion in the primary statements audited; this is not a claim of an
exhaustive literature classification.

## Hidden two-prime premises: exact survivors

| Mechanism | What survives at r=1 / exact lost premise |
|---|---|
| Per-prime coverage | The complete chart, its quotient point, all `q,e,beta`, and `u^q=1/x` survive. Now `V_1=X union D=Y`. |
| Actual overlap | `V_i intersect V_j=X` requires distinct actual primes. For a singleton `intersection_i V_i=Y`, not `X`. Boundary local-ring accounting survives. |
| Common source frame | Avoiding finitely many forbidden slopes works with one prime. The lcm is `q`; all cover/quotient maps survive. The cover has `q/g` boundary components, which are not additional actual primes of `Y`. |
| Normalization intersection | `A=S intersect (L intersect T_1)` survives with the common-cover interpretation. It still gives `A`, not `S`, and does not make the reciprocal integral over literal `R`. |
| Shared coefficient formulas | Full membership rows, common leading factor, top/off-residue inequalities need only one chart. A comparison involving two distinct profiles needs r>=2. |
| First lower row continuation | The beta-free cancellation and its redundancy are per-chart statements; adding a second copy does not strengthen them. No new lower-row calculation is claimed here. |
| Source-degree adapter | The newest independently reviewed adapter already includes singleton q>1: lawful target shears give h,k>=2 and source invariant G>=3. The older continuation's q=1-only degree gate is superseded. |
| Boundary ideal | `I(D)` is nonprincipal even for one prime. At least two ideal generators does not mean at least two prime components. |
| Norm/discriminant ledger | `div Norm(x)=[Gamma_0]-q*f[Gamma]` and `Delta=f*(e-1)[Gamma]` survive. `Gamma_0` can coincide with `Gamma`; neither two divisor terms nor two target names proves two missing primes. |

The uniform reciprocal-integrality contradiction also survives: if admitted
`u` is integral over literal chart `C[A_chart,B_chart]`, then `u^q=1/x`
is integral over normal `S`, impossible at the retained divisor `x=0`.
This retains the whole chart, its boundary and quotient point, and the
retained source endpoint; it does not produce the required integrality.

## Exact hostile control and non-claims

The finite cubic map
`pi_0:A2_(a,t)->A2_(a,b), (a,t) |-> (a,t^3+a*t)`
has one smooth ramification prime `D_0=(a+3t^2=0) ~= A1`, with `e=2`,
`f=1`, and degree `mu=3=e*f+1`. Its boundary image is the cusp
`4a^3+27b^2=0`, parametrized by `(-3t^2,-2t^3)`.
Thus even `f=1`, a smooth ambient finite normalizer, and a smooth singleton
ramification prime do not supply Chau's smooth-image hypothesis.

It also has trivial source-field automorphism group: `T^3+a*T-b` defines
a degree-three extension (the rational function in `t` has degree three),
and its discriminant `-4a^3-27b^2` is not a square. Its normal closure has
group `S3`, whose point stabilizer is self-normalizing. Therefore the new
field restriction and the numerical restrictions remain compatible in this
non-Keller control.

The exact missing source hypothesis is visible globally:
`A2\D_0=Spec C[a,t,1/(a+3t^2)]` is étale over the target but is **not A2**,
because `a+3t^2` is a nonconstant unit. The full polynomial map has Jacobian
`a+3t^2`, not a nonzero constant. It is not a Keller counterexample and is
not substituted for the assigned source. Its polynomial/discriminant/cusp
identities are reproduced by `verify_control.py`; the exact oracle finished
within the 120-second bound, with output in `control-output.json`.

The capsule's zero-J/full-tail and nonconstant-J finite-prefix controls are
likewise not actual sources. Their common formulas cannot supply source
existence or contradict our singleton theorem. The rank-six divisor ledger
remains only a ledger; no mixed source is assembled from these controls.

## First gap, surviving suffix, and changed next action

The singleton-to-two-prime bridge remains open for a non-Galois extension
with `Aut_K(L)=1` and singular `Gamma`. It is not supplied by chart counts,
Kummer orbit counts, nonprincipal ideals, or existing scalar ledgers.
The strongest verified conditional exclusions here are: singleton plus
smooth target image, or singleton plus nontrivial `Aut_K(L)`, is impossible.

For a concrete monodromy profile, the next exact discriminator is
`N_G(H)=H` together with inertia `e^f 1^(mu-e*f)`, `e>=2`, `mu>ef`.
Reject violations before coefficient work. For profiles that pass, seek a
same-source reason forcing smoothness of `Gamma` or nontrivial field
symmetry; the cubic control specifies why merely smooth boundary, residue
degree one, and pure ramification are insufficient. These are conditional
tests, not a promise that either extra property holds universally.

All reviewed single-chart source-degree, membership, endpoint, and literal
reciprocal consumers remain available without r>=2. The field-normalizer
filter transfers across all q,e,beta profiles and to any consumer with a
specified actual monodromy action. It does not transfer from `Gal(E/L)` of
the auxiliary Kummer cover to `Aut_K(L)` of the original source extension.

There is also an immediate source-derived prime-count adapter: an actual
missing prime with `e_i=1` must coexist with a different ramified missing
prime. Thus that profile implies `r>=2`. In particular the residual actual
`q=2,e=1` chart belongs to the conditional multi-prime branch, if admitted.
This uses the reviewed ramification-existence theorem, not a fabricated
second chart. It does not restrict the second prime's q or beta, and does
not make the abstract q=2 chart an actual source.

Exact evidence paths/hashes and the reproducible new-file patch digest are
in `freeze.json`; the lead's concurrent branch-logic files are preserved as
separate evidence and are not worker-authored artifacts. No shared state,
commits, pushes, or other workers' files
were changed. No independent review or controller promotion is claimed.
