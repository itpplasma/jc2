# The two-ended resultant inequality: correction and exact feasibility

10 September 2026. AUTHOR PROOF / SELF-CHECK; independent review pending.
Read `research/cx-20260910/two-ended/handle.md` at main
`2869b7b527c7c7359304f891d4bd6e5c448fe120`, blob
`b30791571b6ed9d67116d02f0d63a997d5dfd51c`.
This checks the live proposed handle, not the complete upstream reductions.

## 1. The first error is which resultant is being compared

The unit established by the scalar-tail argument is

    R(z)=Res_t(A_t,B_t)=gamma*z^r.

It is NOT Res_t(A,B). The derivative resultant has weighted degree

    D=(n-1)(m-1),

when the coefficient of t^(n-j) in A has weight j, and likewise for B.
Indeed replacing A(t) by lambda^n A(t/lambda) and B similarly replaces
the derivatives by lambda^(n-1) A_t(t/lambda) and
lambda^(m-1) B_t(t/lambda). The product formula for a resultant gives
R -> lambda^D R. This argument includes coefficients which vanish or whose
orders are strictly above their bounds. The corresponding top symbol is
Res(A_*',B_*'), not Res(A_*,B_*).

The rescaled formula must therefore be written

    Res_w(Ahat_w,Bhat_w)=gamma*x^N,
    r=beta*N-L*D, 0<=N<=D, L=beta-alpha.             (1)

The handle's Section 3 omits the derivatives on its left side; its Section 4
then applies the weight nm of the OTHER resultant to this exponent r.
That inference is invalid. It is repairable, but the repair below does not
produce an exclusion.

## 2. The corrected bound, including the full rank-defect improvement

Let

    epsilon=min_j ord_0(u_j)/j<0,
    delta=max_j deg_infty(u_j)/j>0,
    -L<=epsilon, delta<=alpha.

Use the recorded proper-power initial systems at the two ends. If
A_*=H^a, B_*=H^b with a<b, then

    B_*'=(b/a) H^(b-a) A_*'.

Thus the derivative gcd has degree h=n-1, not just a positive degree.
In particular the leading derivative resultant vanishes at each end and

    epsilon*D < r < delta*D.                       (2)

The coefficient bounds for B follow from its full binomial formula. At
infinity each lower Magnus constant decreases the relevant weight; at zero,
since epsilon<0, the same lower terms have larger order. They cannot invalidate
the displayed leading derivative symbols.

There is an elementary stronger bound, addressing the proposed subresultant
improvement. Write epsilon=-a0/e0 and delta=ainf/einf in lowest terms, with
positive numerators and denominators. Since each extremum is attained among
u_2,...,u_n, one has 1<=e0,einf<=n.
After the parameter extension clearing the denominator at either end, the
normalized derivative polynomials have coefficients in C[[q]]. Their Sylvester
matrix has corank h=n-1 modulo q. A square matrix over C[[q]] with corank h
modulo q has determinant divisible by q^h: constant row/column operations
isolate an invertible block, and the remaining Schur complement is entrywise
divisible by q. Consequently

    epsilon*D + h/e0 <= r <= delta*D - h/einf.      (3)

No claim that these rank-defect drops are sharp for the FULL Magnus equations
is needed or made. A stronger structure-specific drop is still possible.
The parameter extensions only measure valuations; they do not allow new
ramification in the original coefficient ring.

## 3. Even (3) always admits the required integer N

In the residual sector beta>=2, 2<=p<q, n=beta*p, m=beta*q. Substitute (1)
into (3). The allowed N interval is [a,b], where

    a=((L+epsilon)*D+h/e0)/beta,
    b=((L+delta)*D-h/einf)/beta.

It lies strictly inside (0,D) whenever nonempty, by the strip bounds and
positive h. Its length is

    b-a=((delta-epsilon)*D-h/e0-h/einf)/beta
       >=(D-h)*(1/e0+1/einf)/beta
       >=2*(n-1)*(m-2)/(beta*n)
       >=3.                                             (4)

The first inequality uses a0,ainf>=1. The second uses e0,einf<=n. For the
last, (n-1)/n>=3/4 since n>=4, and (m-2)/beta=q-2/beta>=2.
Thus N=floor(a)+1 lies strictly between a and b, is an integer, and satisfies
0<N<D. In particular it satisfies the weaker strict inequality (2) as well.
This is an all-degree proof of feasibility, not a numerical sweep. Additional
scalar-tail conditions such as delta*(m+n-1)>L only restrict the inputs to a
subset for which the same proof applies.

Therefore the proposed two-ended integer squeeze, even strengthened by the
full elementary Sylvester-corank drop, CANNOT by itself exclude a residual
parameter sector. Feasibility of these inequalities does not construct an
actual Laurent branch or a Keller map. It identifies exactly why this
particular necessary-condition argument stops.

## 4. Consequence for further work

Retain the two-ended initial-form theorem at its own reviewed scope. Retire
(TE), its nm-weight derivation, and the assertion that merely counting all
vanishing initial subresultants will necessarily force an arithmetic
contradiction. The common derivative factor has already been fully used in
(3), and (4) leaves room uniformly.

A genuine next result would need an additional equation tying the corrections
at the two ends together, a stronger drop forced by the FULL coupled equations,
or a valid joint-valuation/global-source constraint as in `bridge.md`.
It cannot be inferred from the initial gcd, the Laurent-unit resultant and
the signed strip alone. This is not an impossibility statement for such a
stronger argument, nor a proof of JC2.

`python check_handle.py` checks nonzero weighted resultant identities,
exact derivative-gcd degenerations, and explicit rational instances of the
interval construction. Its finite counts do not prove (4); the inequalities
above do. See `evidence-handle.json` for the executed scope and hashes.
