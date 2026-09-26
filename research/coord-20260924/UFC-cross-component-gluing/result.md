# UFC cross-component gluing: normalizer-membership no-go

24 September 2026. **REFUTED / NO-GO at the formal valuation-and-scalar scope.**
This retires only the inference that the full-normalizer ring intersection,
combined with G08's scalar identities and G10b/G10d's profile, by itself
forces a new restriction on the polar restriction degrees. It does not retire
a source-specific adapter using more than those data.

## Common ring and exact component tuple

Use the reviewed notation
\[
R=\mathbb C[P,Q],\quad K=\operatorname{Frac}R,\quad
L=\mathbb C(x,y),\quad A=\overline R^{\,L},\quad
S=\mathbb C[x,y].
\]
The source-normalization ruling gives \(X=\operatorname{Spec}A\),
\(U=\operatorname{Spec}S\subset X\), and \(A\subset S\). Since \(X\) is
normal, its Krull intersection, split over \(U\) and its actual boundary
primes, is
\[
 A=\bigcap_{\xi\in X^{(1)}}A_\xi
   =S\cap\bigcap_{i=1}^N\mathcal O_{X,\eta_i}
   =S\cap\bigcap_{i=1}^N V_{Z_i}\quad\text{inside }L.                 \tag{I}
\]
Here \(Z_i\) are exactly the irreducible components of \(X\setminus U\).
Target-polar divisors on a source completion and auxiliary completion
divisors are not height-one primes of \(X\), so they do not occur in (I).

Test the residual G10b pattern with this one formal tuple (all orders are
signed; \(u=m-q\) or \(m-p\)):

| Divisor | Role | index | residue degree / restriction degree | polar order | \(m=-v(t)\) | \(k=\operatorname{ord}(\omega)\) | \(u=k+m+1\) |
|---|---|---:|---:|---:|---:|---:|---:|
| \(Z\) over \(D\) | actual missing, common strong dicritical | \(e_Z=4\) | \(f_Z=1;\ n_P(D)=2,\ n_Q(D)=3\) | — | 1 | 3 | 5 |
| \(E\) | \(H_P\), one-vertex noncritical | valuation \(r=2\) | \(d_P(E)=2\) | \(q_E=2\) | 1 | −3 | −1 |
| \(C_P\) | \(H_P\), completion branch | valuation \(r=1\) | \(d_P(C_P)=1\) | \(q=1\) | −2 | −2 | −3 |
| \(E'\) | \(H_Q\), one-vertex noncritical | valuation \(r=2\) | \(d_Q(E')=2\) | \(p_{E'}=2\) | 1 | −3 | −1 |
| \(C_Q\) | \(H_Q\), completion branch | valuation \(r=1\) | \(d_Q(C_Q)=1\) | \(p=1\) | −2 | −2 | −3 |

For the component-degree entry one can use the smooth affine curve
\(D:\ Q^2=P^3+1\), whose two coordinate maps have degrees 2 and 3.
Take \(\mu=5\), no local excess on \(Z\), and at \(E\) set
\(-v_E(x)=-v_E(y)=1\). Thus \(M_E=1<q_E=2\),
\(\delta=q_E-M_E=1\le\min(1,1)\), and the reviewed \(t=xy\) floor
\(q_E\le -v_E(xy)=2\) holds. Make the symmetric choice at \(E'\). The
strong component \(D\) has restriction degrees 2 and 3, so it meets the
Le–Weber lower bounds. The noncritical surface-map condition on \(E,E'\)
does not force their restriction degrees to be one; this tuple deliberately
uses degree two.

## Cross-component identity and calculation

For a finite separable extension \(L/K\), one common primitive element \(t\)
has the valuation-norm identity, for every base divisor \(W\),
\[
 v_W\!\left(N_{L/K}(t)\right)
   =\sum_{V\mid W} f(V/W)\,v_V(t).                                  \tag{N}
\]
This is a genuine cross-component constraint: it includes every extension
valuation over \(W\), not only the polar term selected by one output. The
tuple above passes it with no added restriction:

| Base divisor \(W\) | All branches over \(W\): \((r(V/W),f,v_V(t))\) | Right side of (N) |
|---|---|---:|
| \(D\) | \((4,1,-1),(1,1,+1)\) | 0 |
| \(Q=\infty\) | \((2,2,-1),(1,1,+2)\) | 0 |
| \(P=\infty\) | \((2,2,-1),(1,1,+2)\) | 0 |

Here \(r(V/W)\) is the ramification index of a function-field valuation
over the named base divisor. For \(E,E',C_P,C_Q\) it is not a G08 finite-map
index \(e_i\); only \(e_Z=4\) enters the actual-prime Euler budget. In each
row the branch degrees \(\sum rf\) equal \(\mu=5\); the formal
norm valuation is zero at each displayed base divisor, consistent with a
unit norm. The zero-order completion branches
cancel the poles from the actual missing prime and the polar dicriticals.
No positivity of \(u\) is used.

Every reviewed G08 scalar identity also checks exactly. On both target
infinities, \(\sum q_Cd_P(C)=\sum p_Cd_Q(C)=2\cdot2+1\cdot1=5=\mu\).
For either output, the signed polar sum is
\[
 R^{\rm sgn}=1\cdot2+(-2)\cdot1=0
   =\mu+((-1)\cdot2)+((-3)\cdot1).
\]
The actual-prime Euler scalar is \(\mu=1+e_Z=1+4\). The complete
source-coordinate pole identities give
\[
\deg_zP=1\cdot1\cdot2+1\cdot2=4,\qquad
\deg_zQ=1\cdot1\cdot3+1\cdot2=5.
\]
Equivalently, (7) gives \(2+5-2-1=4\) for \(P\), and
\(3+5-2-1=5\) for \(Q\): the positive-\(m\)
polar contribution is \(u d=-2\), and the signed nonpositive completion
term is \(-q d=-1\) (symmetrically for \(Q\)). Thus the norm identity and
all displayed reviewed scalar constraints coexist with \(d_E=d_{E'}=2\)
and a positive G09 gradient gap.

This is an **exact formal valuation/scalar control**, not a global surface or
polynomial Keller-pair realization. Its purpose is narrower: it shows the
candidate cross-component extension identity does not contradict the
surviving profile from the reviewed numbers alone. Constructing a global
source would require additional data and is not claimed.

## Why normalizer membership adds no polar restriction

Identity (I) tests membership in \(A\) at actual missing primes \(Z_i\).
The divisors \(E,E',C_P,C_Q\) lie on the completion used to resolve the
rational target maps, outside \(X^{(1)}\). Appending their DVRs to (I) would
replace the actual normalizer ring by a smaller ring. The reviewed identity
automorphism is the decisive control: \(A=S=\mathbb C[t,z]\), with no
missing primes, while its completion section \(S_\infty=(z=\infty)\) is
in \(H_P\) with \(v_{S_\infty}(z)=-1\). Intersecting \(A\) with that
completion DVR would remove the regular source coordinate \(z\) from the
normalizer ring. So the proposed extra membership test is false even before
the G10b profile is considered.

The exact failed bridge is therefore: “all divisors on the common resolved
completion are valuation tests for global membership in the actual finite
normalizer.” Only actual height-one primes of \(X\) are such tests. A new
constraint could still come from a source theorem relating the completion
valuations to those primes; G08/G09/G10b/G10d do not provide that adapter.

## Disposition and nonclaims

**REFUTED / NO-GO:** the normalizer Krull intersection plus the reviewed
scalar ledger and the norm identity do not force a restriction on the
surviving cross-component tuple. Retire only this membership-gluing
inference. The reopening condition is a new actual-source theorem linking
\(E,E',C_P,C_Q\) to the actual primes \(Z_i\) while respecting the identity
control.

No global realization of the formal tuple, no polynomial Keller pair, no
G09 sign theorem, no JC2 result, and no conclusion that arbitrary actual
Keller sources realize these restriction degrees are claimed. No
authoritative status, proof graph, plan, route ledger, or commit was changed.
No independent subclaim warranted delegation; this package had one shared
ring-and-valuation argument.

## Frozen provenance

Exact base commit and source hashes are in `freeze.json`. The current input
statuses remain those recorded by the controller: G08/G09/G10/G10b/G10d are
PASS-WITH-SCOPE, and the full-fibre UFC package remains open.
