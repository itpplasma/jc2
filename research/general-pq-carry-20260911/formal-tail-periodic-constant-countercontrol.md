# Tail recursion admits infinitely many source-compatible constants

12 September 2026. EXACT FORMAL HOSTILE CONTROL; independent review pending.
Original unrestricted plane JC2 remains OPEN.

This isolates the failure of a tempting proof shortcut. The post-scalar
differential recursion plus source-root covariance does not by itself imply
finite Laurent support, rationality, or termination of the tail.

## Exact formal family

Fix beta >= 2, p >= 2, and coprime alpha,beta. Put n=beta*p and take the
depressed monic control

    A(z,t)=t^n.

For arbitrary constants c_0,c_1,... and a nonzero scalar-bracket coefficient
s(z)=z^(beta-alpha), set

    S_- = s(z)t^(1-n) + sum_(m>=0) c_m t^(-(n+m*beta)).

The Hamiltonian bracket has only its polynomial constant term:

    [A,S_-] = n*s'(z),

because A_z=0, every c_m is constant, and the s-term has t-degree zero
after multiplication by A_t. Hence every negative coefficient of [A,S_-]
vanishes exactly, at every depth, while the scalar bracket is nonzero.

The source action z -> zeta*z, t -> zeta^alpha*t, zeta^beta=1, fixes every
displayed term. For the scalar term the total source exponent is
`(beta-alpha)+alpha*(1-n)=beta-alpha*n`, divisible by beta. For the free tail
term it is `-alpha*(n+m*beta)`, also divisible by beta.

Thus the recursion/source system has infinitely many independent constants at

    T_n, T_(n+beta), T_(n+2*beta), ... .

## Exact frontier effect

This is not a finite Magnus sum, an actual Keller pair, or a counterexample to
JC2. It falsifies only the inference

    post-scalar differential recursion + source covariance
    => finite support/rational complete tail.

To obtain rationality or a bounded divisor for the actual canonical tail, one
needs an additional finite Magnus-algebraicity argument coupled to the full
polynomial equations, a uniform recurrence with controlled leading coefficient,
or a direct plane/Keller pole budget. The formal family shows that the
differential recursion alone cannot supply that missing premise.

Replay: `check_formal_tail_periodic_constant_countercontrol.py`.
