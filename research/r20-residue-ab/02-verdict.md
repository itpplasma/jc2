# Verdict: a relation, not a contradiction — and what would close it

17 September 2026. Status: **OPEN**. First unsupported step, named exactly:
*`Delta != 0` is not derived from the coupled native P,Q system (the
`E=-kappa*t^(...)z^(...)` forcing equation of
`03-unequal-slope-boundary-and-handoff.md` eq (2), equivalently the `L_j`
recursion of `research/r17-rns-terminal-solver-20260917/10-generating-function-recurrence.md`);
only `P` alone was used, so both `Delta=0` and `Delta!=0` are exhibited as
consistent with `P` in isolation.*

## 1. What is forced

By `00-branch-expansion.md` and `01-coefficient-formula.md` (scope: `alpha`
a simple root of `C`, `p_1(alpha)!=0`, smallest step `M=B0-A0=1`, `r=2`):

    Res_gamma(x dy) = -B*Delta / (2*C'(alpha)^3),
    Delta := p_1(alpha)*C''(alpha) - p_1'(alpha)*C'(alpha).

By checkpoint-13 eq (1)/(2) (`dR=Q dP+kappa x dy` exact ⟹ `Res_gamma(x dy)=0`
on every branch of every fibre of a genuine polynomial Keller pair, for
*every* legal polynomial `Q`, provided one exists with `kappa!=0`), a Keller
pair realizing this A<B face **forces**

    Delta = p_1(alpha)*C''(alpha) - p_1'(alpha)*C'(alpha) = 0.        (R)

`C'(alpha)!=0` is already assumed (simple root), so (R) is a well-posed,
nontrivial scalar equation in the four numbers `p_1(alpha), p_1'(alpha),
C'(alpha), C''(alpha)` — i.e. in the edge `C(z)` and the single native row
`p_1(z)` of `P`, evaluated at the face root `alpha`.

## 2. Not a contradiction: (R) is satisfiable

`check_residue_ab.py` exhibits, symbolically, the one-parameter family

    p_1(z) = lambda * C'(z)   (lambda in C, any),

for which `p_1(alpha)=lambda*c1, p_1'(alpha)=lambda*C''(alpha)=lambda*2*c2`,
so `Delta = lambda*c1*2*c2 - lambda*2*c2*c1 = 0` **identically**, for *every*
`C` and *every* `lambda`. Nothing in the RNS rectangle hypotheses, the wedge
membership of `U`, or the polynomiality of `P` rules this family out: `p_1`
is one native row of `U`, free up to the rectangle/support constraints, and
`p_1=lambda*C'` is an admissible choice of that row for a generic edge `C`.
So (R) is not vacuous-to-refute: there exist `P` (taken alone) realizing it
exactly. This is the precise sense in which the A<B mechanism, at this scope,
is **not** the slope-one-style automatic contradiction: unlike `A=B`, where
`X(0)=alpha!=0` is forced nonzero by the mixed-face hypothesis with no
freedom left, here the analogous quantity `Delta` depends on data (`p_1`)
that is otherwise unconstrained by anything proved so far.

## 3. Not vacuous either: (R) fails generically

The same checker draws five independent random complex quadruples
`(c1,c2,q0,q1)` and confirms `Delta=q0*2*c2-q1*c1` is bounded away from `0`
in every case (no numerical near-vanishing). So (R) is a genuine
codimension-one condition on the native data: most choices of `p_1` (relative
to a fixed edge `C`) violate it. This rules out the third possibility named
in the task ("nothing follows") — (R) has real content.

## 4. Verdict

Given only `P`'s own native rows (edge `C`, first row `p_1`), the exact
differential argument in the A<B, `r=2`, `M=1` sector produces exactly
**case (b): a nontrivial relation among native coefficients** —

    p_1(alpha) C''(alpha) = p_1'(alpha) C'(alpha),

not a contradiction (Section 2 exhibits survivors of the relation taken in
isolation) and not vacuous (Section 3 shows the relation is not automatic).
This sharpens, without yet closing, the boundary recorded as OPEN in
`research/r17/slope-one-support-wedge/03-unequal-slope-boundary-and-handoff.md`
Sec 3-4 and in `research/r17-rns-terminal-solver-20260917/10-generating-function-recurrence.md`
Sec 6: it identifies the *exact* first scalar target (Delta, not merely "a
later coefficient") and proves it depends on exactly one native row below the
edge, at the smallest step.

## 5. What additional input would close it

Section 2's survivor family treats `p_1(z)` as free data belonging to `P`
alone. It is **not** free once `P` is required to be one half of an actual
Keller pair `(P,Q)` with `kappa!=0`: the forcing equation

    E = -kappa * t^(K+A-B) * z^(m+n-1)             (03-... eq (2))

couples the rows of `P` to the rows of `Q` order by order (exactly the `L_j`
recursion of `research/r17-rns-terminal-solver-20260917/10-generating-function-recurrence.md`
Sec 2, there worked out for the slope-one chart; the same mechanism exists in
the general `(A0,B0)` chart via the cofactor algebra of
`03-unequal-slope-boundary-and-handoff.md` Sec 2 eq (5)). That coupled system
constrains `p_1(z)` (and `q_1(z)`, the first row of `V`) jointly, well beyond
"`p_1` is any polynomial in the wedge." **The missing step is: derive, from
that coupled native system together with `kappa!=0`, either (i) that `Delta`
is forced nonzero for every admissible `p_1` compatible with *some* Keller
partner `Q` (closing this into a contradiction, defeating the whole A<B,
r=2, M=1 sub-sector), or (ii) an independent proof that a genuine `Delta=0`
survivor can be extended to a full native solution (producing, for the first
time, an explicit non-slope-one candidate deserving direct falsification).**
Neither direction is established here. This is the first gap; everything
above it (Sections 1-4) is proved at the stated scope.

## 6. Where this does and does not generalize

- To `M>=2` or `r>=3`: the dependency theorem (00-branch-expansion.md Sec 4)
  already names the exact relation as a function of `p_1,...,p_M`'s jets
  through the corresponding recursion (01-coefficient-formula.md Sec 3); only
  the closed polynomial expression for `Delta` is unrolled here for `M=1`.
- To multiple/ramified `alpha`: not attempted (00-branch-expansion.md Sec 5).
- The mandatory controls hold as required and do not blur this boundary:
  the `A=B` specialization independently reproduces `Res=-B*X(0)!=0`
  (`check_residue_ab.py`); the identity map `P=x,Q=y` is consistent with the
  base `dR=Q dP+kappa x dy` identity; and the standing rational control
  `C=x(1+xy), Z=y/(1+xy), P=C^r, Q=C^s+Z/(r C^(r-1))` has `J(P,Q)=1` exactly
  but `Q` has a genuine pole at `x=0` (`den(Q)` vanishes there), so `Q(0,y)`
  cannot be formed and the `R`-formula (hence the zero-residue conclusion)
  simply does not apply to it — polynomiality of `Q` is used at exactly that
  one step (forming `R` via note 02 eq (1), which needs `Q(0,v)` as a
  polynomial in `v`), nowhere else in this argument.

OPEN.
