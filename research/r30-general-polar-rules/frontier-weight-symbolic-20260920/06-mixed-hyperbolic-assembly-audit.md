# Audit of the claimed mixed-hyperbolic terminal assembly

20 September 2026. **AUTHOR-AUDIT / TERMINAL CLAIM REJECTED.**
Base inspected before integration: `main@ee6ca404bef983566150056772d29847c46cabbb`.

The proposed Theorems 5--8 do not yet exclude every mixed-hyperbolic
proper-power edge. The exact assembly identity is valid and useful, but the
passage from its first Hamiltonian layer to a contradiction contains a
non-saturation gap. Consequently the claimed reduction of JC2 to same-sign
branches is not promoted.

## 1. Existing homogeneous input

For
[
w(x)=-a,qquad w(y)=b,qquad a,b>0,quad(a,b)=1,
]
the already recorded hyperbolic no-mate theorem is valid:

if (H) is homogeneous and
[
J(H,R)inmathbf C^	imes,
]
then (H) is, up to scalar, (x) or (y).

The proof must retain the possible (T^k)-cancellation edge before concluding
that the monomial prefactor has exponent zero; the abbreviated restatement in
the proposed terminal note is not the canonical proof.

Also, for homogeneous (J(F,G)=0), the common-power conclusion is automatic
only in the nonzero-weight sector. At weight zero one merely has
[
F,Ginmathbf C[x^by^a].
]
That sector remains separate.

## 2. Exact assembly identity is correct

Assume
[
P_0=alpha H^r,qquad Q_0=eta H^s,
]
and after exchanging the two components let
[
r>sge1,qquad k=r-s,qquad
gamma=rac{alpha r}{eta s}.
]

Put
[
T=Q-eta H^s,
]
[
K=P-alpha H^r-gamma H^kT.
]

Then direct expansion gives
[
oxed{
J(P,Q)
=
gamma k H^{k-1}T,J(H,T)
+
J(K,eta H^s+T).
}
	ag{2.1}
]

The first term is Hamiltonian:
[
gamma k H^{k-1}T,J(H,T)
=
J!left(
H,rac{gamma k}{2}H^{k-1}T^2
ight).
	ag{2.2}
]

This is a useful exact normal-form identity.

## 3. Central pieces of (T) must be peeled before choosing a transverse seed

The assertion that the lowest homogeneous piece (S) of (T) is
automatically transverse is false as stated.

A higher-weight piece of (Q-eta H^s) can still commute with (H), hence
can be a polynomial in (H) at the positive/nonzero-weight centralizer scope.
It is not absorbed into the single coefficient (eta H^s) unless its
exponent is exactly (s).

One may algebraically peel all such central homogeneous pieces before naming
the first transverse piece (S), but this peeling is not automatically a
legal target shear: a term (cH^m) is polynomially removable through (P)
only when the corresponding exponent is integral in the proper-power
semigroup.

This is the same fractional-power obstruction already isolated in the
proper-power residual lane.

## 4. (K_parallel) cannot be ignored

If
[
K=K_parallel+K_perp,
qquad
K_parallelinmathbf C[H,T],
]
then
[
J(K_parallel,eta H^s+T)
]
does not vanish in general.

Because both entries belong to (mathbf C[H,T]), it is indeed a polynomial
multiple of (J(H,T)), and hence may be rewritten as
[
J(H,R_parallel(H,T))
]
after polynomial integration in (T).

Thus the useful conclusion is:

> the first contribution coming entirely from the two-generator algebra
> (mathbf C[H,T]) is Hamiltonian with respect to (H).

But it may contribute at the same weight as the displayed trial term. It
cannot be dropped when isolating the first surviving layer.

The phrase "(K_parallel) maximal" is also not canonical without specifying
a graded vector-space complement to (mathbf C[H,T]).

## 5. The equal-weight cancellation contains the fatal gap

Even in the simplified situation where no additional (K_parallel) term
contributes, suppose the two first Hamiltonian pieces tie and a negative layer
vanishes. The proposed proof obtains
[
rac{gamma k}{2}H^{k-1}S^2
-
eta s H^{s-1}K_0
inmathbf C[H].
	ag{5.1}
]

It then concludes
[
K_0inmathbf C[H,S].
	ag{5.2}
]

This implication is false.

Equation (5.1) only shows that a multiple (H^{s-1}K_0) belongs to
(mathbf C[H,S]). The subalgebra (mathbf C[H,S]subsetmathbf C[x,y])
need not be saturated with respect to division by (H).

In particular
[
H^mKinmathbf C[H,S]
]
does not imply
[
Kinmathbf C[H,S].
]

This is exactly the kind of affine-pole / polynomial-membership distinction
which repeatedly appears in the RNS controls.

## 6. Exact homogeneous countercontrol to the saturation inference

Take the hyperbolic weight
[
w(x)=-1,qquad w(y)=1
]
and
[
H=x(1+xy).
]
Then (H) is homogeneous of weight (-1), multi-term, and not a proper
power.

Put
[
S=Hy.
]
Then
[
w(S)=0,qquad J(H,S)=H,J(H,y)
e0.
]

Take
[
(r,s)=(3,2),qquad
k=1,qquad
alpha=eta=1,qquad
gamma=rac32,
]
and define
[
K_0=rac38,Hy^2.
]

The two first Hamiltonian primitives satisfy
[
rac{gamma k}{2}H^{k-1}S^2
-
eta sH^{s-1}K_0
=
rac34S^2-rac34H^2y^2
=
0.
	ag{6.1}
]

Equivalently the first tied negative Jacobian layer cancels exactly.

However
[
K_0=rac38rac{S^2}{H}.
]

Since
[
J(H,S)
e0,
]
the polynomials (H,S) are algebraically independent, so
[
mathbf C[H,S]simeqmathbf C[U,V].
]
In this polynomial ring (U) does not divide (V^2). Therefore
[
oxed{
K_0
otinmathbf C[H,S].
}
]

Thus the exact implication used to contradict maximality of (K_parallel)
is false even with homogeneous polynomial data and a transverse (S).

For calibration, the corresponding finite pair
[
Q=H^2+Hy,
]
[
P=H^3+rac32H^2y+rac38Hy^2
]
has the first negative layer canceled exactly. A direct calculation gives
[
J(P,Q)
=
-rac38Hy^2,J(H,y),
]
so this is not a Keller pair. It is a control showing that one genuine
negative Hamiltonian cancellation can pass through an (H)-division and
create a new polynomial class outside (mathbf C[H,S]).

That is precisely the transition the proposed Theorem 7 failed to control.

## 7. What survives from the assembly argument

After peeling central pieces, let (S) be the first transverse homogeneous
piece of (T), and let (K_0) be the first relevant noncentral piece of the
remainder.

The first possible post-leading contributions have the weight ordering
recorded in the proposal:
[
A=
gamma kH^{k-1}S,J(H,S),
]
[
B=
-eta sH^{s-1}J(H,K_0),
]
while
[
J(K_0,S)
]
is heavier by the positive weight gap between (S) and (H^s).

Therefore the first layer is Hamiltonian with respect to (H), after also
including the contribution from any (mathbf C[H,T])-part.

If that layer occurs at weight zero, the no-mate theorem is terminal.

If it occurs at negative weight, however, its vanishing can produce a new
polynomial obtained only after division by a power of (H). The displayed
control proves that this new class need not lie in the old two-generator
subalgebra.

Hence the mixed-hyperbolic problem has returned to a finite generator
transition / saturation problem, not a completed theorem.

## 8. Theorem 8 is therefore not established

The claimed statement

[
	ext{opposite-sign values of two linear forms at a missing divisor}
Longrightarrow
	ext{contradiction}
]

depends on the unproved Theorem 7.

There is an additional zero-weight caveat: when the lowest homogeneous
weights of both components are zero, the leading pieces are arbitrary
polynomials in
[
x^by^a,
]
not automatically coprime pure powers of one primitive polynomial.

No promotion to "all mixed missing branches excluded" is justified.

The earlier valuation warning remains in force: a divisorial valuation need
not equal the monomial filtration merely because its values on (x,y) have
opposite signs. The unique-monomial (lambda=0) case can be compared
directly, but general multi-term cancellation at the valuation-zero parameter
must retain its residue data.

## 9. Same-sign sector is premature

Because the mixed proper-power chain is still open, the programme cannot yet
be reduced to branches on which every linear form blows up.

A same-sign attack may be pursued in parallel, but it is not the sole
remaining sector.

## 10. Exact live algebraic target

The sharp mixed-hyperbolic target is now:

[
oxed{
egin{array}{c}
	ext{classify finite negative Hamiltonian cancellations}\
	ext{under repeated ambient division by powers of }H,
end{array}
}
]

while preserving actual membership in (mathbf C[x,y]).

Equivalently, starting from a transverse seed (S), study the saturation
tower
[
mathbf C[H,S]
subset
left(mathbf C[H,S]:H^inftyight)capmathbf C[x,y].
]

A terminal theorem would show that a finite Keller cancellation chain cannot
keep producing new polynomial elements in this saturation without eventually

1. returning to (mathbf C[H,S]),
2. producing a polynomial Jacobian mate of (H), or
3. violating finite Newton support / original polynomial membership.

This is the precise place where the proposed proof fails.

**Verdict:** exact assembly identity retained; mixed-hyperbolic terminal
claim rejected; saturation/generator-transition remains red.
