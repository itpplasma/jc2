# q=3 collision lower rows: even-scale and degree-drop obstruction

Date: 2026-09-19

Status: AUTHOR DISCOVERY / EXACT-COMPUTATION-SCOPED

This is the next bounded laboratory lane after the independently reviewed
q=3 repeated-profile closure (notes 85/93). It checks the remaining collision
faces [6] and [4,2] at even actual reduced scales, including degree drops and
the first lower opposite-chart rows. It uses the literal packet-13/native
P-bands. It does not identify an advertised rectangle scale with the actual
Q scale and does not assume a nonzero corner.

## Question and exact scope

Write

~~~text
P = tau^(-4) (A0 + tau*A1 + tau^2*A2 + tau^3*A3 + tau^4*A4)
Q = tau^(-2m) (H0 + tau*H1 + ... + tau^(2m+4)*H_(2m+4)).
~~~

Here A0 is a monic degree-six packet-13 source polynomial and the remaining
A_i are the literal packet-13 bands and relations. On the two collision
faces tested here,

~~~text
[6]   : S = u^3,       A0 = S^2 = u^6,
[4,2] : S = u^2(u-1), A0 = S^2 = u^4(u-1)^2.
~~~

The opposite-chart determinant recurrence is

~~~text
C_n = sum_(i+j=n) ((i-4)*A_i*H_j' - (j-2m)*A_i'*H_j),
J_(tau,u)(P,Q) = tau^(-2m-5) sum_n C_n*tau^n.
~~~

The coordinate determinant is J_(tau,u) = -tau^(-2) J_(x,y). Therefore an
actual Keller pair would require C_n=0 away from n=2m+3, with
C_(2m+3)=-1 and C_(2m+4)=0. The checker derives and directly verifies this
recurrence through n=2. It also checks every opposite row for the exact
controls below.

## Exact obstruction

For even m, put k=m/2 and take the common-power shadow

~~~text
Q_sh = P^k.
~~~

The packet P has support in the native rectangle [0,4] by [0,6], so Q_sh
has support in [0,2m] by [0,3m]. Thus it is a native-supported shadow at
actual scale m, not merely a formal Laurent expansion. Its first bands are

~~~text
H0 = S^m,
H1 = (m/2) S^(m-2) A1,
H2 = (m/2) S^(m-2) A2
     + m(m-2)/8 * S^(m-4) A1^2.
~~~

Substitution gives C0=C1=C2=0 for both collision faces and m=2,4,6.
More strongly, J(P,P^k)=0 identically, so every opposite homogeneous row
vanishes. This is an exact non-Keller shadow, not a Keller mate: its
inhomogeneous target row C_(2m+3) is zero rather than -1. Consequently the
first lower rows, even all homogeneous lower rows, cannot by themselves
exclude [6] or [4,2] in the even-scale sector.

The runnable checker records the following exact controls:

* [6], m=2, with b0=1 and d0=1;
* [4,2], m=4, with b1=1 and d0=1;
* [4,2], m=6, with b2=1 and d0=1.

For each it checks the native support, the exact zero Jacobian, and all
opposite rows through n=2m+4. It also checks the n=0,1,2 recurrence
symbolically for arbitrary packet coefficients.

## Actual scale, parity, and degree-drop boundary

Notes 85/93 establish conditionally, for a genuine Keller top profile with
actual Q scale m_*, that deg(Q)=5m_* and the actual northeast corner is
nonzero. The even sector has gcd(10,5m_*)=10, whereas the q=3 r=2 branch
has gcd 5; hence these even controls are a separate actual-scale boundary,
not an admissible q=3 r=2 Keller branch.

The checker embeds the m=2 shadow in an advertised M=4 rectangle and records
the degree drop: the advertised x^8 y^12 corner is zero, while the actual
shadow has scale m=2. This is only a support/degree-drop control. It does
not prove that a native source pair can realize the shadow as a Keller pair,
nor does it justify reusing rows indexed by M when the actual scale is m.
The [6] and [4,2] inputs retain the literal packet tails; no translated
prefix or canonical kernel is introduced.

## Result and first open bridge

Result: SHARPLY SCOPED OBSTRUCTION. The even-scale common-power shadows are
exact native-supported controls annihilating the complete opposite-row
system. Thus a collision closure needs the inhomogeneous Keller target,
source-to-chart restrictions, or another genuinely Keller-specific identity;
the first lower rows alone do not provide it.

The first unsupported implication is the source/Keller bridge: packet-13
native support plus an actual-scale nonzero corner has not been converted
into a complete Keller coefficient system for these collision faces. The
advertised rectangle may have a degree drop, and no source theorem here
forces the actual scale or corner. The odd-scale repeated-profile/parity
conclusions of notes 85/93 remain scoped to their stated hypotheses.

Nonclaims: no [6] or [4,2] collision closure; no uniform primary-order
statement; no construction of a polynomial mate or nonautomorphism; no
source-to-normal-form theorem; no Keller applicability for Q_sh; no PLAN,
proof-graph, or JC2 claim.

## Reproducibility

Base commit: c8cebf26fc7aad20590a7df24eae6c2c629856d1

Frozen inputs:

~~~text
85-q3-repeated-profile-closure.md
sha256 cfddac04396cb877334d42d1aeff22e2b4c35a6c0044d97fdc922dfe8cf924b2
93-q3-repeated-profile-closure-luna-review.md
sha256 59b3686ac5d608a18b1a0f487282a5b9576c9446743d86e64c7bd7da22b9d00e
~~~

Checker:

~~~text
python3 research/r30-general-polar-rules/check_q3_collision_lower_rows.py
sha256 e9fe4847015335af32d7e233a70ff983826b9e97a36e3b082af2c8083039f9f0
~~~

Observed output:

~~~text
PASS exact opposite-chart recurrence C_n for n=0,1,2
PASS collision [6]/[4,2] common-power bands solve C0,C1,C2 at m=2,4,6
PASS native-supported Q=P^(m/2) shadows vanish in every opposite row
PASS advertised-box degree drop and even-scale gcd boundary
scope: non-Keller shadow/lower rows only; no collision closure or source bridge
~~~
