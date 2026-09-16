# R12-06.3 — Central pencil, correct Euler accounting, and remaining geometry

2026-09-16. **AUTHOR PROOF / independent review pending.**
Use notation and external foundations from notes 01-02. This note supplies
additional exact consequences and audits why they do not yet construct a
retained sheet. The terminal theorem remains open.

## 1. Generic central-pencil irreducibility does follow from Keller

Translate a proper target value to `a=0`. The finite set
`E=Phi^(-1)(0)` consists of `mu` transverse common zeros of `P,Q`.
Blow up these points in the affine source and put

    X=Bl_E(A2),    f:X -> P1,    f=[P:Q].

There are no remaining affine base points: near any point of `E`, the two
polynomials are local coordinates. Every exceptional curve over `E` is
mapped isomorphically onto `P1`, and is therefore a section of `f`.

**Theorem 1 (generic irreducibility).** The generic member of the central
pencil of inverse images of lines through `a` is irreducible.

**Proof.** Take a smooth projective completion of `X` and resolve the
indeterminacies of `f` at the boundary, obtaining a proper morphism
`bar f:bar X -> P1`. The exceptional sections over the affine base points
are unaffected. Stein factorization writes `bar f=pi o g`, where the fibres
of `g:bar X -> B` are connected and `pi:B -> P1` is a finite morphism of
normal projective curves. Restrict to any exceptional section `F=P1`.
The composite `F -> B -> P1` has degree one. Both maps of curves are
nonconstant and their degrees multiply; hence `deg pi=1`. Thus `B=P1`
and the fibres of `bar f` are connected. In characteristic zero, generic
smoothness makes every fibre over a nonempty open subset of the complex base
smooth. Each of these connected smooth projective curves is irreducible.
Its nonempty affine part is irreducible. QED.

This argument uses general complex fibres and the degree-one Stein factor;
it does not assume that field-generic connectedness alone is geometric
connectedness.

This closes the noncompositeness/irreducibility qualifier in Fable 18
Theorem 2d.2 for a central pencil through a proper target value. It does NOT
assert irreducibility of every special member or genus zero of the generic
member.

## 2. Correct global accounting: use disjoint strata

Choose a finite set `Z subset S` containing component intersections,
singularities and every jump of the finite fibre cardinality. Write
`Gamma^o=Gamma minus Z` and let `lambda_Gamma` be the constant value of
`delta=mu-n` there. Empty strata contribute zero. Constructibility of fibre
cardinality provides such a finite stratification.

**Theorem 2 (global loss identity).**

    mu-1 = integral_S delta dchi
         = sum_Gamma lambda_Gamma*chi(Gamma^o)
           + sum_{z in Z} delta(z).                              (1)

Equivalently,

    mu-1 = sum_Gamma lambda_Gamma*chi(Gamma)
           + sum_{z in Z} (delta(z)-sum_{Gamma containing z}lambda_Gamma).
                                                                    (2)

**Proof.** The complement of `S` carries a degree-`mu` finite etale cover.
Over a suitable finite stratification of `S`, the source has constant finite
fibre cardinality and Euler characteristic equals its Euler integral. Hence

    1=chi(A2_source)=mu*chi(A2_target minus S)+integral_S n dchi
                   =mu-integral_S delta dchi.

Expanding on the disjoint strata proves (1). Since
`chi(Gamma^o)=chi(Gamma)-#(Z intersect Gamma)`, (2) follows. QED.

**Correction to Fable 18 Section 2b.** Its formula summing separate full
components and per-component drops omitted the overlap correction when
components intersect. Without a disjointness theorem that argument does not
prove its displayed formula. Equation (2) is the repaired version. Its point
correction is not automatically nonnegative: a common exceptional point
must be counted once, not once per incident component.

Exact additivity control: for the open immersion `(C*)^2 -> A2`, the
nonproperness set is the two coordinate axes, `mu=1`, and `delta=1` there.
The general identity with `mu-chi(source)` on the left gives `1`.
Summing the two full axis contributions gives `2`; subtracting the common
origin contribution once gives `1`. This is a counterexample to the
additivity STEP, not an example in the plane Keller-selfmap class.

## 3. The exact pencil identity, including atypical directions

For each line `L_c` through `a`, put `C_c=Phi^(-1)(L_c)` and let `D(c)` be
its actual loss as in note 02. The fibre of `f:X -> P1` is the strict
transform of `C_c`, isomorphic to `C_c`: blowing up a smooth curve at a
point does not change the curve. The exceptional curves are sections, not
additional fibre components. Thus

    chi(X)=1+mu=integral_{P1} chi(C_c) dchi.                       (3)

Since `chi(C_c)=mu-D(c)`,

    integral_{P1} D(c) dchi=mu-1.                                (4)

There is also a direct verification: each point of `S` is on exactly one
line through `a notin S`. Euler pushforward of `delta` under radial
projection gives `D(c)`, so (4) is exactly (1).

Let `D0` be the generic loss and let `B` be the finite set of
EULER-EXCEPTIONAL directions, those with `D(c)!=D0`. These may be fewer than
the topologically atypical directions. Then

    sum_{c in B} (D0-D(c))=2D0-(mu-1).                           (5)

For a generic transverse line, `D0=sum deg(Gamma)*lambda_Gamma`.
No equality between generic multiplicity counts and special distinct-point
counts has been used in (3)-(5).

## 4. Additional sufficient conditions and necessary bounds

**Theorem 3 (generic equality is also decisive).** If one central pencil
through a proper target value has `D0<=mu`, then `Phi` is a polynomial
automorphism. Equivalently, a nonnegative generic Euler characteristic of
that central pencil suffices.

**Proof.** For `D0<mu`, a general member has positive characteristic and note
02 Theorem 5 applies. For `D0=mu`, the generic characteristic is zero.
Equation (3) becomes a finite sum of special fibre characteristics equal
to `mu+1>0`. Some special fibre has positive characteristic, again supplying
an `A1` component and an automorphism. QED.

**Theorem 4 (exceptional-direction budget).** For a hypothetical Keller
nonautomorphism set `A=D0-mu`, and let `r=#B`. Then

    A>=1,    r>=3,    (r-2)*A>=mu+1.                             (6)

In particular, a central pencil with at most TWO Euler-exceptional directions
already forces automorphy.

**Proof.** Every fibre has nonpositive characteristic, by note 02 Theorem 3.
Theorem 3 above gives `A>=1`. Equations (3) and (5) give

    mu+1=(r-2)*A + sum_{c in B} chi(C_c) <= (r-2)*A.

Since the left side is positive, this proves all assertions. QED.

**Corollary 5 (parallel pencil).** If some nonzero linear target coordinate
`ell` gives a polynomial `ell o Phi` with at most ONE Euler-exceptional
value, then `Phi` is an automorphism. In the hypothetical nonautomorphism
case, writing `-A_parallel` for the generic fibre characteristic and `r`
for the number of Euler-exceptional values gives

    A_parallel>=1,    r>=2,    (r-1)*A_parallel>=1.

**Proof.** Every fibre is a smooth inverse image of a target line. If the
map is not an automorphism, every fibre characteristic is nonpositive.
Euler integration over `A1` gives
`1=(r-1)*A_parallel+sum chi(special fibres)`. If the generic characteristic
were zero or positive, the same positive-characteristic argument would
force an automorphism. The assertions follow. QED.

Chau [C1], Theorem 2, uses a related parallel-pencil criterion together with
a special form of all component parametrizations. It does not construct
such a direction for an arbitrary Keller map. Our statements explicitly
retain that existence problem.

## 5. Why the scalar data do not finish the existence proof

Euler characteristic is not a positive measure. The following exact integer
pattern satisfies all the preceding scalar central-pencil constraints:

    mu=3,   D0=5,   four exceptional directions each with D(c)=3.

Every line in this pattern has `D(c)>=mu`, while

    integral D dchi=(2-4)*5+4*3=2=mu-1,
    integral chi(C_c) dchi=(2-4)*(-2)+4*0=4=mu+1.

It also saturates (6): `(4-2)*(5-3)=4`. This is a numerical control ONLY.
No Keller map or realization by actual nonproperness geometry is claimed.
It proves that these identities and inequalities alone cannot establish
`D(c)<mu` or a common retained sheet. Even scalar genus/puncture data fit:
generic `g=0,r_boundary=4` gives characteristic `-2`, and special
`g=0,r_boundary=2` gives characteristic zero. Further global realizability
constraints must be proved, not silently inserted.

## 6. Route-by-route result and the precise remaining construction

| Route requested | Exact output of this run | First remaining obstruction |
|---|---|---|
| Polynomial-map nonproperness structure | Note 01 Theorem 3: every component meets every affine line. | Avoidance cannot be produced with `S` nonempty. |
| Etale covering and monodromy | Note 02 Theorem 4: a common retained sheet is equivalent to a proper component. | Construct the SAME finite-return sheet at every puncture. |
| Intersection theory at infinity | Note 01 Proposition 5: finite/infinite counts are `k` and `d-k`, with `k>=1`. | Degree cancellation does not make `k=0` on a nonlinear component. |
| Dicritical and branch accounting | Note 02 Theorem 6: weighted missing punctures give the exact source loss. | The branch data do not yet force a component with zero finite-image loss. |
| Tangent directions | Note 01 Proposition 6: polynomial-curve infinity tangent is `L_infinity`. | Finite tangencies may lower distinct intersections but carry actual losses. |
| Fundamental groups | Peripheral generators plus finite return prove the consumer; a fixed permutation sheet alone is insufficient. | Source simple connectivity does not imply simple connectivity after removing `Phi^(-1)(S)`. |
| Incidence of lines through a regular value | Every incidence fibre on each nonlinear polynomial component is nonempty. | Need sheet information, not incidence dimension counting. |
| Weak line/pencil replacement | Common retained sheet; strict total loss; generic nonnegative characteristic; at most two central exceptional directions. | No universal existence theorem for any of these certificates is proved. |

The central-pencil generic irreducibility theorem is a completed structural
repair. The corrected overlapping-component identity is another completed
repair. Neither changes H9/H10 or proves the required universal certificate.

The next load-bearing obligation is exactly:

> For every plane Keller map, produce a proper target value and a line with
> a common retained sheet (or prove one of the sufficient low-loss/pencil
> bounds above from additional Keller-specific geometry).

This is an explicit OPEN producer, not an axiom available to the final
inverse theorem. The numeric control rules out closing it from the recorded
scalar formulas alone; the no-line theorem rules out repairing it by mere
rationality, unique infinity, or generic incidence. A proof must control
actual sheet retention or add a genuinely stronger global constraint.

## 7. Formalization boundary

The finite-set union bound, intersection-degree identity and Euler algebra
are reusable exact lemmas. The curve/covering theorems must expose the
quoted AMS, Gwozdziewicz, nonproperness structure, compactification and
Stein-factorization foundations at their actual scope. Any Lean interface
for the universal retained-sheet producer remains an explicit hypothesis
until a paper proof is reviewed. No `sorry`-free conditional consumer may be
reported as unrestricted JC2.

Checker: `check_r12_nonproperness_line.py`, with the evidence scope recorded
in its output. Independent mathematical review and the controller promotion
process remain separate from finite regression execution.
