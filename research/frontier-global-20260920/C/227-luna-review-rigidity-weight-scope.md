# Independent audit: torsion/38 rigidity-weight theorem

Date: 2026-09-21

Frozen source: `research/unblock-round-20260920/torsion/38-rigidity-weight-theorem.md`

Frozen commit: `e6fccc7be122b41e371395e83d50115a47366417`

Frozen file SHA-256: `0aa7409ad3cb12df9dcd2130a9719ad5c74df3806450cc821d81da41d5680b85`

## Verdict

VERDICT: REPAIR (the core implication is valid; two scope/wording repairs are
required before using the packet as a general theorem).

REVIEWED SCOPE: §1 Theorem R and its proof, the equality interpretation, the
shear-invariance assertion, and the degree-three arithmetic/examples in §3.
The universal template, enumeration, and nonabelian-to-rigidity claims in §4
are treated only as conditional/unproved consequences, not independently
certified.

FIRST BAD BRIDGE: the sentence in §1 that `L_0 always contains C[p]` because
“translations and shears preserve every configuration” is false for the
packet's stated class of arbitrary homogeneous linear jet conditions. This is
not needed for the algebraic implication once maximal rigidity is literally
defined by `L_0 = C[p]`, but it must not be presented as an automatic fact.

## Theorem R core

Let `w_a=K_a+1` and `h=h_C`. The homogeneous jet conditions imply directly
that every multiple of `h` of degree at most `s-1` lies in `L_0`, including

`h * Poly_(<= s-1-D)` when `D=deg(h) <= s-1`.

If `D <= s-2`, both `h` and `xi*h` lie in this subspace. Under the literal
maximal-rigidity equality `L_0=C[p]`, both are polynomials in `p`, hence
`xi=(xi*h)/h` lies in `C(p)`. For nonconstant `p` of degree `r>=2`,
`[C(xi):C(p)]=r`, a contradiction. Therefore `D>=s-1`.

If `D=s-1`, the same inclusion gives `h in C[p]`, so `h=A(p)` for a
polynomial `A`. This proof is elementary and does not require the blanket
shear-invariance sentence: any configuration satisfying the stated equality
already has `C[p]` contained in `L_0`. The repaired theorem should either
state `L_0=C[p]` as the sole hypothesis or explicitly assume shear invariance
before using “only shear deformations” as an interpretation.

## Exact equality repair: ramification weights

The packet's claim that `h=A(p)` gives “equal jet orders” on each complete
fibre is not correct at ramified points. For a root `c` of `A`, write

`m_c = ord_c(A)` and `e_x = ord_x(p-c)` for each root `x` of `p-c`.

Then

`ord_x(h) = ord_x(A(p)) = e_x * m_c`.

Thus equality forces the support to contain every point of every fibre over a
root of `A`, with *equal normalized weights* `w_x/e_x=m_c`; raw weights are
equal only on an unramified fibre (or when the relevant ramification indices
coincide). The exact replacement is:

“unless the singular points form complete `p`-fibres with jet weights
proportional to the fibre ramification indices, maximal rigidity forces
`D>=s`.”

The degree-three equality example in §3 itself demonstrates the correction:
for `p=xi^3-3xi`,

`p+2=(xi-1)^2(xi+2)`.

The point `xi=1` has weight `2` (ramification index `2`) and `xi=-2` has
weight `1` (index `1`). Their raw jet weights are unequal, while the
normalized multiplicity is one on the same fibre. Hence the displayed
polynomial identity is valid but contradicts the unqualified “equal jet
orders” wording.

## Shear-invariance scope

For arbitrary homogeneous linear conditions on raw jets, adding `A(p)` need
not preserve the conditions. For example, the homogeneous condition
`q'(x_0)=0` at a regular point of `p` is changed by adding `A(p)` with
`A'(p(x_0))p'(x_0) != 0`; the condition `q(x_0)=0` is already changed by a
constant. Actual singularity conditions may be invariant because the target
shear `(p,q) -> (p,q+A(p))` is an automorphism preserving the relevant
singularity configuration, but that invariance must be proved in the chosen
jet coordinates.

Exact repair: replace “`L_0` always contains ...” by either

* the explicit interface hypothesis `C[p]_(<=s-1) subseteq L_0`, verified
  from the actual singularity conditions; or
* the literal definition of maximal rigidity `L_0=C[p]_(<=s-1)`, without
  claiming the inclusion for arbitrary jet systems.

With either formulation, the `h,xi*h` proof above is unchanged.

## Degree-three and template boundary

The numerical checks in §3 are consistent with Theorem R's inequality when
the listed weights are accepted: e.g. cusp plus `A_4` has `D=6`, the two
`A_4` case has `D=8`, and the displayed `(3,4)` equality example has
`D=3=s-1`. The ramified `(3,4)` example must use the corrected normalized
fibre statement above.

Theorem R supplies only a necessary weight inequality. It does not prove
that the listed degree-three configurations are all rigid configurations,
that the “two-critical-point plus single-branch” list is exhaustive, or that
the enumerator's rigidity condition is equivalent to maximal rigidity in the
abstract jet setting. Those are separate geometry/enumeration inputs. The
“finite templates per type” and “nonabelian implies heavy” statements are
therefore conditional at this frozen revision; §4.3 correctly acknowledges
that nonabelian-implies-maximally-rigid remains open.

REPLACEMENT ARGUMENT: the two exact replacements are (i) the explicit
shear-invariance/interface condition above and (ii) `w_x=e_x m_c` in the
equality case. After these repairs, Theorem R is valid at its conditional
scope.

NON-CLAIMS: no universal nonabelian-to-rigidity theorem, no complete
degree-three classification, no source-Euler conclusion, and no JC2/Keller
producer is certified here.

REOPENING CONDITION: re-audit if the actual source jet conditions are supplied
without a proof of target-shear invariance, or if §4 promotes the numerical
degree-three list to an exhaustive theorem without a separate rigidity and
position argument.
