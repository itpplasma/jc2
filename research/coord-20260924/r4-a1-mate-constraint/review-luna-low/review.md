# Independent review: quadratic R4 cusp graph and polynomial A1 mate

24 September 2026. Reviewer: fresh Luna Low. Verdict: **PASS-WITH-SCOPE**.

## Frozen inputs

- Base commit: `e39a9f6f4b80f6e6ba16d90effbc9971315e6e80`.
- Candidate patch SHA-256: `31f1725af6b7d727eda325329505466dbd280dc00d43baca63e51c63fa0ce5aa`.
- Proof and checker hashes agree with `freeze.json`.
- This review concerns the frozen generic rational-function statement only.

## Audit

Write `k=C(u)`, `H=t^2+at+b`, `R=H^2-u`, and `D=t(t-1)`. Since
`C[u,t]/(H^2-u) ~= C[t]`, `R` is irreducible in `C(u)[t]`; in
characteristic zero it is separable. The pole assumptions give a reduced
expression `v=N/D` with `deg_t N=11` and `N(0)N(1) != 0`.

The interpolation step is valid. The stated `L` satisfies `L=uH mod R`
and `L^2=u^3 mod R^3`. Differentiating the latter congruence gives
`L' = 0 mod R^2`, since `L` is a unit modulo `R`. Ramification index
three at every geometric root of `R` gives `v'=0 mod R^2`, while the
specified value gives `v-L=0 mod R`. If `w=v-L=Rq`, then `w'=0 mod
R^2` first forces `q=0 mod R`, and writing `w=R^2q_2` forces
`q_2=0 mod R`. Hence `v=L mod R^3`. As `D` is coprime to `R`,
`N=LD mod R^3`; both `N` and the remainder of `LD` have degree at most
11, below `deg R^3=12`, so they agree exactly. There is no free
correction term. Replacing the cusp value by `-uH` replaces `v` by
`-v` and leaves the critical divisor unchanged.

I independently replayed the polynomial identities in Sage over the
fraction field `Q(a,b,u)`, rather than using the submitted SymPy checker.
The cusp-value congruence, order-three cusp relation, derivative
factorization, `a=-1` factorization, value of `F(1/2)`, and exceptional
divisibility all hold exactly. The derivative numerator is
`-3 R^2 S/(8u)` with the displayed `S` and `F`.

The exceptional cases are correctly separated. At `a=-1`, `S` has
degree at most three. If `a != -1` and `12a+24b+11=0`, then `2t-1`
divides the quartic `S`, leaving a cubic factor. Neither case can have
the required irreducible degree-four residual critical point. In the
remaining cases, `S=0` is parametrized by `u=U(t)=-F(t)/(2t-1)`.
Here `F(1/2) != 0` and the leading coefficient `9(a+1) != 0`, so `U`
has exactly a simple pole at `t=1/2` and a pole of order three at
infinity. Its degree is four.

Residue degree one for the residual prime's map to its affine image says
that its image coordinates generate the same function field `C(t)`.
Thus its projective normalization is this `P1_t`. Both poles of `U`
must be omitted in the affine image normalization because `u` is regular
there. An affine normalization isomorphic to `A1` has projective
completion with only one boundary point, and every regular coordinate
function has poles supported there. The two distinct poles contradict
that condition. This completes the claimed family exclusion.

## Scope and source applicability

The argument is an exact exclusion for the stated constant monic
quadratic cusp graph, pole partition `(1,1,9)`, and residue-one
polynomial-`A1` residual-image contract. It strengthens the reviewed
generic mate control by adding the `A1` normalization condition and
showing that this entire quadratic-graph family cannot satisfy it.

The actual five-horizontal R4 adapter supplies three marked poles,
two degree-four critical points with indices three and two, and the
residue-one polynomial residual image. It does not imply the pole
partition `(1,1,9)` or that the cusp curve is `u=(t^2+at+b)^2` for
constants `a,b`. The six-passport incidence reduction likewise does
not provide those extra hypotheses. Therefore this result excludes no
actual R4 passport by itself and proves no source-admission theorem;
R4 and JC2 remain open.

No fatal gap was found within the frozen claim. The cited generic mate
and six-passport controls are consistent with this scope.
