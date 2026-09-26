# Conductor-corrected residue branching on the actual source boundary

AUTHOR NARROWING; independent Luna review required. 26 September 2026.
Consumer: `B0_NEW_GLOBAL_INPUT`. No mathematical status is promoted.

## Exact claim and source

Let `F=(P,Q):A²→A²` be one polynomial pair with `J(P,Q)=κ≠0`.
Resolve its rational extension to obtain a smooth compactification `S`
of this same source, with SNC boundary `B=S\A²`, and a morphism
`Fbar:S→P²`. Put `ω=dx∧dy`, `Ω=dP∧dQ` on source and target,
respectively; thus `Fbar*Ω=κω`. Write `div(ω)=Σ_C k_C C` over
the complete actual boundary. These `k_C` are volume coefficients,
not log discrepancies (the corresponding log coefficients are `k_C+1`).

Take an actual missing boundary component `E≅P¹` mapping nonconstantly
onto the projective closure `D` of a finite nonproper curve. The induced
map `φ:E→Dtilde` to its normalization has degree `f`. Its normal
ramification index is `e=ord_E(Fbar*D)`. They are different quantities.
At a generic smooth finite point of `D`, the Jacobian identity gives
`k_E=e−1`. All other boundary components, including contracted ones,
remain in `B` and in the formulas below.

At `p∈E`, let `q=φ(p)` and choose a local reduced equation `g` of
`D` at its target point. Write `s=0` for `E` and use a parameter `t`
on `E`. Define

    a_p = ord_p ((Fbar*g / s^e)|E) ≥ 0,
    w_p = Σ_(C≠E) k_C (C·E)_p,
    b_p = ramification index of φ at p,
    ν_q = Res_D(Ω/g), pulled to Dtilde near q.

The first expression includes every residual pullback component through
`p`, whether it is another boundary divisor or a curve meeting the affine
source. The local equation of `D` includes all its analytic branches;
it is not replaced by a selected smooth branch equation at a singularity.
At an SNC point there is at most one other boundary component, so
`w_p` is its `k_C`, or zero when there is none.

Then the exact local identity is

    b_p − 1 + a_p = w_p − b_p ord_q(ν_q).              (1)

At a finite target point, let `c_q=−ord_q(ν_q)`. Equivalently this
defines the plane-curve conductor exponent on that analytic branch.
It is nonnegative, vanishes at smooth points, and includes contributions
from other local branches at a singular point. Thus

    b_p − 1 + a_p = w_p + b_p c_q.                    (2)

This statement concerns ramification of `E→Dtilde`, not the ramification
of `z` on a normalized factor of `Q^r−β^rP^s`. No identification with
the archived B0 `R_fin` is made.

## Proof and finite/infinite accounting

Write `Fbar*g=s^e A` and `ω=s^(e−1)B ds∧dt` locally.
Restriction of `A` to `E` is nonzero as a function, of order `a_p`.
Restriction of `B` has order `w_p`; its only zeros or poles on this
chart arise from the actual incident boundary components.
At the generic smooth point of `D`, pulling back the logarithmic
two-form gives the residue identity

    e φ*ν = κ (B|E)/(A|E) dt.                         (3)

This follows directly by writing the target form as `(dg/g)∧ν`
up to a term with zero residue. Both sides are rational differentials
on `E` in the chosen local trivialization, so the equality extends to
singular target points and attachments. Pulling back a differential of
order `m` through `τ=t^b·unit` gives order `bm+b−1` in characteristic
zero. Taking orders in (3) proves (1). At finite points `Ω` is a unit
two-form, giving (2). No assumption that `a_p=0` is used.

At target infinity, retain (1) with the actual meromorphic `Ω`.
Its pole along the target line at infinity contributes to `ord_q ν`.
Replacing that order by the finite conductor term is invalid. In
particular, infinite exceptional strata cannot be omitted from an RH sum.

For all `p` above finite target points, define `R_E,fin=Σ(b_p−1)`,
`A_E,fin=Σ a_p`, `W_E,fin=Σ w_p`, and sum `c_q` over every branch
of every finite singularity of `D`. The complete finite budget is

    R_E,fin + A_E,fin = W_E,fin + f Σ_(q finite) c_q.  (4)

Here `Σ_(p over q)b_p=f`, so the residue degree appears explicitly.
Signs of the individual `w_p` are retained. This formula alone does not
bound `f`, because neither the marked discrepancy budget nor the conductor
term has a uniform upper bound from the supplied source data.

## Source-marked consequences

At a smooth finite target point, `b_p−1+a_p=w_p`. Consequently:

* If no other boundary component meets `E` at `p`, then `b_p=1`
  and `a_p=0`. Residue branching and residual pullback intersections
  are both excluded at such a point.
* If `E` meets a boundary component `C`, then `k_C≥0` and
  `b_p≤k_C+1`. A negative `k_C` forces the image to a target
  singularity or infinity.
* If `C` is contracted to that smooth point of `D`, then
  `a_p≥ord_C(Fbar*D)≥1`, hence `b_p≤k_C`.
* If `C` also dominates the same `D`, then `a_p≥e_C`, whereas
  `k_C=e_C−1`; this contradicts (2). Two such components therefore
  cannot meet above a smooth finite point of `D`.

These are local restrictions on the complete marked source resolution.
They do not exclude attachments at singular target points, infinity,
or attachments to a component mapping onto a different target curve.

## Exact controls and the two failed scalar variants

First variant: infer `f≤e` or bound residual branching by `e` alone.
For every integer `f≥2`, use the single birational source chart

    x=s^(-1)t^(-f−1),  y=s²t^(2f+1),
    P=x^(2f+1)y^(f+1)=s,
    Q=x^(-2f)y^(-f)=t^f.

Its monomial exponent determinant is one, `dx∧dy=t^(f−1)ds∧dt`,
and `J_(x,y)(P,Q)=f`. The rays `(-1,2)` and `(-f−1,2f+1)`
are adjacent unimodular rays in a toric compactification of the same
`A²`; both are boundary rays over infinity. Thus `E:s=0` has normal
index one and residue degree `f`; its attachment `t=0` has coefficient
`f−1` and pays exactly the residual branch order `f−1`.
`P` is polynomial, but `Q` is rational. This is a control against the
local discrepancy inference, not an actual polynomial Keller example.

Repair attempt: allow attachments, but require all finite branching to
occur at them. The following exact control defeats that repair:

    P=t⁴+st,
    Q=t⁶+(3/2)st³+(3/8)s²,
    J_(s,t)(P,Q)=−(3/4)s²,
    Q²−P³=s³(t³/8+9s/64).

At `s=0`, the target cusp `V²−U³=0` has normalization parameter
`τ=t²`. At `t=0` the normal index is `e=3`, residue branch index
`b=2`, residual equation order `a=3`, and conductor exponent `c=2`.
The source chart `x=1/s,y=ts⁴` has `dx∧dy=−s²ds∧dt` and
no boundary attachment at this point. In source coordinates,

    P=x¹⁶y⁴+x³y,
    Q=x²⁴y⁶+(3/2)x¹¹y³+3/(8x²),
    J_(x,y)(P,Q)=3/4.

Again exactly one output is polynomial; the other is rational. Formula
(2) reads `1+3=0+2·2`. The conductor correction repairs the failed
attachment-only statement. The coefficient mutation `3/8→1/2` gives
`J=−s(s+t³)`, exposing an extra Jacobian divisor, as required by the
independent differential oracle. The full checks are in `check_exact.py`
and the concise outputs in `certificate.json`.

## Why the complete scalar sum is not new capacity

Summing (1) over the entire projective `E` gives ordinary adjunction
and RH. Indeed, with `g_D` the genus of `Dtilde`,

    Σ w_p = −2−e E²,
    Σ a_p = (Fbar*D−eE)·E = f D²−e E²,
    Σ_q ord_q ν_q = 2g_D−2−D².

The last sum uses local defining equations of `D`: these residues are
local trivializations of the relevant twisted differential, not one
global untwisted differential. Substitution yields precisely
`Σ(b_p−1)=−2−f(2g_D−2)`. Since `E=P¹`, a nonconstant map also
forces `g_D=0`; hence the sum is `2f−2`. No independent positive
capacity inequality appears on forgetting the point markings.

## First gap, non-claims, and next distinct action

The first gap is an actual-polynomial-source bound on the marked
`W_E,fin`, residual intersections `A_E,fin`, and singular/infinite
contributions jointly across all missing divisors. Exact Jacobian and
the local volume divisor do not supply it. Both rational controls fail
global polynomial membership explicitly; they cannot refute an additional
constraint coming from both polynomial outputs.

The surviving conditional suffix is exact: any such marked bound can be
inserted into (4), then combined with RH and the reviewed B0 source
identities only after a same-source adapter to every `T_i` and branch is
proved. No bound on `f`, component `z`-degree, pole orders, intrinsic
excess, contact orders, or the B0 defect `Delta` follows here. The archived
genus/toric bounds are inputs already known, not claimed progress.

Next distinct test: derive from simultaneous polynomial membership a
restriction on the actual finite smooth-target attachments that survive
the four consequences above, while retaining all target singularities and
infinity. Repeating an unmarked RH/adjunction sum will reproduce the
identity just displayed. Strategic outcome: a corrected marked local
budget and a precise global block; the universal B0 consumer remains open.
