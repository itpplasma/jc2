# Luna Max review: B0 equilibrium route

Reviewer: Luna Max, 20 September 2026. Frozen base:
f0ead91fb8409a61f6fd9f396e3f7a421c8c1558 (repository base recorded before
the next main synchronization).

Reviewed packet and controls:

- packet: `research/unblock-round-20260920/packets/P-S11-B0-bezout.md`
- identity checker: `97656dd0d4951ad649e2f26b3cd2ae7f01f51718078e1f53c8d5ffce9dd63edc`
- infinity checker: `96bc03fd4699526ecea0b686ccbada8e29c2d2a7182c2e88a4c03d6102db2619`
- top-form checker: `2fced1cdc53907b9347c4f76d125ae0174ebf1db5904d17f7e85f1ad489274e4`

## Verdict

**PASS WITH SCOPE; route closed as a non-new mechanism.** The packet correctly
proves the canonical eigenfield identities and shows that the equilibrium
Bezout count is exactly the raw fibre/escape count in a different coordinate
presentation. It supplies no independent inequality and no JC2 exclusion.

## Independent reconstruction

For any Keller pair and any scalars `r,s`, define

    A = r Q_y P - s P_y Q,
    B = s P_x Q - r Q_x P,
    X = A d_x + B d_y.

Direct substitution gives `X(P)=rP`, `X(Q)=sQ`, and
`div X=r+s`. The closed polynomial one-form
`-B dx+(A-(r+s)x)dy` has a polynomial primitive `S`, so

    S_x = -B,    S_y+(r+s)x=A.

The matrix taking `(P,Q)` to `(A,B)` has determinant `rs J`; for `rs != 0`
it is invertible over the polynomial ring. Hence

    (S_x, S_y+(r+s)x) = (P,Q).

Differentiating the eigen-equations modulo `(P,Q)` gives the Hessian identity
`det Hess(S)-(r+s)S_xy = rs mod (P,Q)`. Thus a finite equilibrium violating
that identity cannot occur for a Keller pair; the proposed alternative is
vacuous.

For the finite normalization of the target, normality in dimension two gives
the finite module Cohen--Macaulay, and the regular target ring plus
Auslander--Buchsbaum makes it finite flat of rank `mu`. Every affine point of
a Keller fibre is etale and contributes length one; the missing part of the
finite fibre has length `E_0(t)`. Therefore

    |F^{-1}(t)| = mu-E_0(t).

For a reduced Keller fibre, projective Bezout gives

    |F^{-1}(t)| = deg(P)deg(Q)-I_inf(P-a_0,Q-b_0).

The eigenfield pair cuts out the same finite scheme, so its analogous Bezout
identity is algebraically equivalent to this one. Any target-dependent degree
change in the resonant eigenfield case must be tracked separately; it cannot
be used to claim a target-invariant bound.

The leading-form calculation is also correct: away from resonance the two
eigenfield leading forms share the factor `h^(ka+kb-1)` and are proportional to
`(h_x,h_y)`. This identifies infinity support, not the Puiseux intersection
multiplicities needed for a new obstruction.

## Controls

All three exact scripts exit zero. The controls include Keller automorphisms,
non-Keller maps, a reduced quasi-finite escape family, a nonreduced fibre, and
the resonant degree-change mutation. They verify the identities and the raw
Bezout count; they do not instantiate a nontrivial Keller counterexample.

## Boundary

The flatness and Bezout arguments use the stated finite-normalization,
characteristic-zero, and reduced/etale hypotheses. Classical degree and
nonproperness inputs retain their repository literature scope. The first
unsupported step is precisely a source-faithful bound on the raw infinity
intersection (or equivalently on `E_0`) from full RNS/Puiseux data. Reusing the
eigenfield equations alone would restate `(ESC)/(E1)`, so this route is closed
unless a genuinely new infinity estimate is supplied.

Promotion: **INDEPENDENT-PASS-WITH-SCOPE** for
`UNBLOCK_20260920_B0_EQUILIBRIUM_ROUTE_CLOSED`.
