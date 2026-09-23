# A Keller cubic need not have square discriminant

23 September 2026. AUTHOR-PROOF. This is a control for the general cubic-fibre
step proposed in FA/13 §5(2), not a row-8c source or a counterexample to JC2.

Let `(f,u)` be global polynomial coordinates and set

    P=f+u^3+u,       Q=u.

The Jacobian in these coordinates is

    J(P,Q)=(partial_f P)(partial_u Q)-(partial_u P)(partial_f Q)=1.

The pair is in fact a polynomial automorphism: for target coordinates
`(p,q)`, its inverse is `(f,u)=(p-q^3-q,q)`. Direct substitution verifies
both source and target compositions, hence all four inverse identities.

Over `K=C(f,t)`, the generic fibre polynomial in `u` is

    P-t=u^3+u+(f-t).

The monic cubic discriminant formula gives

    disc_u(P-t)=-4-27(f-t)^2.

This is not a constant times a square in `K`: as a polynomial in
`v=f-t` it has two distinct simple roots over `C`, so its valuation
at either root is odd. In particular `disc_u(P)=-4-27f^2` is nonsquare
in `C(f)` as well. This is an exact characteristic-zero argument; no
finite search or CAS premise is involved.

Thus the proposed implication "a cubic output with a polynomial Keller
mate forces its `u`-discriminant to be a square up to constants" is false
even for an invertible plane Keller pair. It retires only that general
discriminant-square step in FA/13's cubic-QK proposal. The example has no
marked row-8c source, E1/N valuations or same-missing-prime condition;
additional such hypotheses could support a different cubic theorem.

Carrier: the original global affine plane. Information beyond non-Keller
controls: both the constant Jacobian and an explicit polynomial inverse.
Consumer: FA/13 §5(2)'s proposed general cubic-fibre lemma. First checkpoint:
the displayed Jacobian, inverse and odd discriminant valuations. Owner:
root coordinator. Unrestricted JC2 and the residual marked cubic row 8c
sector remain OPEN.
