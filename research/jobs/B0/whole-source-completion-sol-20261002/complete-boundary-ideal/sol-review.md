# Independent audit: complete boundary and joint derivation defect

2 October 2026. Sol third independent reconstruction and review.
Verdict: ACCEPT the frozen canonical result's scoped finite-object and no-go claims.
The argument does not produce vanishing and does not prove JC2.
Public capsule: `B0/whole-source-completion-sol-20261002/complete-boundary-ideal`.
Its readable job contract was checked: runnable, OPEN, same consumer
`B0_NEW_GLOBAL_INPUT`.

## Input freeze and independence

Before reading the author, independently reconstructed the denominator
module, exact boundary locus, finiteness of the defect, local leakage,
stability obstruction, and ordinary-conductor failure from the assigned
actual-source definitions. No other candidate was read at that stage.

Initial review-state HEAD:
`a85f42fba21617d29fa86724766b9cb65f26665a`.
Initial full `git diff --binary HEAD` SHA-256:
`e5de5a6a42819fb57ba2a667b210a5913abbb87c391ff2d64f28d3eb3c8050c1`.
The initial untracked scan was limited to the earlier Euler-family path
and found none there; that scan is not claimed to cover other directories.

Frozen author read:
`research/jobs/B0/source-global-sol-20261002/euler-family/continuation-boundary-object.md`,
SHA-256 `368d297ade5dd8a2510bc8027e5fcd5623434bfb41edcc35d84251e19adf483a`.
At the subsequent actual-directory inventory this was the sole untracked
input in that directory. HEAD was unchanged and full tracked diff SHA-256
was `3e83d68e0edc8d92cd6553262d02869cc236a2cc880f6895e87c01e9f9c4ce68`.
Changing shared worktree digests are recorded rather than overwritten.

Final canonical result read, after independent reconstruction:
`research/jobs/B0/whole-source-completion-sol-20261002/complete-boundary-ideal/sol-result.md`,
SHA-256 `4c8da25c9c89557c2dc612e96774a02359a7133cb38e356995d7b64484dc7e98`.
Its author freeze is base `a85f42fba21617d29fa86724766b9cb65f26665a`
and full tracked patch SHA-256
`2815982e471646bc43203eb25e3388fd9f2172dc4179770eec655b1c64b0c852`.
Reviewer observed HEAD immediately before that read:
`71ee03fef92c6170a1cfb046ac8cf2dbf0798586`; full tracked diff SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The only untracked canonical input used was `sol-result.md`, with the hash
above; the review's own draft was excluded from its input inventory.
The root changed HEAD during the audit; the frozen result hash still
matches exactly. No peer adversarial note was needed as an extra premise.

## Actual source and exact omitted support

Retain arbitrary `S=C[x,y]`, `R=C[P,Q]`, `J(P,Q)=kappa!=0`, `L=Frac(S)`,
and `A`, the normalization of `R` in `L`. Finite normalization gives
finite `A/R`; normality of `S` gives `A subset S`. The quasi-finite
birational map `Spec(S)->Spec(A)` is an open immersion. Write `X subset Y`
and `Z=Y\X`.

Independently, `X` is exactly the locus where both rational functions `x,y`
are regular. At any point where they are regular they define a local map
to `Spec(S)`; the composite to `Y` is the identity because every element
of `A subset S` is the same polynomial in the original coordinates.

For `M=A+Ax+Ay`, the module `M/A` is finite torsion. Its annihilator is
the nonzero denominator ideal `D=(A:M)`. Therefore

    V(D)=Supp(M/A)=Z, I=rad(D)=the radical ideal of Z.

This detects all omitted points, without selecting ramified points.

There is an independent purity justification: on a normal noetherian
domain the regular locus of a rational function is the complement of
the union of its polar height-one divisors. This follows locally from
`A_p=intersection_(height(q)=1,q subset p) A_q`. Hence `Z` is the finite
union of the supports of the polar divisors of `x` and `y`. There are
no isolated extra omitted points in this particular source presentation.

## Finiteness, localization, and exact local length

Use `N=I+A D_P(I)+A D_Q(I)` here for the numerator of the defect, and
`T=N/I`; this `N` is not the author's denominator quotient `M/A`.
The derivations preserve `R`, but preservation of `A` is not assumed.
Take finite `R`-module generators `i_j` of `I`. For `delta=D_P,D_Q`,

    delta(sum r_j i_j)=sum partial(r_j) i_j+sum r_j delta(i_j).

Thus `A delta(I)` is contained in `I+sum A delta(i_j)`; `N` is a finite
fractional `A`-module, and `T` is finite torsion. On `X` the derivations
are regular and `I` is the unit ideal, so `Supp(T) subset Z`.

Localization is legitimate even though `delta(A)` need not lie in `A`.
For `a in I,u in A\q`,

    delta(a/u)=delta(a)/u-a delta(u)/u^2,
    a delta(u)=delta(au)-u delta(a) in N.

Consequently `N_q` can be computed using the localized ideal `I_q`.

Let `q` be an omitted height-one prime, `B=A_q`, with uniformizer `tau`,
and let `e` be its normal ramification index over `R_p`. Since at least
one source coordinate has a pole there,

    M_q=tau^(-n)B, D_q=tau^n B, I_q=tau B, n>0.

For completeness, the differential estimate needed in the author's
normal-leading-term argument can be proved directly. Choose an irreducible
target equation `f` for `p`, and choose `h=P` or `Q` so that `df,dh` form
a basis of `Omega_(R_p)/C` and one actual translation `delta` satisfies
`delta(f)` a unit and `delta(h)=0`. This is possible because an irreducible
characteristic-zero `f` has at least one nonzero partial modulo `f`.
The residue field of `B` is separable over the target residue field.
Regularity of this characteristic-zero height-one localization gives a
basis `d tau,dh` of `Omega_(B)/C`: the first direction is normal and the
second is a nonzero residue-field differential. Write `f=u tau^e`, `u`
a unit, and `du=u_tau d tau+u_h dh` with coefficients in `B`. Then

    df=tau^(e-1)(e u+tau u_tau) d tau+tau^e u_h dh.

The parenthesis is a unit. For either actual translation, its values on
`f,h` lie in `B`, so this identity gives

    delta(B) subset tau^(1-e) B.

For the selected transverse translation it gives exactly
`valuation(delta(tau))=1-e`. Differentiating `tau B` therefore yields
no order lower than `1-e`, and the derivative of `tau` achieves that order.
The localization identity above now proves

    N_q=tau^(1-e)B,
    length_B(T_q)=length_B(tau^(1-e)B/tau B)=e.

This also makes the author's unit estimate explicit: for `i=u tau`,
the term `tau delta(u)` has valuation at least `2-e`, strictly above
the leading term `u delta(tau)` of valuation `1-e`.

Every boundary component's generic point belongs to `Supp(T)`. Since
finite-module support is closed and the boundary is the union of exactly
those divisors, the stronger conclusion is valid:

    Supp(T)=Z.

For `e=1` the local defect is `B/tau B`, of length one. Absence of
ramification therefore does not eliminate the defect.

As an independently checked corollary, regard `T` as a finite `R`-module.
At a target height-one prime `p`, the finite normalization `A_p` is
semilocal. Its finite-length module decomposes over the height-one primes
`q` above `p`. Every `A_q` composition factor contributes
`f_q=[kappa(q):kappa(p)]` to its length over `R_p`. Hence

    length_(R_p)(T_p)=sum_(missing q over p) e_q f_q.

This is exactly the missing-sheet degree at the generic target divisor,
including unramified missing cycles. It is not the ramification different
`sum (e_q-1)f_q`; no sign or external upper budget follows from it.

## Stability no-go and its exact scope

If either derivation stabilizes `I`, Leibniz gives `delta(A) I subset I`.
The determinant trick and normality give `(I:I)=A`, so it then stabilizes
`A`. If both stabilize `I`, its nonzero contraction to `R` is stable under
both target partials. A polynomial of minimum total degree in a nonzero
such ideal must be constant. Hence the contraction contains one, `I=A`,
and the boundary is empty. Conversely empty boundary gives `A=S` and
`T=0`. Thus `T=0 iff Z=empty` is exact, but not a vanishing producer.

The requested rank-one lattice extension also follows independently.
For any nonzero finite fractional `A`-module `F subset L`, stability under
`delta` implies `delta(A)F subset F`. The same determinant trick gives
`(F:F)=A`, hence `delta(A) subset A`. At a ramified prime `e>1` the
transverse derivative of `tau` has negative valuation, contradicting this.
No such stable fractional rank-one lattice can exist there. At an
unramified prime `e=1`, `B` can be stable; any `tau^k B` with positive
`k` fails stability since its transverse derivative has order `k-1`.
This does not assert any unrestricted higher-rank lattice theorem.

The canonical result's additional derivative-core and higher-denominator
claims also check out. For a nonzero local element of positive order `k`,
each transverse derivative lowers the leading order by `e` while that
order remains positive. At step `ceil(k/e)` the order is nonpositive,
and every preceding normal coefficient is nonzero in characteristic zero.
Thus no nonzero element of `I` survives every iterated derivative test.
For the finite module of coordinate monomials of degree at most `n`,
the maximum pole is exactly `n*alpha_q`, realized by the coordinate
with maximum pole. Its denominator ideal has that positive order and
its transverse derivative lowers it by `e`. These are scoped failures
of stability repairs, not an obstruction to defining the finite modules.

If a boundary exists, the ordinary conductor `(A:S)` is zero. Choose a
coordinate with negative valuation at a boundary prime. For every nonzero
`a in A`, the valuations of `a x^j` or `a y^j` become negative for large
`j`. Thus no nonzero `a` multiplies all of `S` into `A`. Replacing the
finite denominator module by this conductor would destroy the object.

Neither `T` nor `M/A` receives an induced dual-derivation action from
these definitions: in particular `I` is unstable when the boundary is
nonempty. Finite torsion alone is not an annihilation theorem.

## Result and first gap

Accepted gain: an actual-source finite complete-boundary object and finite
joint leakage defect, with exact support and local length `e`, including
every unramified missing cycle. The source-polynomial derivations on `X`
do not supply a stable boundary ideal or fractional lattice on `Y`.

First unsupported bridge: prove `T=0` from the unrestricted original
Keller source, or derive a separate contradiction from its forced local
leakage. None of the finite-object, support, or stability calculations
does that. The unresolved suffix remains actual-source defect vanishing
-> no boundary -> finite etale plane source -> reviewed polynomial inverse.
No mathematical status, queue, shared rule, commit, or push was changed.
The failed mechanism is inferring boundary stability from regularity on
the original plane. The complete-boundary ideal approach remains available;
only that inference is retired. The terminal inverse remains OPEN.
