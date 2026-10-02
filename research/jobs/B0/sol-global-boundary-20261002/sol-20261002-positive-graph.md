# Entire-pencil graph reduction: ramified infinity escape is necessary

2 October 2026. Exact reduction and precise block; no all-positive theorem
or all-hypothesis counterexample. Independent mathematical review pending.

## Frozen input

Controller base and independently observed HEAD:
`1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full `git diff --binary HEAD` snapshot at this task's start is empty, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The snapshot is `/tmp/jc2-positive-graph/input.patch`; the relevant input
packets are untracked and therefore frozen separately by content hashes:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `source-global-sol-20261002/euler-family/sol-20261002-all-positive-proof.md`:
  `fb0a52c7a3b99c501a957bb1b33c00f968e7783e4b7712a59003a8903659a383`.
- `source-global-sol-20261002/euler-family/sol-20261002-bounded-outcome.md`:
  `5699daa29a4b9205f09b0758e2dc02bbcd65af93aa2f2e772647f40a13b06d02`.

All computations are exact over Q; the generic-fibre arguments are over C.
No degree cutoff, modular inference, solver, cluster, or protected host is used.

## Literal source and saturation

Let E=A partial_x+B partial_y be polynomial on the whole C², with
div(E)=c=r+s, fixed coprime integers 1<r<s, finite nonempty zero set Z,
and EVERY zero nondegenerate with eigenvalues r,s. Let H=F/G be reduced
and primitive, so its complete generic fibre is connected.

Put Omega=dx wedge dy. The source equations are

    i_E Omega=h dH,    dh wedge dH=c Omega,    E(h)=c h.

The saturated pencil kernel uses

    W=(G F_y-F G_y, F G_x-G F_x),
    d=gcd(G F_y-F G_y, G F_x-F G_x).

The second component of W must have the displayed negative-gradient sign;
the gcd is insensitive to this sign. Finite zeros imply E=lambda W/d
with lambda a nonzero constant, as in the frozen source reduction.
No singularities introduced or removed by replacing E with W are used.
In particular, this packet studies the actual time field E and its h.

## Full resolved graph

Resolve the rational map H on a smooth projective surface X obtained
from P² by point blowups, retaining the complete inverse image of the
line at infinity, all exceptional divisors over finite basepoints, and
all vertical special-member components. Resolve the union further if
needed to obtain a divisor graph. Write f:X -> P¹ for the resulting
morphism. For every horizontal component D put

    n_D=deg(f|D)>0,  a_D=ord_D(h),  m_D=ord_D(Omega).

Vertical components remain part of the graph; their intersection with
a generic complete fibre C is zero. No whole-member multiplicity is
replaced by a component multiplicity. Choose a generic value avoiding
all intersections, branch values, and exceptional members. Then C is
smooth and connected, with genus g, and meets D transversely in n_D
distinct points. Every infinity flag in this fibre is retained.

At any such horizontal generic point use H=z and a transverse coordinate
t. If a_D is nonzero, h=t^(a_D)u with u a unit, so

    dh wedge dH=t^(a_D-1)(a_D u+t u_t) dt wedge dz,
    m_D=a_D-1.                                      (1)

If a_D=0, let h0(z) be h restricted to D locally. It is finite and
nonzero at the chosen generic point. Write

    h=h0(z)+t^(e_D)u,  e_D>=1,  u a unit.

The first transverse exponent is finite because dh wedge dH is nonzero.
Then

    m_D=e_D-1>=0.                                   (2)

This is a local expansion near each generic point of D; h0 need not
descend globally through f|D. Thus no degree-one dicritical assumption
is present. On C, (2) gives a finite-time boundary exit; it is ramified
exactly when m_D>=1. At m_D=0 it is an unramified exit.

Over each finite positive node, retain every generic local cusp branch.
The frozen local argument gives a_D=c and m_D=c-1 on its horizontal
flags. If b_z is their total degree, then b_z>=1. Set

    N=sum_(z in Z) b_z >= |Z|.

No b_z=1 claim or local exceptional-value alignment is used.

## Canonical and principal intersection identities

Because div(Omega) represents K_X and C²=0, adjunction gives

    sum_horizontal m_D n_D = K_X.C = 2g-2.            (3)

Because div(h) is principal,

    sum_horizontal a_D n_D = 0.                     (4)

Divisorial support of h in the affine plane lies in special members;
on the chosen generic affine fibre h is finite and nonzero. Thus (3)
and (4) include every contributing horizontal component, while the
retained vertical components have zero intersection contribution.
Equation (4) and the positive contribution cN force at least one
negative-order infinity flag. No infinity sign was assumed beforehand.

Define the complete logarithmic-pole count and ramified-exit count

    P=sum_(a_D!=0) n_D,
    R=sum_(a_D=0) m_D n_D = sum_(a_D=0)(e_D-1)n_D.

Subtracting (4) from (3) using (1)-(2) yields exactly

    R=P+2g-2.                                      (5)

Here R counts zeros of theta=dh/(c h) at finite-nonzero-h infinity
flags, with their orders. Unramified exits contribute zero to R.
The finite positive flags and at least one negative infinity flag give

    P>=N+1,       R>=N-1+2g>=|Z|-1+2g.              (6)

Consequently, TWO positive affine zeros force at least one RAMIFIED
finite-nonzero-h infinity exit. This sharpens the required bridge:
excluding all finite-time exits is stronger than needed for the node
bound. Equations (3)-(5) are the old leaf budgets expressed on the full
graph, not an independent obstruction stronger than those budgets.

If R=0, then P=2-2g and P>=N+1>=2. Hence g=0, N=1, |Z|=1,
the unique b_z is one, and exactly one infinity flag has nonzero order
of h. Its order is -c. On C=P¹, choose t with the finite node at zero
and that negative flag at infinity: h=constant*t^c. Additional infinity
flags can exist, but all are unramified finite-nonzero-h exits.

## Exact excluded-hypothesis graph control

The polynomial field

    E=(x³-x) partial_x+(6-3x²)y partial_y

has divergence 5 and rational first integral

    H=x^12 y²/(x²-1)³,
    h=(x²-1)^4/(2x^11 y).

Its zero set is exactly (-1,0),(0,0),(1,0). The two outer zeros have
eigenvalues (2,3); the middle zero has eigenvalues (-1,6). Thus this is
NOT an all-hypothesis falsifier. It violates EVERY-zero positivity.
The generic fibre is irreducible: (x²-1)³/x^12 is nonsquare in C(x),
so y²=k(x²-1)³/x^12 is irreducible for k nonzero.

Its normalization is the smooth projective conic

    z²=k(x²-1),    z=x^6 y/(x²-1),
    h=(x²-1)³/(2x^5 z).

The complete generic fibre has these six omitted flags:

- x=+1,-1, z=0: the two finite positive nodes, each a=5,m=4.
- x=0, z=+sqrt(-k),-sqrt(-k): two infinity flags, each a=-5,m=-6.
- x=infinity, z/x=+sqrt(k),-sqrt(k): two infinity flags, each a=0,m=1.

At the last flags put u=1/x and q²=k. Exactly,

    h=(1-u²)^(5/2)/(2q)
      =1/(2q)-5u²/(4q)+O(u^4),

so e=2. Here g=0, P=4 and R=2, giving R=P-2 exactly. The affine saddle
lies on the regular pencil value H=0 and is not a generic-fibre flag.
The infinity chart u=1/x, w=x³y makes this source realization explicit:

    Omega=-u du wedge dw,     H=w²/(1-u²)³,
    h=(1-u²)^4/(2w),          E=(-u^-1+u)partial_u+3w partial_w.

At u=0,w nonzero, Omega has order one, h is a unit, and H varies
nontrivially along the infinity divisor. The time field has a pole.
This demonstrates that positive node flags and ramified infinity exits
can coexist for a polynomial time field, while isolating the excluded
affine saddle hypothesis. It is not a synthetic all-positive source.

An exact SymPy check verifies divergence, E(H)=0, E(h)=5h, J(h,H)=5,
the gcd saturation, all three eigenpairs, and the displayed expansion.
Executable `/tmp/jc2-positive-graph/control.py`, SHA-256
`9155c53b1dde447b44db48e5b5bc45ad4bea9ac4a8461d6f412d633b25ef70b8`.
The formula checks are supplemented by the explicit zero classification,
irreducibility argument, and all-flags conic normalization above.

## First gap and bounded outcome

The unresolved producer is precisely:

    ALL finite affine zeros are positive nodes
    => there is no horizontal infinity D with a_D=0 and m_D>=1.

The volume-order graph alone does not prove this. Starting with
m=-3 on the P² infinity line, blowup recurrence gives m_new=m+1
at a smooth divisor point and m_new=m1+m2+1 at a crossing. Repeated
smooth blowups can therefore produce nonnegative, and then positive,
volume orders over infinity. Whether a component of that order is an
actual horizontal finite-h exit depends on the source pencil and E;
the recurrence supplies no all-positive exclusion. The control proves
such ramified exits can be realized when an affine saddle is admitted.

An exact all-positive theorem excluding only the ramified exits would
complete the at-most-one conclusion by (6), without a completeness
theorem and without excluding unramified exits. No such exclusion is
proved here. No fresh independent review or controller promotion is
claimed; no shared state, commit, or push was performed.
