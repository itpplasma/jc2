# Predictions before the integrating-factor checker

Date: 2026-09-16. Status: frozen predictions only.

P1. In straightened contact coordinates

    eta := beta G dF-alpha F dG = C T^S dZ,

while intrinsically `eta=D(nQ dP-mP dQ)` and

    eta/(FG) = -D d log(zeta),  zeta=G^m/F^n.

P2. The normalized integrating factor

    mu_* = T^-S = h(Z)k(Z)/(FG)

makes `mu_* eta=C dZ` exact and has normalized leading coefficient one at
the terminal branch.

P3. Exactness alone is not selective.  For every nonzero integer q,

    mu_q=zeta^q/(FG)

is a rational exact integrating factor with

    mu_q eta=-(D/q) d(zeta^q).

The q=0 member `1/(FG)` is closed but logarithmic.

P4. Under the closed-invariant-field input `L^V=C(zeta)`, every rational
weight `-(m+n)` eigenfunction is `f(zeta)/(PQ)`.  Matching the normalized
terminal leading coefficient of `T^-S` would require

    f(psi(z))=h(z)k(z).

The mixed fibre over `Lambda=psi(infinity)` makes this impossible: `hk` has a
pole at infinity and is finite at the finite simple point over the same
Lambda.

P5. Therefore neither closedness nor exactness of the polynomial one-form can
replace the nonsymmetric branch-selection theorem.  The checker will not
claim H9/H10 closure from these identities.
