# Discharging the generic-fibre constant-field input

Decision: FOLLOW THROUGH. Status: AUTHOR PROOF, independent review pending.
This strengthens 06a: its component/constant-field hypothesis is proved here
for every polynomial Keller pair. The remaining geometric target is ONLY
the vanishing of the complete finite-value boundary ramification budget.
This is a reconstructed standard-type argument, not a novelty claim for
generic-fibre irreducibility.

## Theorem

Let P,Q in C[x,y] with J(P,Q)=kappa!=0. Then K=C(P) is relatively
algebraically closed in L=C(x,y). The smooth P-generic fibre is geometrically
integral. Consequently, if its invariant B_fin(Q) from 06a is zero, the
plane pair has all four polynomial inverse identities.

## 1. The relative algebraic closure is finite

P,Q are algebraically independent. Since L and C(P,Q)=K(Q) have the same
finite transcendence degree and L is finitely generated, L/K(Q) is finite.
Let K0 be the relative algebraic closure of K in L. For every finite
subextension E/K of K0/K, Q is transcendental over E and

    [E(Q):K(Q)]=[E:K] <= [L:K(Q)].

The possible integer degrees are bounded. Choose E with maximal degree;
any further algebraic element would generate a strictly larger finite
subextension unless it already belonged to E. Hence K0=E is finite over K.
It is separable because the characteristic is zero.

## 2. Its integral model is a normal affine curve inside the plane ring

Let A=C[P] and let R be its integral closure in K0. We spell out finiteness
rather than assume an unproved global normalization property. By the
primitive element theorem choose theta generating K0/K; after multiplication
by a nonzero element of A, theta is integral over A. The A-span of
1,theta,...,theta^(e-1) is a full lattice in K0, with nondegenerate trace
pairing. Every r in R has Tr(r theta^j) in A: the trace is integral over A
and lies in K, while A is integrally closed. Therefore R lies in the trace
dual of that full lattice, a finite free fractional A-lattice. As A is
Noetherian, R is finite over A.

Every r in R is integral over A and hence over B=C[x,y], since its same
monic equation has coefficients in B. As r belongs to L=Frac B and B is
normal, r belongs to B. Thus

    A subset R subset B,

and R is a finitely generated normal C-domain of dimension one. Its
fraction field is K0.

## 3. A normal affine curve dominated by A^1 is A^1 here

Choose an affine line in A^2 on which P is nonconstant. Restriction gives
an injective homomorphism R -> C[t]. Indeed its kernel is prime; a nonzero
prime in the one-dimensional finitely generated domain R would have
zero-dimensional quotient and hence constant image over C, contradicting
the choice of P.

Thus A^1 maps dominantly to C0=Spec R. Let X0 be its smooth projective
completion. The morphism extends to a nonconstant finite P^1 -> X0.
Riemann-Hurwitz forces genus X0=0. Every boundary point of X0\C0 has a
preimage, and all such preimages lie at the single point infinity of P^1.
Therefore there is at most one boundary point. There is at least one,
since C0 has the nonconstant function P and is affine. Over C a smooth
projective genus-zero curve is P^1. Hence

    R=C[z]

for a polynomial z in B.

These curve arguments are the same checked ingredients as in file 06:
proper-curve extension/completion, Riemann-Hurwitz, and the genus-zero
characterization in Stacks tags 0BXX, 0C1B, 0C6L.

## 4. The Keller identity kills every nontrivial finite factor

Write P=h(z) since P belongs to R. Then

    kappa=J(P,Q)=h'(z) J(z,Q).

Both factors are polynomials in x,y. Their product is a nonzero constant,
so h'(z) is a nonzero constant. Because z is nonconstant, h has degree one.
It follows that

    R=C[P], K0=C(P)=K.                                  (1)

This rules out the extra generic constant-field degree without assuming
local nilpotence, H9, H10, or a one-chart coverage theorem.

## 5. Geometric connectedness and degree comparison

The P-generic fibre C is smooth by the Keller gradient identity. Let X/K
be its smooth projective completion (characteristic zero). Its ring of
global functions is a finite algebraic field extension of K inside L, so
by (1) it is K. For any algebraic closure Kbar, flat base change gives

    H^0(X_Kbar,O)=H^0(X,O) tensor_K Kbar=Kbar.

For H^0 this base change follows directly from a finite affine Cech cover
and flatness; no higher-cohomology base-change theorem is needed. Therefore
X_Kbar is connected. It is smooth, so distinct irreducible components
would be disjoint; hence it is integral. Its dense affine open C_Kbar is
also integral.

The degree of the morphism Q:X -> P^1_K is [L:K(Q)], and is unchanged by
this field extension. Thus the degree d used in 06a on the geometric
completion is the full plane-map function-field degree, not merely the
degree on one of several missing components.

## 6. Updated terminal geometric target

By 06a,

    B_fin(Q)=2g-2+d+r.

This file now proves, for every polynomial Keller pair,

    B_fin(Q)=0  => d=1 => C(x,y)=C(P,Q)
                => C[x,y]=C[P,Q]
                => all four polynomial inverse identities.

The last two arrows are proved explicitly in 06a. Conversely a polynomial
automorphism has generic fibre A^1 with Q a coordinate, so B_fin=0.
Therefore the complete-boundary vanishing statement is an exact universal
JC2 criterion in this setting, not merely a criterion assuming genus zero.

The NOT YET PROVED arrow is that the exact globally marked H6/H9/U1 source
constraints force B_fin=0. No local-to-all-places identification is asserted.
Equations (1) and the geometric-integrality argument discharge only the
component caveat previously retained in 06 and 06a.
