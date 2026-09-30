# Independent mathematical review: extremal-gcd boundary

30 September 2026. **PASS WITH SCOPE.** I independently checked the frozen
chart theorem and its terminal arithmetic consequence. The chart theorem
passes for every d and every finite coefficient array in its stated chart.
The arithmetic consequence is conditional on the separate source-pole
reduction, which remains an independent pending input.

Reviewer assignment provenance: the controller's spawn call specified
model=gpt-6-luna, reasoning_effort=max, fork_turns=none. This records the
requested invocation only; I did not query serving identity independently.

## Reviewed scope and verdicts

- **All-d chart theorem, (1)–(13): PASS.** No unsupported implication found.
  For the exact chart x=u^(-2d), y=phi(u)+u^(3d+1)z with the stated support,
  no P,Q in S intersect C[u,z] have nonzero constant source Jacobian.
- **Removal of d=e-1 from terminal B records: PASS WITH SCOPE.** The
  arithmetic deduction is correct once the source-pole reduction supplies
  d(ab-a-b)<e and the claimed terminal interpretation. That source reduction
  is not proved or accepted by this review.
- **Next-gap control, (14)–(16): PASS.** It is a complete chart-intersection
  countercontrol to repeating the same H-divisibility mechanism at e=d+2.
  It does not produce a Keller pair or exclude the next layer.

## First bad bridge

None within the chart theorem or its explicitly conditional arithmetic
consequence. Treating the terminal-pair conclusion as an unconditional
statement about actual Keller sources would be the first unsupported
extension: it requires independent acceptance of the source-pole reduction.

## Reconstruction of the chart theorem

Put q=2d and n=3d+1. The pullback is a generic descending Puiseux
expansion for delta=-nu, with delta(x)=q. The restriction is divisorial:
C(u,z) is finite algebraic over C(x,y), and its valuation residue has
transcendence degree one. The Puiseux data are primitive because
gcd(q,n,-3d)=1. I checked the primary statements in Mondal 2016,
Theorem 3.17(4), Definition 3.20 and Proposition 3.21, and Mondal 2017,
Theorem 1.4(1). The latter says precisely that delta is nonnegative on
every nonconstant source polynomial iff its last key form has nonnegative
delta-value. It does not require that key form to be polynomial.

For the key-form adapter, after the first exponent -3d the fixed-prefix
gcd divides d, hence is coprime to n=3d+1. If its final value is g, the
last key form has y-degree q/g. Among the q/g distinct conjugates, exactly
(d_(i-1)-d_i)/g first separate at exponent m_i; the matching factor has
order n because its coefficient includes the transcendental z. The total
contact contribution is therefore K/g. Thus

    nu(last key form) = n + K/g = Sigma/g.

This counts the distinct conjugates with their multiplicities and uses the
generic coefficient z at order n. It does not identify the key form with a
cyclic norm or assume it lies in S. If Sigma<0, the sign theorem makes every
nonconstant source polynomial have negative nu-value, so I=C. If Sigma=0,
every nonzero member of I has value zero; reduction to the valuation residue
field is injective on I, so trdeg_C(I)<=1. Either conclusion contradicts
the algebraic independence of P,Q forced by their nonzero constant
Jacobian. Therefore Sigma>0.

The first support exponent contributes -3d^2 to K and drops the gcd from
2d to d. If a later exponent is not divisible by d, the final g is a
proper divisor of d. Every later gcd drop occurs at m_i<=3d-1: the only
larger allowed exponent is 3d, divisible by every intermediate gcd.
Consequently

    K <= -3d^2 + (d-g)(3d-1),
    Sigma <= g(3d+1)-3d^2+(d-g)(3d-1) = 2g-d <= 0,

contrary to Sigma>0. Hence every nonzero exponent of phi is divisible by d.
For d=1 this is automatic.

The source shear removes the coefficients at exponents -2d and 0 while
preserving the same source ring, intersection, and constant Jacobian.
Exactness of x dy - kappa^(-1) P dQ follows from dP wedge dQ =
kappa dx wedge dy. Its pullback has zero du/u residue; P dQ is regular.
The only possible du/u term in x dy is 2d times the coefficient of u^(2d),
so that coefficient vanishes. The remaining complete chart is exactly

    y = a u^(-3d) + b u^(-d) + c u^d + f u^(3d) + u^(3d+1)z,
    a != 0.

No other exponent remains available in [-3d,3d].

For this chart, direct expansion gives H=y^2-C(x) with

    C(x)=a^2 x^3+2ab x^2+(b^2+2ac)x+2af+2bc

and

    H=2auz+(c^2+2bf)u^(2d)+2bu^(2d+1)z+2cfu^(4d)
      +2cu^(4d+1)z+f^2u^(6d)+2fu^(6d+1)z+u^(6d+2)z^2.

Thus nu(H)=1 and its initial coefficient is 2az; every other term has
order at least two, including d=1.

Because H is monic of y-degree two, monic division gives the unique
C-basis x^i y^j H^k, i,k>=0 and j=0,1, for every source polynomial.
The value of such a monomial is -2di-3dj+k and its initial coefficient is
a^j(2az)^k. For fixed k, a tie requires
2(i-i')+3(j-j')=0, which forces i=i' and j=j'. Across different k the
initial coefficients have different z-degrees. Therefore the minimum
monomial value is exact for every finite source polynomial; no cancellation
is possible at any degree.

It follows that

    I=C[H, xH^(2d), yH^(3d)].

Each generator is regular by the exact-value formula; every regular basis
monomial factors through these generators. With T=H, V=xH^(2d), and
W=yH^(3d), the displayed W^2 relation in (12) follows by substituting
y^2=C(x)+H. The quotient by this monic relation is free over C[T,V] with
basis 1,W. Its monomials map to distinct members of the source basis above,
so the relation generates the full kernel.

Every nonconstant regular basis monomial has k>=1, so P=p0+HU and
Q=q0+HV0 for U,V0 in S. Expanding the full source Jacobian gives

    J(P,Q)=H*(U J(H,V0)+V0 J(U,H)+H J(U,V0)).

This contradicts a nonzero constant Jacobian. No smoothness, reducedness,
or irreducibility property of H=0 is used.

## Terminal arithmetic, separately scoped

Write L=ab-a-b=(a-1)(b-1)-1. Since a,b are coprime and 2<=a<b, L>=1.
Given dL<e, if d=e-1 then L<1+1/d, hence L=1 and (a,b)=(2,3).
The chart theorem excludes precisely this case, leaving d<=e-2.

For (a,b)=(2,3), this directly gives q<=2e-4 and r<=3e-6. Otherwise
L>=3: L=2 would force (a,b)=(2,4), contrary to coprimality. Now
d<=floor((e-1)/3), so e>=4. The elementary bounds a<=L+1 and b<=L+2,
together with dL<=e-1, yield

    q<=e-1+d<=4(e-1)/3<=2e-4,
    r<=e-1+2d<=5(e-1)/3<=3e-6.

Adding e gives deg(beta)=q+e+r<=6e-10 under the source-reduction
convention. These are necessary bounds, not realization criteria.

## Next-gap countercontrol and surviving suffix

For (14), direct substitution gives H=2u+2u^2z+
u^(6d+2)(1+uz)^2 and nu(H)=1. The polynomial
K0=xH^(2d)-2^(2d) has initial term 2d*2^(2d)uz and value one.
Therefore F0=xK0^(2d) has value zero and lies in I. Modulo the source
polynomial H, F0=2^(4d^2)x, a nonconstant class. This rules out repeating
the same conclusion I subset C+HS for this next-gap chart. It does not
rule out a different source polynomial or another obstruction.

The exact surviving terminal suffix is (R) and (B) with e>=d+2, with
unrestricted source-output degrees. Neither this result nor the chart
theorem proves W16 or JC2, supplies literal-R reciprocal integrality, or
excludes the next gap. The all-d boundary removal becomes an actual-source
gain only after the separate pole-reduction input is independently accepted.

## Literature and non-claims

The project literature directory had no Mondal 2016 or 2017 copy. I read
the primary PDFs: [Mondal, Algebra & Number Theory 10 (2016), DOI
10.2140/ant.2016.10.1641](https://msp.org/ant/2016/10-8/ant-v10-n8-p02-p.pdf),
printed pp. 1651-1652; and [Mondal, Michigan Mathematical Journal 66
(2017)](https://pinakimondal.org/papers/mmj.pdf), printed p. 229. The
key-form correspondence and sign theorem are imported results; this review
reconstructs their adapter to the stated chart, not the papers' proofs.
Existing computational checks were not used as mathematical review evidence.

Required reopening condition: independently pass the frozen
source-pole-reduction candidate before counting the terminal B boundary as
removed for actual sources. Any attempt to exclude e=d+2 must supply a
different all-degree argument, since the complete countercontrol above
defeats this same-H divisibility route.
