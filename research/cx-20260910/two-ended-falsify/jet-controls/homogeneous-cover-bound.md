# A covering-degree bound in the homogeneous specialization only

AUTHOR DERIVATION, independent review pending. This is not a statement for
arbitrary permitted Magnus parameters. It identifies precisely where the
positive-weight argument stops.

Let beta>1 divide n,m, write n=beta p, m=beta q with m>n, and put
M=m+n-1. Set all tail-active lower Magnus parameters to zero, so
S=A^(m/n). Parameters multiplying nonnegative integral powers of A may be
retained: they affect neither the tails nor the argument. Every irreducible
component of the nonzero full scalar-tail scheme has scalar covering degree

    e=M/d > beta,                                          (1)

where d is the gcd of the indices j for which the chosen normalized solution
has nonzero u_j. This is a general-degree result for a special parameter
locus, not an exclusion with all permitted parameters retained.

Proof. Choose a geometric solution a at s=1. Weighted scaling by lambda
sends a_j to lambda^j a_j and s to lambda^M. Since the full scalar-tail
algebra over C(s) is finite etale, these one-dimensional orbits account for
every irreducible component over nonzero s. The stabilizer is mu_d. Thus the
orbit coordinate is lambda^d and the degree over s is M/d.

For A_*(t)=t^n+sum a_j t^(n-j) and B_*=(A_*^(m/n))_+, the vanished earlier
tails and last tail 1 imply the polynomial identity

    n A_* B_*' - m A_*' B_* = n M.

All exponents in A_* are n modulo d; all in B_* are m modulo d. Evaluating
the nonzero constant identity at t=0 forces at least one of

    d divides n and m-1;       d divides n-1 and m.

In either case gcd(d,beta)=1. The first case gives d|p, the second d|q.
Hence d<=q and M/d>=M/q=beta+(beta p-1)/q>beta, proving (1).

The full allowed parameter problem does not carry this fixed-fiber scaling
action. A lower term nu_i A^((m-i)/n) has smaller weight by i; scaling the
coefficients preserves the equations only if nu_i is scaled by lambda^i as
well. That moves to a different parameter fiber. Finite etaleness does not
identify covering degrees of irreducible components across parameter
specializations, especially when components can escape to infinity or merge
with a singular special fiber. Applying (1) to nonzero fixed lower parameters
would therefore be the first unsupported implication.

There is a second elementary all-parameter observation. If beta=n (p=1),
every permitted exponent (m-i)/n is integral. Nonnegative powers give no
tails, and negative powers begin at t^(-n), so T_(n-1)=0 identically. Thus this
dividing-degree case supplies no nonzero-tail control at all. For general
dividing degrees with beta<n, removing polynomial powers of A leaves lower
fractional-power terms, so the same argument does not apply.

No e<beta full-tail control or all-parameter degree bound is established.
The remaining question is whether the specific deformation by all allowed
lower Magnus parameters preserves any usable substitute for (1).
