# Legal target descent and the exact remaining coverage problem

21 September 2026. GPT-6 Astra Pro. AUTHOR derivation; independent review pending.
Companion to the CI and WH restricted chart-integrality theorems. The leading-coefficient argument is classical in character; no novelty claim is made.

## 1. An exact target operation supplied by the equation

Let A,B in C[c,u] have nonzero Jacobian rho(u). Write

    d=deg_c A>=1, N=deg_c B>=1,
    a(u)=lc_c(A), b(u)=lc_c(B).

The coefficient of c^(d+N-1) in the Jacobian is zero, so

    d a b' - N a' b=0.                                  (1)

If N=m d for an integer m>=1, equation (1) says

    (b/a^m)'=0,       b/a^m=lambda in C*.

Therefore

    B_new=B-lambda A^m                                  (2)

has STRICTLY smaller c-degree than B. Equation (2) is an actual polynomial TARGET automorphism, not a rational operation on the chart: its inverse adds lambda A^m. It leaves the Jacobian unchanged.

If A=P o theta and B=Q o theta for the original polynomial source, it is exactly Q_new=Q-lambda P^m in C[x,y]. The target subring and the source field extension are unchanged. No membership theorem for a separately constructed approximate root is needed.

## 2. Finite descent, with a limited stopping guarantee

Whenever one positive c-degree divides the other, apply (2) or its symmetric version. The sum of the two nonnegative c-degrees strictly decreases. A component cannot become constant in BOTH variables because the Jacobian remains nonzero. A component of c-degree zero is allowed and is already covered by CI.

Thus this process terminates without a numerical degree cutoff. At any step, either component satisfying (AD), or the pair satisfying the exact weighted-homogeneous hypothesis (possibly after target constants are subtracted), is excluded by CI/RL or WH/RL when the retained-source polynomiality is present.

If neither exclusion applies and no further divisibility move is available, the process stops at positive degrees neither of which divides the other. CI rules out a surviving degree 1 or 2, so the purely algebraic residual has both c-degrees at least three. This is a necessary residual description, not evidence that the smallest numerical pairs are genuinely open after all other literature or repository exclusions.

A target degree need not decrease in total (c,u)-degree. Termination uses c-degree alone. The transformation stays a polynomial target automorphism regardless of that distinction.

## 3. What can and cannot be concluded from the leading coefficients

Without divisibility, let g=gcd(d,N). The same equation (1) implies

    a=alpha h^(d/g),    b=beta h^(N/g),
    h in C[u], alpha,beta in C*.

Indeed at each irreducible factor of a or b, (1) gives d ord(b)=N ord(a). Unique factorization gives the stated powers and common polynomial h. This determines leading COEFFICIENTS, not the entire polynomials A,B.

It does not assert that A or B is an exact power, has fixed transverse critical values, satisfies (AD), or becomes weighted homogeneous. It does not permit subtraction of H^m for an independently computed H outside C[A,B]. This is the exact point at which R24's approximate-root distinction remains binding.

For example, A=c^3+u^M c+u agrees with the separated c^3+u to arbitrarily high finite u-order as M grows, but A_u has the nonzero transverse variation M u^(M-1)c. That variation is not removed by saying the leading root is c. This example has no asserted Keller mate and is a control of the finite-prefix implication only.

## 4. Concrete successful reductions

The weighted-homogeneous pair

    A=c^3+3c u^2,       B0=c^4+4c^2 u^2+2u^4

has J=24u^5. For B=B0+A^2+2A, the degrees (3,6) supply the leading-degree shear removing A^2; the explicitly known lower shear removing 2A is also a legal target automorphism, but is not discovered by the divisibility algorithm. Together they recover B0 and the WH exclusion. Neither A nor B0 meets (AD), so the WH branch is genuinely useful after descent.

The pair

    A=c^3+u c,         B0=c^2+(2/3)u

has J=(2/3)u. Its A fails (AD), while B0 is quadratic and is covered by CI. Starting with B=B0+A^3+A, the exact leading-coefficient descent recovers that certificate; it never needs a non-polynomial root.

These are polynomial CHART controls. Their same-source retained polynomial extension is excluded by the theorems, so they are not polynomial Keller counterexamples.

## 5. First unresolved implication

There is NO proof here that every actual chart reaches (AD), exact weighted homogeneity, or another reviewed exclusion after legal target transformations. Establishing that reduction is a genuine source-global classification/descent problem. The finite algorithm proves termination of the moves it knows, not existence of a move at every surviving pair.

Likewise, a local analytic normal form near a missing point does not put the entire chart pair in either restricted class; its change of coordinates may destroy the original retained-line extension. Multiple-prime and singular-normalizer sources also require their own exact chart adapter or a direct trace argument.

Accordingly, the unrestricted first-trace regularity / trace-kernel annihilation / source-coverage arrows remain OPEN. Packets 01--03 provide two proved-at-author-level exclusion mechanisms and a terminating legal way to expose them when available; they do not finish Route A or JC2.
