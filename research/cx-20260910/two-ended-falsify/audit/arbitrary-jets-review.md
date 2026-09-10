# Independent audit of arbitrary finite jets and the homogeneous bound

VERDICT: PASS for both statements within their explicit scopes.

REVIEWED SCOPE: Frozen files and SHA256 digests:

- `jet-controls/two-ended-arbitrary-jets.md`:
  `22bf703fc417c4f4dcec8b673ecc784eba148c3893a367761c319846114f4dc1`.
- `jet-controls/homogeneous-cover-bound.md`:
  `864c946cf4d3b461157dde814b8319f202414609cd4debb26f5785aa3b00472b`.

FIRST BAD BRIDGE: none. In particular the packets explicitly retain the
limitations needed to avoid a false full-tail or all-parameter conclusion.

ARBITRARY-JETS PROOF CHECK:

Writing Q=y+F(x,H), direct chain-rule expansion gives

    [P,Q]=1+p H^(p-1)H_x+(F_H-p H^(p-1)F_x)H_y.

For c_r=binom(q/p,r), the identity
(q-pr)c_r=p(r+1)c_(r+1) cancels all terms except
(q-pK)c_K*x^K*H^(q-pK-1). Since q=6K+3 and p=6, this is
3*c_K*x^K*H^2. Also H_x has a factor x^K. As H=y modulo x,
the coefficient of x^K*y^2 in the last correction is 3*c_K,
whereas the first correction has minimum y degree p+beta-3>2.
This proves the nonzero coefficient, the congruence modulo x^K, and
nonconstancy for every K>=1 without a finite numerical scan.

All exponents in Q are nonnegative, with q-pr>=3. Both marked rows
are as stated. For every term x^r*H^(q-pr), the x degree bound follows
from alpha*p>=1, and the strip bound follows from j-i<=1 on each
monomial of H. Top y terms arise uniquely from r=0 and the monomial
x^alpha*y^beta. The added coordinate terms obey the same rectangles
and strip inequalities.

The coordinate substitution gives D exactly as displayed. At zero its
three terms have z exponents -beta, beta, and -beta after t=z^-1*tau;
after multiplication by z^beta only tau^beta+tau survives. At infinity
the first two terms have exponent alpha*beta and the third exponent
zero. Hence the two leading D symbols are precisely the stated ones.
Every correction to D^p and D^q is strictly lower at the relevant end.
For K=1, the two lower t powers agree, but their z exponents remain
different; neither degeneration argument changes. Both symbols are
nonmonomial proper powers.

Finally q=3(2K+1) is composite, p=6 is composite,
gcd(6,6K+3)=3, and q>p with q not divisible by p. Thus the named
arithmetic filters hold, without importing any unnamed sector conditions.

LOGICAL SCOPE: For each fixed J, taking K>=J produces the listed exact
descent/support/endpoint conditions and J rows of the Keller equation,
but not the full equation. Degrees vary with K. This rules out only
criteria using those listed data and a degree-independent fixed finite
x-adic truncation. It does not rule out a degree-dependent finite
verifier, all-row arguments, or a restriction using additional full-tail
information. The controls cannot be assigned the full-tail e.

HOMOGENEOUS-BOUND PROOF CHECK:

In the zero tail-active lower-parameter fiber, the weights of u_j are j
and the last tail has weight M=m+n-1. For a solution at s=1, let d be
the gcd of its nonzero coefficient indices. The nonzero last tail
implies d divides M: every contributing coefficient monomial has weight
M and uses only indices divisible by d. Thus the orbit stabilizer is
mu_d, including its action on s, and its covering degree is M/d.
Scaling takes every nonzero fiber to s=1; generic finite etaleness and
this orbit description justify accounting for all components over C*.

The polynomial identity n*A*B'-m*A'*B=n*M follows by retaining the first
negative term t^(1-n) of A^(m/n). Its nonzero value at t=0 forces either
A(0)B'(0) nonzero or A'(0)B(0) nonzero. Exponents modulo d therefore
give respectively d|n,m-1 or d|n-1,m. Since beta divides n,m, both cases
give gcd(d,beta)=1, and hence d|p or d|q. Therefore d<=q and
M/d>=beta+(beta*p-1)/q>beta.

The p=1 all-parameter observation is also correct: permitted powers are
integral; negative ones start no earlier than t^-n, and nonnegative
ones are polynomial, so no t^(1-n) tail is possible.

The general fixed nonzero lower-parameter fiber lacks this weighted
scaling symmetry. Nothing in this audit transfers the homogeneous
component-degree bound to such fibers.

REPLACEMENT ARGUMENT: none required. Explicitly mentioning d|M would
make the stabilizer step in the homogeneous packet more transparent.

UNNECESSARY DEPENDENCIES: The arbitrary-jets construction uses only
polynomial differentiation, binomial telescoping, and support comparison.
The homogeneous result additionally uses the assumed full-tail generic
finite-etaleness theorem; it does not require a resultant estimate.

NON-CLAIMS: No JC2 proof or counterexample, no admissible full-tail control,
no refutation of full marked descent plus all fixed Magnus equations,
and no all-parameter covering-degree theorem is established.

REOPENING CONDITION: Any stronger exclusion must exploit information
absent from these controls, such as all exact tail equations or a
degree-dependent interaction among their rows. Extending the homogeneous
bound requires an argument for the actual fixed lower parameters.
