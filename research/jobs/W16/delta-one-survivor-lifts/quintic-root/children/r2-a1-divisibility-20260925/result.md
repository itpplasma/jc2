# Second power row forces additional (A_1) vanishing

25 September 2026. **Exact narrowing only; full-array status remains open.**
This continuation uses polynomiality of (B_2) in the same array through
(R_2). It proceeds beyond the (G_1) condition in the preceding child.

Keep the frozen quintic-root scope: selected (q_{chart}=1,n=3,\beta=s)
carrier, (A_0=\alpha x^{5p/2}), (B_0=\beta x^{5q/2}),
(x=s-a), even (d\ge6), coprime (h,k\ge2), (p=dh,q=dk), and
nonzero (\alpha,\beta,\kappa). All coefficients are polynomials in the
same marked coordinate (s). The complete power, Jacobian, membership, and
endpoint systems stated in the parent result remain imposed.

## Exact (R_2) consequence

The first row gives

```text
B1 = (k/h) (B0/A0) A1.
```

Solving the exact (R_2) row for its same-array coefficient (B_2), and
using (B_0^h=\lambda A_0^k), gives

```text
B2 = (k/h)(B0/A0) A2
     + k(k-h)/(2h^2) (B0/A0^2) A1^2
   = (k*beta/(h*alpha))*x^(5d(k-h)/2)
       * ( A2 + (k-h)/(2h) * A1^2/A0 ).
```

This is an identity of rational functions forced by (R_2); (B_2) and
(A_2) themselves must be polynomials. Because (k\ne h), the coefficient
of the quadratic term is nonzero. Let (v=\operatorname{ord}_{x=0}(A_1)),
with (v=+\infty) if (A_1=0).

If (k<h), the second summand in the first line has valuation
\(5d(k-2h)/2+2v\), while the first has valuation at least
\(5d(k-h)/2\). If (2v<5p/2=5dh/2), the quadratic summand has strictly
smaller, negative valuation than every possible first summand, so no
cancellation can make (B_2) polynomial. Therefore

```text
k<h  =>  x^ceil(5p/4) divides A1.
```

If (h<k<2h), the (A_2) summand has nonnegative valuation, whereas the
quadratic summand has valuation (5d(k-2h)/2+2v). A negative valuation
cannot be canceled by the polynomial (A_2) summand. Hence

```text
h<k<2h  =>  x^ceil(5d(2h-k)/4) divides A1.
```

The ceilings express the exact integer-order consequence for all admissible
even (d). For (k\ge2h), this particular (R_2)-polynomiality argument
imposes no (A_1)-order condition.

For (h<k<2h), (R_1) has a nonnegative (x)-power and the previous
(G_1) argument has no negative-power case except ((h,k)=(2,3)). Thus this
is a new narrowing for these pairs other than ((2,3)), for example
((h,k)=(3,4)), where it requires (x^{\lceil5d/4\rceil}\mid A_1).
For (k<h), combine the displayed necessary order with the already frozen
(R_1) and (G_1) conditions; it is additional whenever its lower bound is
larger. The argument does not assert that any resulting order is impossible
under the membership degree bounds.

## Scope and first remaining gap

This is a same-array consequence: it follows from (R_1,R_2) and the
polynomiality of (A_1,A_2,B_2). It does not solve for (A_2), satisfy
(E_2), or extend the array. All later (R_m,E_m), every literal
(H^P_j,H^Q_j), and both lowest-(t) endpoint rows remain required. No
full compatible witness or nonzero-\(\kappa\) obstruction is established.

The first remaining gap is to combine this local valuation constraint with
the same-array (E_2) and membership rows, then continue through the full
finite arrays and endpoints for arbitrary source-admissible (d,h,k). The
result is conditional on the selected carrier/profile; it makes no claim
about source admission, other charts, literal target integrality, or JC2.

## Provenance

The derivation is an exact valuation argument from the frozen (R_2) row;
no numerical computation or finite-degree search was used. Frozen hashes and
the exact base commit are in `freeze.json`. This continuation has not had an
independent review.
