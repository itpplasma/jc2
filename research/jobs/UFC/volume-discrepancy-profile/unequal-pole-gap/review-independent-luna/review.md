# Independent Luna audit: unequal-pole endpoint

Audit date: 2026-09-26. Frozen base: `90750cb369d9e131233f9229550251d90884e213`.

## Verdict

**PASS WITH SCOPE.** The endpoint exclusion is valid under the stated source hypotheses, including (P|_E) finite-valued and nonconstant. Equality (A_E=M+\rho) forces the divisorial valuation to be monomial in the regular parameters ((u,\xi)), with primitive weights ((M,\rho)). Distinct monomials of equal weight have distinct powers of a transcendental residue, so no lowest-weight cancellation can make a nonconstant (P\in\mathbb C[x,y]) have nonnegative valuation. This contradicts finite nonconstant restriction to (E). The exact identity then gives strict (A_E>M+\rho), hence (q-M<\beta), and integrality gives (q-M\le\beta-1).

There is one literal overstatement in the result: “every nonzero polynomial” includes nonzero constants, whose valuation is zero. Replace it by “every nonconstant polynomial” (or retain “nonzero” while separately excluding constants). This does not affect the contradiction because the hypothesis that (P|_E) is nonconstant already implies (P) is nonconstant. No invalid bridge remains in the endpoint argument after that wording correction.

## Independent reconstruction

In the ((x))-chart, (u=1/x) and (\xi=y/x), since the center has (c=0). Thus (v_E(u)=M), (v_E(\xi)=\rho=M-\beta>0), and
\[
q-M=\beta\iff A_E=2M-\beta=M+\rho
\]
by (q=3M-A_E). The surface inequality follows by writing (u=s^M U), (\xi=s^\rho V) at the generic point of (E): the order of (du\wedge d\xi) is at least (M+\rho-1). Along the point-blowup sequence, blowing up a corner of the two boundary axes adds their valuations and log discrepancies, preserving excess (A-v(u)-v(\xi)); blowing up on only one boundary component raises that excess by one. Hence zero excess forces only corner blowups. This is the toric/monomial divisorial valuation for primitive weights ((M,\rho)).

For a monomial (x^iy^j=u^{-(i+j)}\xi^j), its value is
\[
-iM-j(M-\rho)=-iM-j\beta.
\]
Every nonconstant monomial therefore has negative value. Among monomials of a common value, exponent differences satisfy (M\Delta i+\beta\Delta j=0). Since \(\gcd(M,\beta)=\gcd(M,\rho)=1\), these differences are integer multiples of ((\beta,-M)); the corresponding ratios are distinct powers of (u^\rho/\xi^M). For the toric divisorial valuation this is a transcendental residue parameter, so a nontrivial finite linear combination of those initial monomials cannot vanish. Thus each nonconstant polynomial has valuation equal to the minimum of the values of its monomials, which is strictly negative. A finite nonconstant (P|_E) instead requires (v_E(P)=0), giving the contradiction.

The review verifies only this endpoint exclusion for (0<\beta<M). It supplies no exclusion of the remaining positive gaps, constructs no valuation realizing one, and makes no UFC_SIGN or graph-status claim.
