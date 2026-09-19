# Fresh Luna review — q=3 collision lower-row scale obstruction

19 September 2026. **PASS WITH SCOPE.** The exact opposite-chart recurrence,
the [6]/[4,2] common-power shadows, their native support and zero Jacobian,
and the advertised-scale degree-drop control are correct. The candidate does
not close either collision or construct a Keller mate. No `PLAN.md`, proof
graph, candidate, or checker edit was made.

## Frozen packet

The review base is

~~~text
c8cebf26fc7aad20590a7df24eae6c2c629856d1
~~~

The uncommitted candidate and checker are frozen by the supplied hashes:

~~~text
6adfa02d6c071706d3fec412a27f7d3533d7feade694db4b01520539c081de83  94-q3-collision-lower-row-scale-obstruction.md
e9fe4847015335af32d7e233a70ff983826b9e97a36e3b082af2c8083039f9f0  check_q3_collision_lower_rows.py
cfddac04396cb877334d42d1aeff22e2b4c35a6c0044d97fdc922dfe8cf924b2  85-q3-repeated-profile-closure.md
59b3686ac5d608a18b1a0f487282a5b9576c9446743d86e64c7bd7da22b9d00e  93-q3-repeated-profile-closure-luna-review.md
~~~

Replay:

~~~text
python3 research/r30-general-polar-rules/check_q3_collision_lower_rows.py
PASS exact opposite-chart recurrence C_n for n=0,1,2
PASS collision [6]/[4,2] common-power bands solve C0,C1,C2 at m=2,4,6
PASS native-supported Q=P^(m/2) shadows vanish in every opposite row
PASS advertised-box degree drop and even-scale gcd boundary
scope: non-Keller shadow/lower rows only; no collision closure or source bridge
~~~

`py_compile` and `git diff --check` also pass.

## Recurrence audit

With

~~~text
P=tau^(-4) sum_i tau^i A_i,
Q=tau^(-2m) sum_j tau^j H_j,
~~~

direct differentiation in the `(tau,u)` order gives

~~~text
J_(tau,u)(P,Q)=tau^(-2m-5) sum_n C_n tau^n,
C_n=sum_(i+j=n) ((i-4) A_i H_j'-(j-2m) A_i' H_j).
~~~

Indeed, `P_tau` contributes `(i-4)tau^(i-5)A_i`, while `Q_tau`
contributes `(j-2m)tau^(j-2m-1)H_j`; both products have the stated common
power and sign. For `x=tau^(-1), y=u`,
`det d(x,y)/d(tau,u)=-tau^(-2)`, so `J(P,Q)=1` requires

~~~text
C_n=0 for n != 2m+3,
C_(2m+3)=-1,
C_(2m+4)=0.
~~~

The checker independently differentiates a symbolic three-band truncation and
matches `C_0,C_1,C_2`; the formula itself is all-degree. No lower P/Q band can
alter a row once its index sum is fixed.

## Common-power controls and non-Keller status

For even `m`, `k=m/2` and `Q_sh=P^k` give

~~~text
H0=A0^k=S^m,
H1=k*S^(m-2)*A1,
H2=k*S^(m-2)*A2+k*(k-1)/2*S^(m-4)*A1^2,
~~~

which is exactly the candidate’s displayed formula after substituting
`k=m/2`. For `m=2`, the last coefficient is zero; the term with the formal
negative power `S^(-2)` must simply be read as omitted. The checker’s symbolic
zero coefficient implements that convention, so this is only a notational
caveat, not an algebraic failure.

The decisive identity is global:

~~~text
J(P,P^k)=0.
~~~

Thus every `C_n`, including the target row `C_(2m+3)`, is zero. The shadows
are deliberately non-Keller and therefore cannot be mistaken for mates. They
do prove that the homogeneous opposite rows, even all of them, cannot alone
exclude the displayed collision profiles in this even-scale shadow sector.

The checker’s packet bands have the stated native degrees: `A0` has degree
six, `A1` degree at most two, `A2` degree at most five, `A3` degree at most
one, and `A4` degree at most four. Hence
`P=sum_i x^(4-i)A_i(y)` lies in `[0,4] x [0,6]`. Raising to `k` gives
`Q_sh` in `[0,2m] x [0,3m]`, with northeast coefficient one. The explicit
controls therefore satisfy the claimed support and corner conditions before
the zero-Jacobian check.

## Scale and degree-drop boundary

For `m=2,4,6`, `gcd(10,5m)=10`, whereas the q=3 reduced `r=2` interface has
gcd equal to five. The even shadows are consequently an actual-scale
boundary for the leading-row equations, not admissible q=3 r=2 Keller
branches. The candidate states this distinction and does not use the
shadows as counterexamples.

Embedding the actual `m=2` shadow into an advertised `M=4` box correctly
produces a zero `x^8 y^12` coefficient while retaining the lower actual
corner. This is a support/degree-drop control only. It does not license
reusing rows indexed by `M` as though `M` were the actual Q scale, and the
candidate explicitly leaves that bridge open.

## Scope and first unsupported bridge

The result is exactly a lower-row obstruction: with the literal packet bands,
common-power non-Keller shadows satisfy every opposite row, so no argument
using only those homogeneous rows can close [6] or [4,2]. The controls do not
satisfy the inhomogeneous Keller target, do not establish a legal Q for a
given packet P, and do not address lower rows beyond the stated exact
zero-shadow identity in a genuine Keller system.

**FIRST BAD BRIDGE:** packet-13/native support, even an actual-scale nonzero
corner, and collision-band equations have not been converted into a complete
Keller coefficient system for [6] or [4,2]. The advertised rectangle can
degree-drop, and no source theorem here identifies its scale/corner or
excludes the common-power shadow by a genuinely inhomogeneous identity.

## Verdict

~~~text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact C_n recurrence and target-row indexing; common-power
  band formulas; native support/corner claims; J(P,P^(m/2))=0 non-Keller
  controls; and advertised-box degree-drop/gcd bookkeeping.
FIRST BAD BRIDGE: these native collision rows plus support have not yielded a
  complete Keller mate system or a source-faithful scale/corner theorem.
CONDITIONAL SUFFIX: an additional inhomogeneous Keller-specific identity or
  source-to-chart theorem is still needed before [6]/[4,2] can be closed.
NON-CLAIMS: no collision exclusion, no uniform primary-order bound, no
  polynomial mate/nonautomorphism, no source normal form, and no JC2 result.
REPAIR: none required; only the m=2 zero-coefficient/negative-power formula
  should be read with the omitted-term convention stated above.
~~~
