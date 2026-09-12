# Marked endpoint factors do not divide gcd-root digits

12 September 2026. PROVED HERE / EXACT HOSTILE CONTROL. Original unrestricted
JC2 remains OPEN.

The marked-factor condition on a reconstructed proper-power endpoint does not
imply coefficientwise marked-factor divisibility of its canonical gcd-root
digits. The obstruction is an exact cancellation between the lower digits.

## Exact family

Fix `beta >= 3`, put `d=3`, `Delta=1`, and take the endpoint root

    H(w) = w^beta + w.

Use the canonical cubic-root expansion

    G(w) = H(w)^3 + G_1(w) H(w) + G_0(w),
    G_1(w) = 1,
    G_0(w) = -w.

Since `H-w=w^beta`, this is exactly

    G(w) = H(w)^3 + w^beta.

Both terms are divisible by `w^3`, and in fact

    G(w) = w^3 ((1+w^(beta-1))^3 + w^(beta-3)).

The quotient has degree `3(beta-1)`. Hence this realizes the marked form

    G(w) = (w-kappa)^(Delta*d) E(w)

with `kappa=0` and `deg(E)=3(beta-1)`, while `deg(G)=3 beta`.

The canonical digit bounds also hold: `deg(G_1)=0<beta` and
`deg(G_0)=1<beta`. But the proposed coefficientwise consequences fail:

    w^2 does not divide G_1=1,
    w^3 does not divide G_0=-w.

The missing powers are supplied only after recombining the digits:

    G_1 H + G_0 = H-w = w^beta.

## Divisibility does not imply digit vanishing

Even if a separate argument establishes the marked divisibility of an
individual digit, its degree bound does not generally force that digit to be
zero. Fix `beta>d>=2`, take `Delta=1`, and use the monomial root

    H(w)=w^beta,
    G(w)=H(w)^d+w^d=w^d(w^(d*(beta-1))+1).

The canonical digits are `G_0=w^d` and `G_j=0` for `1<=j<=d-2`. Thus
`w^(Delta*d)` divides the nonzero digit `G_0`, while `deg(G_0)=d<beta`.
The endpoint is primitive: the nonzero roots of
`w^(d*(beta-1))+1` are simple, so the gcd of all root multiplicities is one.
This is therefore not repaired by imposing primitivity. A plane realization
with `F(X,Y)=Y^d((XY)^(d*(beta-1))+1)` and `(P,Q)=(F^a,F^b)` has zero
Jacobian; it is a control of the inference, not a Keller counterexample.

## Scope

This refutes the bridge

    marked factor in G
      => (w-kappa)^(Delta*(d-j)) divides G_j for every digit j.

It does not refute gcd-root compression, the full carry-corrected endpoint
image, the source-root action, or original-plane polynomial descent. It shows
that any endpoint producer must retain aggregate H-adic carry/cancellation
relations; one-end marked-factor valuation cannot be applied digit by digit.
