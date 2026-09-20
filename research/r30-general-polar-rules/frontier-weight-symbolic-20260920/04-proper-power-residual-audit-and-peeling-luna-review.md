# Independent Luna Max review: proper-power residual audit

Reviewed against main@e2f41c3b3e21fd802948df3ab54e7889878e68c6.

Status: INDEPENDENT-PASS-WITH-SCOPE.

The residual identity is exact. The J(U,V)=1 branch is valid for positive
weight primitive non-coordinate A, and the centralizer-peeling and
terminal-weight bounds are sound. The note correctly rejects its proposed
Case-B closure: J(U_0,V_0)=0 does not imply U_0,V_0 are in C[A], and
U_0+A^r is not homogeneous.

Note SHA256:
d9d135567597b144b966e22d704e516e4d15b119f73579fcd6bb10803e903ce4

First unsupported bridge: converting finite centralizer peeling into a legal
target shear, Euclidean descent, or approximate-root descent, especially
when a new generator B distinct from A appears. No proper-power closure is
proved.
