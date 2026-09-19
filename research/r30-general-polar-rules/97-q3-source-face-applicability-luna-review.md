# Fresh Luna review: q=3 source-face applicability audit

19 September 2026. PASS WITH SCOPE. This is an independent replay and audit
of note 96 and its checker. No PLAN.md, proof graph, candidate, or checker
edit was made.

## Frozen packet

Review base:

~~~text
9524b9ccf220b0ed7a14ebfe19e24ef4d58c2945
~~~

Candidate and checker hashes supplied for review:

~~~text
096e54ccd78e464130302c996169bf5980f02cec75c2e40c20c708a06cd17a02
  96-q3-source-face-applicability-audit.md
d4e8d70883a8bbcfb0d89ce933cfce49decdfe3f352cc802719c81da787b686b
  check_q3_source_face_applicability.py
~~~

The worktree was at the frozen base with only the two supplied untracked
review inputs present. The supplied hashes were independently reproduced.

## Checker replay

Command:

~~~text
python3 research/r30-general-polar-rules/check_q3_source_face_applicability.py
~~~

Output:

~~~text
PASS actual top-row lattice and reduced r=2 parity
PASS advertised-box degree-drop common-power shadows
PASS packet lambda=b1+d0 zero specialization
PASS nonconstant-prefix toric control and diagonal law
scope: source-faithful actual-scale lemma plus non-Keller boundaries
~~~

Independent packet replay also passed:

~~~text
python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
PASS R27 smallest-q3 polar budget
symbolic q=3 family; lambda=b1+d0
squarefree sample: projective infinity orders 27,30; affine critical length 24
~~~

The checker compiles cleanly and git diff --check is clean. Its finite degree
loop is only an executable control; the all-degree top-row conclusion comes
from the displayed weight argument in the note.

## Actual-scale top homogeneous lemma

Under the note's explicit hypotheses, this part is correct. The literal
rectangle and attained coefficient give

~~~text
P_top = x^4 y^6 = H^2,  H=x^2 y^3.
~~~

There is no other total-degree-ten monomial in the stated rectangle. If Q_d
is the nonzero highest homogeneous part of a polynomial mate with J(P,Q)=1,
the highest nonconstant homogeneous Jacobian row is J(H^2,Q_d)=0. Since the
polynomial ring is a domain,

~~~text
J(H,Q_d) = x y^2 (2 y Q_(d,y) - 3 x Q_(d,x)) = 0.
~~~

The weight operator has eigenvalue 2j-3i on x^i y^j. Its homogeneous kernel
is empty unless d=5m_*; when nonempty it is the one-dimensional span of
(x^2 y^3)^m_*. Thus

~~~text
Q_d = beta_* (x^2 y^3)^m_*,  beta_* != 0.
~~~

This proves the nonzero northeast coefficient at the actual scale
m_*=deg(Q)/5. It does not identify m_* with an advertised upper rectangle
bound, exactly as note 96 states.

## Gcd/parity audit

The arithmetic is exact:

~~~text
gcd(10,5m_*) = 5*gcd(2,m_*).
~~~

Therefore the exact reduced r=2 interface, when it means gcd equal to five,
forces m_* odd. This is conditional on that actual-degree interface; it is
not a conclusion from a rectangle bound. The candidate keeps this
qualification and does not use odd parity on its degree-drop controls.

## Degree-drop controls

For H0=x^2 y^3-y^2, P0=H0^2+x, and Q_k=P0^k, the checker and direct
expansion give support [0,4k] by [0,6k], actual total degree 10k=5(2k),
and J(P0,Q_k)=0. Embedding it in advertised scale S=2k+1 leaves the
advertised northeast coefficient zero. This is a valid exact support and
degree-drop control. It is deliberately a common-power non-Keller shadow,
not a Keller source/target pair; the note says so and does not call it a
counterexample.

The control therefore establishes only that an advertised box and
homogeneous rows do not force actual scale/corner or an inhomogeneous
residual. It cannot be consumed as a legal q=3 passport witness.

## Lambda specialization

The packet-13 family and the independent budget checker give the normalized
direct row

~~~text
lambda = b1 + d0.
~~~

Setting b1=d0=0 and all other free coefficients to zero gives

~~~text
P = x^4 y^6 - 2 x^2 y^5 + y^4
  = (x^2 y^3-y^2)^2.
~~~

It has the packet rectangle and normalized corner, but its gradient vanishes
on the square's zero set and it is not a Keller/submersion source. This is
exactly the claimed leakage boundary. The candidate correctly treats
lambda nonzero as an additional source/passport hypothesis rather than
deriving it from support alone.

## Prefix recurrence and diagonal law

For

~~~text
K = y^2(x^2 y-1)+y+xy,
P_pref = K^2+K+x,
~~~

direct substitution in x=tZ, y=t^(-2)Z^(-1) gives

~~~text
t^4 K = (Z-1)/Z^2 + t^2/Z + t^3.
~~~

With Z=1+a2*t^2+a3*t^3+O(t^4), the coefficients of the K=0
approximate-root equation are a2+1 and a3+1. Hence the common face-prefix
begins Z=1-t^2-t^3+O(t^4), so it is nonconstant. The polynomial has the
claimed [0,4] by [0,6] support and unit corner.

The checker tests this exact identity and the first two recurrences. As a
scope detail, it checks the K=0 approximate-root equation rather than
constructing the complete two Newton branches of P_pref=0. That omission
does not invalidate the stated P-only obstruction: after the shared
a2=a3=-1 coefficients, the full scaled equation has branches with a4=0 or
a4=1, so both retain the same nonconstant prefix. The note should not be
read as a full Keller or full Newton-branch certificate.

For a legal diagonal scaling, if h(T)=alpha+cT^ell+... with all displayed
scalars nonzero, then

~~~text
h_new(t)=alpha^(-1) h(t/(ab)),
[t^ell] h_new = c/(alpha*(ab)^ell) != 0.
~~~

Thus diagonal scaling preserves nonconstancy. Removing the prefix would
require a T-dependent recentering, which is generally rational in the
source coordinates. The candidate correctly does not promote this to a
source-to-chart theorem.

## Verdict and exact boundary

~~~text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: actual-scale top homogeneous lemma; gcd/parity conditional
  on the exact reduced interface; advertised-box degree-drop controls;
  packet lambda=b1+d0 specialization; prefix recurrence and diagonal law;
  and all non-Keller/source-bridge disclaimers.
FIRST BAD BRIDGE: broad literal q=3 passport hypotheses => attained
  advertised Q scale/corner, lambda != 0, and removable constant prefix.
CONDITIONAL SUFFIX: once the actual scale/corner and packet/direct-row
  hypotheses are supplied, the reviewed q=3 face machinery may be consumed
  at its recorded scope.
NON-CLAIMS: no passport-to-packet theorem, no prefix-removal theorem, no
  Keller counterexample or mate, no q=3 closure, and no JC2 conclusion.
REPAIR: none required. The checker is a bounded exact oracle; its prefix
  test is intentionally an approximate-root/P-only control, not a full
  Keller or universal source proof.
~~~
