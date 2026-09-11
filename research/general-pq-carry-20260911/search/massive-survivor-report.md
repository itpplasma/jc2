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

It proves the scalar-tail relation over characteristic zero for this family.
With effective indices ordered as

    -5,-4,-3,-2,-1,1,2,3,4,5,7,8

the nonzero Magnus coefficients are

\[
a_{-4}=\frac1{16},\qquad a_4=-\frac{9c}{16},\qquad a_9=1.
\]

This is an exact scalar-tail survivor, not a JC2 counterexample. The replay
does not establish the original polynomial source descent, and the degree
sector is far below the current residual frontier. It must be classified as a
composition/known excluded control or separately tested against source descent
before it can inform the unrestricted problem.
