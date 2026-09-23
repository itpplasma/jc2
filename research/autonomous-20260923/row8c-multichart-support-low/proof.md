# Three-chart support at the first free nonmonomial stage

23 September 2026. AUTHOR-PROOF / scoped route diagnosis, not reviewed.
Base read: `e139e0e69ff17b5eee083daa69748fcc315b24e4`.

## Exact implication and carrier

The proposed consumer is exclusion of the first-free nonmonomial obstacle
to original-plane row-8c chart admission. The carrier is the SAME original
ring C[x,y], with m>=2, c nonzero and

    t=xy, B=x^(m+1)y^m, x=B/t^m, y=t^(m+1)/B,
    E: B=c+ts, M: s=ell+tw.

The closest reviewed positive input is Theorem GI and its Luna review in
`../row8c-nonmonomial-poleone-max/`. The formal nonstub control in
`../row8c-twoform-boundary-low/` retires fixed-jet substitutes, not full
polynomial Keller equations. Its particular boundary is not silently
identified with this first-free carrier.

The meaningful checkpoint was a justified bounded support specification
for exact CAS, or identification of the missing bound. The following
formulas give an exact specification, but the local carrier supplies no
upper degree bound. No row-8c source is excluded.

## 1. Exact original support and both boundary transitions

Write an original polynomial as the finite Laurent expression

    A(t,B)=sum_k t^k a_k(B), a_k in C[B,B^-1].

Its support consists exactly of lattice points (k,n) satisfying

    k+(m+1)n>=0, k+mn>=0.                       (CONE)

Indeed these are the original exponents i and j; the inverse conversion
is k=(m+1)j-mi, n=i-j. This is an equality of polynomial subrings,
not an approximation.

All a_k are analytic at c. Put a_k(c+z)=sum_j A_kj z^j (j>=0).
Then v_E(A)>=-p holds exactly when

    ord_c(a_k)>=max(0,-p-k) for every k.        (E)

To prove necessity, at each t exponent q the s coefficient is
sum_(k+j=q) A_kj s^j. Different k give different powers of s, so no
cross-layer cancellation is possible. Sufficiency is immediate.

On M the exact expansion is

    A=sum_(k,j,h) A_kj binom(j,h) ell^(j-h)
                          t^(k+j+h) w^h, 0<=h<=j.

Consequently v_M(A)>=0 is equivalent to, for every q<0 and h>=0,

    sum_(k+j+h=q, j>=h) A_kj binom(j,h) ell^(j-h)=0.   (M)

Only finitely many j occur in these equations, even though the Taylor
expansion of a Laurent a_k may be infinite. For ell=0 this simplifies to

    ord_c(a_k)>=max(0,ceil(-k/2)).

These are linear conditions on the original coefficients once a finite
support is specified. At ell!=0 the cross-layer cancellations in (M)
must be retained; imposing divisibility layer by layer would be stronger
than the actual source contract.

## 2. The full Keller equation, without jets

For Q=sum_l t^l b_l(B), direct differentiation gives

    dx wedge dy=-dt wedge dB/B.

Thus J_xy(P,Q)=kappa is EXACTLY the finite collection of rational identities

    sum_(k+l=n) (k a_k b_l' - l a_k' b_l)
                         = -kappa/B if n=1, else 0.   (K)

Equality means equality of Laurent polynomials in B, with every n in
the actual finite supports. Formula (K), not an arbitrary finite Taylor
truncation at c, is the required nonlinear CAS input. The GI algebraic
primitive constraint is a reviewed all-degree necessary consequence;
it does not bound the number of positive k layers in (K).

## 3. A precise unbounded support family

At m=2,c=1,ell=0 let

    B=x^3 y^2, W=x^2 y,
    S=x(1-B)+W^3(B-1)^2,
    P_N=S^2-y+y^N, Q=S^3+S-(3/2)xy, N>=2.

The already reviewed GI control supplies the base S. Direct substitution
gives

    S=t^-1(-Bs+B^3s^2) on E,
    S=-Bw+B^3 t w^2 on M.

For every N, P_N and Q therefore have exact E poles (2,3), are M-regular,
and restrict to (w^2,-w^3-w) on M. Their D0-leading layers are unchanged:
for P_N, r=6,a=B^6(B-1)^4; for Q, r=9,a=B^9(B-1)^6.
Both pass the reviewed GI primitive test. The added y^N has positive
order 3N at E and M and D0. Hence arbitrarily high original degrees
survive (CONE),(E),(M), fixed D0-leading data and any fixed boundary jet.
For N greater than deg(S^2), deg P_N=N exactly.

This is a proof that those support conditions alone do not give an
upper degree bound. It is NOT a counterexample to a bound using (K).
Indeed the full Keller test rejects every member of this particular
family at every mate degree: on x=0, S=0, so

    (P_N)_x=0, (P_N)_y=-1+N y^(N-1).

The latter has a root over C, giving a critical point of P_N. No
polynomial Q whatsoever can be a Keller mate. For the displayed Q,

    J(P_N,Q)|_(x=0)=(1-N y^(N-1))(1-3y/2).

Thus the family is a support-only control, not a surviving full-J
family. No full-J polynomial survivor has been constructed. The exact
critical-point obstruction is an inexpensive all-degree falsifier of
this natural tail ansatz and avoids an unjustified coefficient search.

## 4. What the historical method actually needs

Primary source: S. Yu. Orevkov, *Counter-examples to the Jacobian
Conjecture at Infinity*, author-hosted `jci-e.pdf`, SHA256
`da63bd42c81bb62e7165dec9d948c1939129ac0e2c8e947374428118082b6b67`.
Read depth: section 4.1 opening and section 4.2/Lemma 4.2 text; figures
and section 3 construction have NOT been independently reconstructed.
Source URL: https://www.math.univ-toulouse.fr/~orevkov/jci-e.pdf .

Section 4.1 starts with the complete resolved fibres-at-infinity data
of its specific meromorphic immersion, derives degrees 600 and 90,
and then bounds Newton polygons. Lemma 4.2 assumes two bounded
quadrangles. Iterated subtraction then forces Q to be a polynomial
in a particular rho, contradicting a required coefficient. It does
not derive bounded quadrangles from original polynomiality plus two
local boundary pole conditions. Section 4.3 is labelled nonrigorous
and is not used here.

The missing actual-source adapter here is a bound on the other boundary
orders, or a global Keller lemma bounding the positive D0 layers in
(K). Merely adding the E and M chart transitions adds the exact linear
conditions above, but cannot supply that bound. If complete marked
cover data provides the other boundary orders, an Orevkov-style finite
support problem becomes meaningful. This diagnosis retires only an
immediate bounded scan based on this local carrier; it does not retire
multichart geometry or the full Keller equations as admission methods.

No universal inversion, no dimension-free conclusion, no new literature
theorem, and no authority promotion are claimed. The task stops at the
first missing bound rather than increasing arbitrary cutoffs.
