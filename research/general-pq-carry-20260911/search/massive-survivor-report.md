# Exact replay of the two modular survivors

The massive corpus found exactly two modularly consistent samples among
4,089,600 records. Both are the same sparse family:

\[
p=6,\quad q=9,\quad \beta=3,\quad s=2,\quad
D=t^3+c t,\quad L=t^2+c,\quad E=0,
\]

with (c=525) and (c=606) modulo 1009. In both cases the coefficient
matrix has rank 12 and the augmented matrix also has rank 12. The exact
replay for (c=1,525,606) is in
`massive-survivor-replay-20260911.json` and is run with

    uv run --with sympy python replay_massive_survivor.py

The exact replay initially proves the first 16 negative-tail equations over
characteristic zero. With effective indices ordered as

    -5,-4,-3,-2,-1,1,2,3,4,5,7,8

the nonzero Magnus coefficients are

\[
a_{-4}=\frac1{16},\qquad a_4=-\frac{9c}{16},\qquad a_9=1.
\]

That finite consistency is not a full scalar-tail solution. Extending the same
binomial recurrence through negative orders \(1,\ldots,40\) gives, for each of
\(c=1,525,606\),

\[
 [t^{-1}]S=\cdots=[t^{-24}]S=0,
 \qquad [t^{-25}]S=-\frac7{384}.
\]

The first nonzero coefficient is independent of \(c\). The exact replay and
the 40-row coefficient list are stored in
`massive-survivor-replay-20260911.json`; the checker is
`replay_massive_survivor.py` and is run with the `uv` command above.

The records therefore are truncated-tail controls, not scalar survivors. They
also have the composition-shaped identity \(D=tL\) and \(E=0\), but no source
descent or Keller interpretation is relevant after the order-25 failure. The
massive campaign has produced no full scalar component requiring a separate
Kummer/descent analysis.
