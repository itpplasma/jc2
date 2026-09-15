# R10-03 independent hostile review: frozen theorem and first confirmed gap

Date: 2026-09-15. Reviewer/repair worker: GPT-6 Astra Pro.
Status: OPEN review; no project promotion. Decision: **PIVOT**.

## Immutable source pins

- Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
- Reviewed R9-03 branch: `worker/r9-03-h9-boundaries-20260915`, head `a9400014f73d18326f96d9732910dd9bc56013e8`.
- Inspected R9-02 branch: `worker/r9-02-h9-contact-20260915`, head `90b413c3fbcad576d95563d969e427add228a574`.
- This branch: `worker/r10-03-review-r9-03-boundaries-20260915`, created from the base main SHA. No other branch is edited.

All GitHub reads and writes use the GitHub connector. The reviewed author's checker is not an independent review. Finite computation will be a regression/falsifier only.

## Exact target extracted in independent notation

Let P,Q in C[x,y] be an actual pair satisfying every prescribed H6 polynomial-image, support/rectangle, two-face, normalization and coefficient-zero equation, and J(P,Q)=kappa != 0. Retain the chosen H6/translated-chart map, its inverse exponent restrictions, all deck data, and the complete actual U1 opposite-end record. These marks are hypotheses on the WHOLE pair, not on a locally completed face.

In the H6 spectral chart x=c+u t^rho, y=t^(-h), suppose rho>h>=1, gcd(rho,h)=1, p=rho-h-1>=0, and the finite Laurent pullbacks have common top rows

    F=M(u)^m t^(mW)+lower_t,
    G=M(u)^n t^(nW)+lower_t,
    J_(u,t)(F,G)=-h*kappa*t^p,

up to specified nonzero top scalars, with coprime integers 1<m<n, W>0 and the actual nonconstant H6 face polynomial M. For the unshifted H6 description M=u^r0 product_i(u^h-lambda_i)^e_i, lambda_i!=0, e_i>=1, W=rho*r0-h*s0, 0<=s0<r0; there is at least one nonzero root. The translated bridge retains its own exact marks; it does not replace the opposite-end record by a guess.

For ANY initially selected root alpha of M, set E=ord_alpha M and Z=(p+1)E-W. No sign is imposed on Z, no squarefreeness on M or subsequent effective roots, and no nonzero/generic assumption is imposed on unprescribed coefficients. The assigned boundary cases are Z<=0 (including equality), subsequent slopes <=1 (including equality), repeated/nonprimitive faces, and vanishing-coefficient strata.

The claimed terminal assertion is EXISTENCE of a finite permitted transition chain on this same marked pair, not termination of every arbitrary root choice. It must end with a positive source-contact normal (-a,b), a,b positive coprime integers, a common incoming vertex (mW,mE),(nW,nE), and complete actual faces H,K satisfying

    D=bW-aE>0,
    T=(p+1)b-a>0,
    (m+n)D=T,
    J_(delta,t)(H,K)=C*t^p, C!=0.

Every nonterminal strict transition must preserve all original marks, produce another positive-defect state, and decrease a well-founded invariant. First-event existence is a CONCLUSION to prove, never an extra input. Root selection, lower-endpoint slide, exact ramified root adapter and final contact exposure are the only permitted operations; subtraction of a commuting series is allowed solely inside an auxiliary source-extraction proof, never as a replacement for the marked G.

The downstream assertion additionally claims that this contact lies in the EXACT R9-02 interface, which currently uses a finite radial polynomial-center adapter chain and a monomial source with constant coefficient.

## Dependencies to audit independently

1. Complete rational source extraction and its polynomial radical ODE.
2. Constant-source root-defect switch (a positive-defect nonzero H6 root exists).
3. Contact-slope identities and positivity of B0,D,T.
4. Existence/attainment of a first event, including after a lower-vertex slide.
5. Strict complete faces commute; UFD plus BOTH coprime exponents gives an actual polynomial common root, without taking a primitive quotient.
6. All-normal source ODE and rational no-pole next-choice argument, at zero, each repeated root, infinity and extra V-roots.
7. Lower-vertex and nonzero-root integer decrease; inherited B0 positivity.
8. Exact full-pair transport, source Jacobian, deck/inverse marks and opposite-end equations.
9. Finite termination and exact R9-02 interface comparison.

## FIRST CONFIRMED GAP: the claimed downstream interface is not established

This finding is committed BEFORE attempting its repair.

R9-03 consolidated proof sections 7 and 9 and its adapter-valuation note use the actual continuation

    delta=tau^(-a),  t=tau^b*(gamma+z), gamma!=0.

This is a coefficient-ring cover of degree a; negative old t-powers become nonpolynomial coefficients (gamma+z)^(-q). Its source has an angular unit (gamma+z)^p and, after composition, may be described in completions. R9-03 explicitly records the loss of finite Laurent support and repairs its own local finiteness argument.

R9-02 `r9/02-h9-contact/002-adapter-transport.md`, sections 2--5, instead assumes every actual adapter is

    u_old=alpha+z*tau^(-a),  t_old=tau^b.

It proves, ONLY for that class,

    x=A(tau)+z*tau^R, y=tau^(-H),
    A polynomial, R>H>0,
    J=-H*kappa*tau^(R-H-1),

with a finite coefficient-image matrix, explicit polynomial inverse marks, and constant angular source in the contact ODE. It expressly says a different adapter class needs its own proof.

The two adapters are not the same map. Their cover degrees are a and b respectively; the old spectral coordinate depends on z in the first and not in the second. Injectivity and attachment of original preimages do not prove membership in the more restrictive radial polynomial-center interface. Thus R9-03's assertion that its terminal object is *exactly* in the domain of the present R9-02 consumer is unsupported. This is an interface gap, not a counterexample to existence of some marked contact and not a counterexample to JC2.

An elementary control is the retained Laurent monomial t^(-1): angular continuation sends it to tau^(-b)/(gamma+z), whereas a radial adapter sends it to tau^(-b). In the angular chart it is not a finite Laurent polynomial with polynomial z-coefficients. This control separates the two asserted interfaces without pretending to be a full marked Keller counterexample.

## Repair objective and falsifiers (predictions frozen before computation)

Investigate whether every strict-face root chosen by the angular source ODE can instead be realized by a permitted RADIAL root adapter, with the same D, multiplicity r, positive new defect Tr-D and strict decrease rD<EW. Prove the root correspondence with repeated factors; do not assume the two covers are equal. If successful, rerun first-event existence, whole-pair transport and final contact extraction in that replacement chain.

Predictions to check only AFTER committing their proofs/controls: the radial chain preserves finite Laurent support and a constant monomial source; corresponding nonzero roots preserve multiplicity; both strict successor types decrease EW; the final radial contact has degree pair (mE,nE), radial pair (mD,nD), and constant bracket coefficient matching R9-02 exactly.

This file records a gap, not completion. No repaired boundary theorem has yet been asserted or promoted. FOLLOW THROUGH after this PIVOT requires a complete proof and downstream re-audit.
