# First exact incidence obstructions and a symmetry-preserving stratum split

Evidence: exact finite identities for the specified R9 (3,4,E=3,D=1) family, independent review pending. Not universal H9.
Decision: FOLLOW THROUGH with both zero and nonzero strata. No generic parameter pivot is used.

## 1. Independent full-source recurrence so far

Our implementation uses the full native source columns and the independently proved bracket/recurrence of 004 and 012. It retains all three target gauge parameters in addition to A2,A5,A6. The independent native x,y bracket reproduces the first twelve rows and exactly 71 remaining native residual rows, agreeing with the sibling's scoped prefix result.

There are six free recurrence parameters at drops 1,2,3,4,5,6 and none newly introduced through drop 24. The nontrivial compatibility equations first occur at drops 14,18,22, all at angular row 14. All earlier and intermediate zero rows are checked exactly. Higher source coefficients cannot change these rows, by the proved complete-column entry order.

## 2. Two exact necessary relations, with actual unit certificates

Let I be the current compatibility ideal over

    E=Q[beta]/(54 beta^2-36 beta+5).

The complete drop-14 row is exactly

    (9/566)*(62 beta-25)*A2^2*(3 A5-4).

The norm of 62 beta-25 is -1415/27, so its coefficient is a unit on BOTH beta roots. Therefore

    A2^2*(3 A5-4) belongs to I.                         (1)

The drop-18 row, reduced modulo A2, is exactly

    c18*A6^3,
    c18=-405/58+(1323/29)*beta.

Its explicit inverse is

    c18^(-1)=302/375-(196/125)*beta,

as verified by multiplication modulo the fixed quadratic. Thus

    A6^3 belongs to I+(A2).                            (2)

Every field-valued solution therefore lies in the union

    {A2=0,A6=0} UNION {3 A5-4=0}.                       (3)

Neither component has been discarded. Equation (2) does NOT identify a nonreduced quotient with A6=0; it gives a nilpotent consequence. For a later unit-ideal proof, nilpotence can be handled explicitly: if I+(A2,A6)=1, then (2) implies I+(A2)=1; then (1) and I+(3 A5-4)=1 imply I=1. At this checkpoint those two branch ideals have NOT been proved to be unit ideals.

## 3. Exact fifth-root symmetry; no fractional source modes

For tau^5=1 define an action on original polynomial pairs by

    F_tau(x,y)=tau^(-12)*F(tau^4*x,tau^(-1)*y),
    G_tau(x,y)=tau^(-16)*G(tau^4*x,tau^(-1)*y).

Since v=xy^4-1 is invariant, the complete initial faces, rectangles, strict successor and highest-y markings are preserved. The Jacobian is multiplied by tau^(-25)=1. The contact top is also fixed: a native top monomial has 16a-4b-5j=r, so its source coefficient character 4a-b-4r is zero modulo 5. This is an action on ORIGINAL source polynomials, not formal fractional modes.

On the physical kernel coordinates it acts by

    A2 -> tau^2 A2, A5 -> A5, A6 -> tau A6.

On the A2!=0 stratum, equivalently put eta=tau^2. The invariant coordinates are

    v5=A2^5, u=A6/A2^3.

The coordinate ring is a finite free degree-five extension of E[u,v5,v5^(-1)] by the monic relation A2^5=v5; A6=u*A2^3. Thus this quotient retains all five source-character branches. Only the explicitly stratified nonzero A2 is inverted, and its zero stratum remains the first component of (3).

For any semi-invariant compatibility polynomial, verify its monomial characters before replacing it by A2^rho times a polynomial in u,v5. This can reduce polynomial degree without dropping a root, assuming a coefficient is generic, or giving independent parameters to opposite endpoints.

## 4. Next exact branch calculations: predictions frozen here

For A2=A6=0 retain every remaining univariate compatibility polynomial in A5. For 3 A5-4=0 retain every bivariate compatibility polynomial in A2,A6, including A2=0 unless separately justified by the first branch.

On A2!=0 the above invariant coordinates may be used after checking the character of each equation. Resultants or Bezout computations must keep leading-coefficient zero strata; no polynomial in u or v5 is inverted without a proved incidence consequence. A nonzero constant Bezout identity, if found, must be independently checked and committed. No outcome of these further branch computations is assumed, and none can by itself prove arbitrary-corner H9.
