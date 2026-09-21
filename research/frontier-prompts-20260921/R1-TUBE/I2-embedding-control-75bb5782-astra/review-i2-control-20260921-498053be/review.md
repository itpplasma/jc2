# Independent audit: I2 embedding control

## Frozen candidate and reviewed scope

Candidate source: `main@498053be483ba092d7323bfa2f4f4d0d2a9117ce`, with the
author packet still untracked in the shared checkout.  The reviewed files
were frozen by their worktree SHA-256 values:

| file | SHA-256 |
|---|---|
| `proof.md` | `f2737b328a7c31ec01b6305a268e5f9fcbec91e212fca7a7a77c7557ba893ff0` |
| `check_i2_embedding.py` | `811acc9aaf982805dbebf2aa47f3c3fa01ebec4d5d5883ef2ba740480e8265f1` |
| `execution.md` | `cb6cf207e72b30d2e406612ff24974024839a8d9678e5136801d78e7f01f057d` |

The four cited dependency files have the exact blob IDs recorded in the
author packet.  The review checks the graph-complement carrier, the open
plane and missing line, the canonical/exact-form calculation, irreducibility
of the displayed curve, its actual boundary/contact and projection data, and
the literal source-coordinate orders.  It also checks the distinction from
an actual Keller normalization.  It does not review or promote H_A, R1, or
JC2.

## Verdict

VERDICT: REPAIR

REVIEWED SCOPE: The displayed equations give a valid same-carrier negative
control against the implication that smoothness of `Y`, `X=A^2`,
`M=A^1`, `K_Y=2M`, an exact extension of `dx wedge dy`, the retained
coordinate-order condition, and the displayed boundary contact data alone
force a contradiction.  The auxiliary map `(y,W)` is finite but is not a
Keller map; the control is therefore hostile/non-Keller, as advertised.

FIRST BAD BRIDGE: The packet calls the construction a concrete “one
multiplicity-three branch” and an “I=2” retained-cover realization.  Its
actual local equation instead has four distinct smooth branches at
`(u,w)=(0,0)`, each with `ord(u)=3`, plus one smooth order-three projection
branch at each of `w=10,11`.  Thus the analytic-branch quantity
`I=sum_beta(mult(beta)-1)` used by the cited source ledger is zero for this
curve, not two.  The four-branch order-three point is a contact/ramification
control, not the one unibranch multiplicity-three source profile.

REPLACEMENT ARGUMENT: Rename and narrow the positive conclusion to an
“order-three four-branch boundary-contact control” (or explicitly say it
tests only the carrier/contact premises, not the analytic `I=2` equality
profile).  Remove the claim that it realizes the one-multiplicity-three
branch subcase.  With that wording repair, the same equations and the
following verified facts establish the intended hostile control.

## Independent algebraic reconstruction

The second chart calculation is exact:

\[
 x=u^{-1},\qquad y=u^4w-u^2,
 \qquad W=x^4y+x^2=w.
\]

For `S=P^1_x times P^1_z`, the graph `D:z=x^2` has class `(2,1)`, hence is
ample.  Its complement is affine (use the `O(2,1)` projective embedding and
the section cutting out `D`).  Removing the fibre `x=infinity` after its
intersection point with `D` leaves an affine line `M`; the remaining chart
is `A^1_x times (P^1_z minus {x^2})`, identified with `A^2_(x,y)`.  Thus
`X=A^2` is the literal open subset and `M=A^1`, not an abstract birational
replacement.

The transition gives

\[
 dx\wedge dy=-u^2du\wedge dw,
 \qquad -y\,dx=(u^2w-1)du,
\]

so `dx wedge dy` extends to a regular exact two-form on `Y` with zero divisor
`2M`.  Equivalently `K_Y=2[M]`; the class calculation from
`K_{P^1 times P^1}` and `[D]=(2,1)` gives the same result.

For

\[
G=u^5+(w-20)(u^4-w^3u^3+w^{12}(w-10)(w-11)),
\]

the prime `w-20` divides every nonleading coefficient and divides the
constant coefficient exactly once.  Eisenstein over `C[w]`, followed by
Gauss, proves `G` irreducible over `C[u,w]`.  Since `G(0,w)` is nonzero,
localization at `u` preserves irreducibility.  The strict transform
`H=x^5G(x^{-1},x^4y+x^2)` is polynomial, has `H|_{x=0}=1`, and is therefore
irreducible in `C[x,y]` under the Laurent chart isomorphism.

The exact boundary divisor is

\[
 G(0,w)=w^{12}(w-20)(w-10)(w-11).
\]

At `w=0`, the substitution `u=w^3v` gives the residual
`-20(v^4-v^3+110)`.  Its gcd with its derivative is one, so four distinct
nonzero branches satisfy `u=w^3v_j(w)`.  Since `G(u,0)=u^4(u-20)`, these
are exactly the four local branches at `(0,0)`; the fifth point `u=20` is
retained and smooth.  At `a=10,11`,

\[
G(u,a)=u^3\{u^2+(a-20)(u-a^3)\},
\]

the quadratic has two distinct nonzero roots, while `G_w(0,a) != 0` and
the first two `u` derivatives vanish with the third nonzero.  Hence the
missing branch is smooth with local parameter `u` and
`w-a=unit*u^3+...`; the two other points are retained and unramified.
The monic degree-five equation makes the `w` projection finite of generic
degree five.  The exact missing contact lengths are `3,3,3,3,1,1`, total
`14`.

An independent Groebner calculation gives `w^13` and a basis element whose
specialization at `w=0` is a nonzero multiple of `u^3`; hence the only
singular point of the affine closure is `(0,0)`.  This is stronger than
merely checking that `w=0` is necessary.

Along the order-three branches, `x` has pole order `3` and `y` has zero
order `6`; along either simple missing branch, the corresponding orders are
`1` and `2`.  The common boundary values are `x=infinity` and `y=0`, exactly
the literal coordinate compatibility condition for this carrier.

## Separation from an actual Keller/source action

The natural global auxiliary map is `Pi=(y,W)`.  Its generic fibre is finite
(in the plane chart it satisfies `y x^4+x^2-W=0`, and the boundary fibre is
the single `M` point when `y=0`), and the projective graph has no finite image
over `D`, so it is finite.  Its Jacobian is

\[
 \det D(y,W)=-2x(2x^2y+1),
\]

which vanishes at `(x,y)=(1,-1/2)` and on an affine critical divisor.  In
the `(u,w)` chart its normal Jacobian has order one, so its normal index is
`2`, not the comparison value `e=3`; it does not pull back the displayed
volume form.  This map cannot be the original Keller pair.

The packet supplies no other pair `(P,Q)` of global functions on `Y` with
`dP wedge dQ=constant*dx wedge dy`, no finite normalization carrying the
original field extension, no complete target divisor or source sheet action,
and no target-infinity marking/cap data.  The auxiliary `w` is a curve
projection, not an asserted target coordinate.  These are precisely the
missing actual-source hypotheses; they are not silently inferred from the
same carrier or from the finite permutation/contact record.

## Independent execution

I ran the author checker at Python 3.14.6 / SymPy 1.14.0:

```text
{"checks": 37, "mutation_rejections": 4, "python": "3.14.6", "status": "PASS-EXACT-CONTROL", "sympy": "1.14.0"}
```

I also ran the independent oracle in this review directory:

```text
{"checks": 32, "mutation_controls": 4, "python": "3.14.6", "status": "PASS-INDEPENDENT-ALGEBRAIC-CONTROL", "sympy": "1.14.0"}
```

The independent oracle checks the chart and strict transform, coefficientwise
Eisenstein data, the boundary divisor, both local expansions, full singular
locus elimination, source-coordinate orders, the auxiliary-map Jacobian and
normal index, and four deliberate mutations.  It is an algebraic oracle,
not a proof of affineness, finiteness, or a global source theorem; those
geometric points are reconstructed above and remain within the explicit
non-Keller scope.

## Conditional suffix and reopening condition

CONDITIONAL SUFFIX THAT SURVIVES: After the terminology repair, the packet
validly shows that the carrier/form/order/contact premises do not by
themselves exclude this embedded curve.  It can be used as a hostile control
against any proposed H_A argument that omits the simultaneous original
`(P,Q)` and source-action data.

UNNECESSARY DEPENDENCIES: The source-index equality and slack-one theorem are
not needed to verify the displayed carrier or curve.  They are useful only
for motivating the contact budget and must not be treated as proving that
the constructed curve is an actual source pullback.

NON-CLAIMS: No I=2 source realization, no target divisor, no Keller pair, no
source monodromy/action, no infinity/cap compatibility, no R1 exclusion, and
no JC2 counterexample.

REOPENING CONDITION: To claim an actual I=2 source control, construct a curve
with the required analytic multiplicity profile (or state a theorem showing
why the four-branch contact model is the exact source datum being tested) and
then add the same finite Keller normalization, action, and infinity adapter.
