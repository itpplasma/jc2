# Independent audit of the degree-eight exclusion and the real leading sign

**PASS** for the [degree-eight proof](result.md), blob
`5c897500fb634fb474d2856968777970ce72da78`, its [checker](check.py),
blob `31c60031e7df0132fb919785e1fd2a7538f72613`, and the
[real-embedding proof](real-embeddings.md), blob
`6664c96e730ea7f10cb493b172c9384324db40ac`.

The review reconstructed the source Jacobian $rv^4+v^2-1$, the constant
term $A$ in the reversed equations, the seven substitutions and the
characteristic-zero lift. The discarded equation of weight 33 is unnecessary
for the exclusion. All indices in the lift have positive weights and all
denominators used in the reduction at 59 are units.

An independent calculation started from (1) in the original variable $r$,
eliminated unknown coefficients downwards, and read the residual at powers
16 through 2. At the second prime 83, with $\sigma=5$, msolve's exact
linear algebra gave the reduced basis $[1]$ for charts one through six.
Chart seven had coefficients 78 and 73 at powers 13 and 6. A planted
root on chart six gave the proper basis $[x_7-3]$. Every chart completed
within 150 seconds and 5000 MiB of monitored aggregate resident memory.

For the real sign, the degree-$j$ coefficient multiplying $u_j$ is
$3-2(j+1)=1-2j$, which recovers all coefficients in the shear field.
The lower bound $2sYY'\ge Y(Y-1)+3s$ prevents a first return to one.
Odd degree then gives $u_d<0$ and $3k_d/u_d>3$. Applying this to
each real embedding rules out a negative conjugate over a totally real
coefficient field and gives exactly the necessary condition $n+1=3m^2$.
Complex shears at degree nine and totally real shears at degree eleven
remain undecided by these arguments.
