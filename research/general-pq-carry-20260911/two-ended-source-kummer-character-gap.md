# Two-ended source/Kummer character-gap criterion

12 September 2026. AUTHOR PROOF with exact lattice replay; independent review
pending. Original unrestricted plane JC2 remains OPEN.

This is a conditional annihilation theorem for the missing Kummer projectors.
It makes the required global-tail hypothesis explicit rather than identifying
it with endpoint regularity.

## Statement

Fix beta,N >= 2 with gcd(alpha,beta)=1. On a normalized irreducible Kummer
component, let

    M = K(z)(Y),       Y^N = a(z^beta),
    tau(z) = epsilon*z,  tau(Y) = epsilon^kappa*Y,
    sigma(Y) = omega*Y,

where tau and sigma commute and omega is a primitive N-th root of unity. Let
T be source-invariant and let Pi_j(T) be its sigma-eigenspace projector for
1 <= j < N. Assume the endpoint places are unramified for Y, and write

    s0 = ord_0(Y),       sinf = ord_infinity(Y).

Suppose the complete projector has a finite Laurent form

    Pi_j(T) = Y^j * sum_{k=L_j}^{U_j} c_(j,k) z^k,

and has affine endpoint pole budgets b0 and binf. Then valuation gives

    L_j = -b0 - j*s0,
    U_j =  binf + j*sinf,

as outer bounds, while source invariance gives

    k + kappa*j = 0 mod beta.

Therefore Pi_j(T)=0 whenever the integer interval [L_j,U_j] contains no
integer in that residue class. If this holds for every j != 0, then T is
Kummer-invariant on the component.

The proof is componentwise: Kummer eigenspace decomposition gives
Pi_j(T)=Y^j h_j(z), endpoint valuations bound the Laurent support of h_j, and
the source action removes all residue classes except k = -kappa*j mod beta.

## Frontier effect and exact missing premise

This criterion supplies a concrete two-ended character-gap mechanism. The
unsupported implication is earlier:

    canonical tail + source-compatible digits + both endpoints
    => complete T has finite Laurent projectors with the stated global budgets.

The actual tail may be rational or infinite, have affine/vertical poles, or
meet singular zero-resultant components. The cusp and endpoint-pole controls
in this directory show that endpoint regularity, conductor membership, and
source invariance alone do not establish the finite-support/pole-budget input.
Original-plane descent additionally requires identifying the simultaneous fixed
field with Frac(C[x,y]) and proving affine regularity.

Replay: `check_two_ended_source_kummer_character_gap.py`.
