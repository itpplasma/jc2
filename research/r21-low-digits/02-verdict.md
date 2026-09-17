# Verdict: low canonical digits

17 September 2026. **STATUS: OPEN.** No support contradiction and no
strictly decreasing polynomial invariant is produced. Checker:
`check_low_digits.py`, 86/86 PASS, ~22s, `verification.json`.

## What is established (solid, independently checked)

1. **Closed form for `C_0,...,C_{r-1}`** (`00-low-digits.md`), derived from
   the already-INDEPENDENT-PASS all-index formula (2) by an exact index
   count, not an example: for `k<=r-2` only `a_0,...,a_{r-2}` and
   `e_0,...,e_{k+1}` can reach digit `k`; `C_{r-1}` additionally picks up
   `r*pi_0 J(D,e_0)` from the leading `a_r=1`. `beta` and every `e_j`,
   `j>r`, are provably absent from every low digit.
2. **The literal RNS rectangle does not sharpen the low digits beyond the
   total-degree consequence** already available by the note-03 method,
   extended symmetrically from `S` to `R` (`01-support-restrictions.md`
   section 3). A candidate sharper bidegree bound was tried, looked correct
   on a first witness, and was FALSIFIED on a second — reported as caught,
   per the task's own falsifier discipline, not asserted.
3. **Resonant target shear, quotiented**: `Q->Q+c*P^k` (`s-1=rk`) forces
   the explicit low-digit substitution `e_j -> e_j - e_{s-1}*digit_j(R^k)`,
   `j<r`; this is a definite, RNS-legal, computable move, but it re-couples
   the low system to `R` rather than freeing a degree of freedom.
4. **Nonresonant case**: no member of the established legal-move family
   `Q->Q+F(P)` can touch `e_{s-1}` at all, proved by a clean degree count
   (RNS support caps the usable power at `Mmax=floor(s/r)`, whose digit
   support tops out at `r*Mmax<=s-2<s-1`), not merely unproven absence.

## First unsupported step

**Nobody has attempted to solve, or exclude, the low-digit system itself.**
`00-low-digits.md` gives the exact equations `C_0=kappa`, `C_1=0,...,
C_{r-1}=0` in closed form; `01-support-restrictions.md` gives the exact
(total-degree-only) domain of `a_0,...,a_{r-2},e_0,...,e_r` those equations
range over, both in the resonant-gauge-fixed form and the raw form. Whether
this system — a fixed number of polynomial equations in a finite-dimensional
space of bounded-degree bivariate coefficients — has a nontrivial solution,
has a solution only at the excluded boundary, or has none, was not tested
here. That test is the first unsupported step: everything upstream of it
(the equations' exact shape and their exact domain) is checked; the
equations have not themselves been solved, bounded, or shown contradictory.

## Why this is not yet success

Task item 5's bar is explicit: a support contradiction, or a strictly
decreasing polynomial invariant across a legal move. Neither was produced.
- No contradiction: the low system was characterized, not solved.
- No invariant: the resonant substitution of section 4 above changes the
  low digits by a computable amount but no monotone quantity (degree,
  support measure, or otherwise) was shown to strictly decrease under it,
  and the nonresonant case has no available move to measure against at all.

## Explicitly avoided traps (task discipline)

- No additional necessary identity was added as if it were progress: the
  quarantine theorem is a restriction on WHICH equations exist, not a new
  weight-homogeneous identity, and section 2 of `00-low-digits.md` records
  that nothing remains to mine above index `r-1` or below index `0`.
- The carry falsifier and a locally-invented bidegree falsifier were both
  caught and reported, not silently avoided.
- The identity-map and shear-invariance controls guard the basic
  conventions used throughout (`x,y` roles, sign of `J`, exact invariance
  of `J` under the approximate-root shear).
- `r=1` was checked to be a vacuous specialization of the quarantine
  argument (`R=0` identically, no `a_0` exists), not a hidden instance of
  it, per the mandatory "any argument that also works at r=1 is WRONG"
  control.
- No formal or Tschirnhausen change of the approximate root was used as a
  legal RNS descent; the only moves used (`Q->Q+F(P)`) are the ones
  already established elsewhere in the repository as RNS-legal, and their
  support-legality was reverified here, not assumed.

## Handoff

The next actor should attempt to actually solve or obstruct the closed
low-digit system of `00-low-digits.md` against the total-degree-only domain
of `01-support-restrictions.md`, in the resonant-gauge-fixed coordinates of
section 4, at the smallest legal `(r,s,n)` first (`r=2,s=3` or the smallest
nonresonant `r=3,s=5`), before attempting the general case. Whether the
system is even generically overdetermined at these sizes (equation count
vs. free-coefficient count, mirroring the dimension-count style used in
`01-support-restrictions.md` section 2 to catch the false bidegree claim)
was not counted here and is a cheap next step.
