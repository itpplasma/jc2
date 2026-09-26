# Uniform tail descent: degree projections do not give a descent

26 September 2026. Scoped to the selected q=1, n=3, beta=s, [3,1]
nonzero-c2 carrier with even d>=4, the same unchanged pair, exact nonzero
Jacobian, full R/J/H membership, both endpoints, and fixed C[P,Q]. This test
does not find a bounded integer descent or an admissible cycle. The available
degree projections are too weak to imply strict progress, and the finite
control in the two input packets stops at the next row after its first
support cut.

## Degree-slack candidate

For the same coefficients, set the forward membership slacks

```text
delta_n^P = (p+2n)-deg(a_n),
delta_n^Q = (q+2n)-deg(b_n),
```

when the coefficient is nonzero. The coefficientwise degree projections of
the complete H rows give `delta_n^P,delta_n^Q >= 0` (with the endpoint
refinements recorded in the input packet). These projected inequalities do
not yield a descending integer as n advances: the
caps rise by 2 per row, while B_n determines coefficients from the two
quantities ell_n and tau_n by division by r'. Neither recurrence gives a
sign or a strict degree inequality for those quantities. Leading terms can
cancel in ell_n or in either B_n numerator, and exact polynomial divisibility
by r' does not prevent cancellation. Reversing the arrays changes the
coefficient labels, but these projected upper bounds still give no strict
inequality between adjacent slacks.

This is a no-go only for the projected-degree descent: any argument that
uses these inequalities alone cannot assert strict change at a nonzero
correction. It is not a no-go for an invariant using the full H rows or the
full R/J equations.

## Tail evidence and stopping point

The reviewed d=4 control in `support-cut-continuation-20260925` keeps the
same endpoints, c2 != 0 and literal P,Q membership, and satisfies the
ordinary power/Jacobian rows through n=w+1=7, including the zero-support
coefficient g_7=0. It has nonzero corrections a_6=b_6=A and a_7=U,
b_7=V, with deg(A)=13, deg(U)=11, deg(V)=12. The displayed forward
slacks are therefore

```text
delta_6^P=7, delta_7^P=11, delta_6^Q=11, delta_7^Q=14.
```

They increase across these nonzero corrections, so this example directly
rules out strict decrease of these projected degree slacks at the first
support cut. However, this is not a tail cycle: the same control fails the next support
row n=8, since

```text
[t^8](Q^2-P^3) = 2*V - 3*s^2*rho^2 != 0.
```

It also fails J[t^7]. These explicit failures mean the control supplies no
same-array continuation at which to test a repeated update. No legal
resonance was discarded, but no full compatible array or cycle was
constructed.

## Disposition

Precise block. The coefficient recurrences and projected H-degree bounds do
not currently provide a bounded integer that strictly changes at each
nonzero support correction. The one available exact finite array crosses
the first support cut and then fails at n=8, so it neither proves descent nor
exhibits a cycle. A further attempt needs either a new invariant that uses
the simultaneous full H rows and backward R/J equations, or a same-array
control satisfying at least the next cut. No all-d exclusion, chart
admission result, or W16/JC2 conclusion follows.

## Adaptive next-row repair check

I tested whether the displayed d=4 control could be continued one more row by
choosing its still-free coefficient `b_8(s)` to repair the first failing
Jacobian row as well as the next power row. Keep exactly the arrays in the
first-support-cut packet through `a_8=rho^2`, with
`a_0=s`, `b_0=s+1`, `b_1=1`, `a_6=b_6=A`, `a_7=U`, and `b_7=V`. The
coefficient of `t^7` in `J(P,Q)` and that of `t^8` in `Q^2-P^3` are then
exactly

```text
J_7 = 8*b_8 + U' - 8*rho^2,
W_8 = 2*(s+1)*b_8 + 2*V - 3*s^2*rho^2.
```

Thus `J_7=0` uniquely forces `b_8=rho^2-U'/8`. Substitution gives

```text
W_8 = (2*(s+1)-3*s^2)*rho^2 - (s+1)*U'/4 + 2*V.
```

Here `deg(rho^2)=16`, while the control has `deg(U)=11` and `deg(V)=12`.
The displayed `-3*s^2*rho^2` term therefore has degree 18 and cannot cancel
against any other term, whose degree is at most 17. So no choice of `b_8`
continues this particular prefix through both `J_7=0` and `W_8=0`. This is a
local obstruction to repairing that control; it is not a same-source-pair
obstruction because the prefix was already only a finite control, and it says
nothing uniform about other legal coefficients or parameters.

This repair check still supplies no full-row bounded potential. The row index
or number of remaining coefficient slots is bounded by `max(p,q)`, but it
strictly changes merely because the recurrence is being processed; it does
not force a nonzero correction at each step or rule out a legal terminal
array. I found neither an admissible cycle nor an integer-valued potential
whose strict change follows from simultaneous full `H`, backward `R`, and
`J` equations. The unresolved edge remains the all-array implication that
every nonzero correction must continue, or else yields a contradiction before
finite truncation.
