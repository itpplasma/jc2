# Predictions before the excess/common-power calculation

Date: 2026-09-16.
Branch head before this checkpoint: `7d3bb35e3e2ae6180828ff4718ea5dfb02018cc3`.
Status: predictions only; H10_ALL_STRATA is not promoted.

The purpose of this calculation is to test the tempting two-ended argument
that the first equality-line escape cannot cancel both inverse-image marks.
The test must include the COMPLETE nonlinear common-power completion rather
than only its first tangent.

## P1. Exact excess-grade bracket

Fix `ell>0`, put `w=z*t^(-ell)`, and let

    F_e=t^A H(w),   G_f=t^B K(w),

with integers `A,B`.  Direct differentiation in `(z,t)` should give

    J_(z,t)(F_e,G_f)
      =t^(A+B-ell-1) [ B H' K - A H K' ].              (P1)

Equivalently, in `(w,t)` the extra chart determinant removes `-ell`:

    J_(w,t)(F_e,G_f)
      =t^(A+B-1) [ B H' K - A H K' ].                  (P1')

Thus the excess convolution is an exact grading of the source recurrence.

## P2. Zero bracket is a common-power block

Over an algebraically closed characteristic-zero field, if `A,B>0`,
`H,K` are nonzero polynomials and

    B H' K - A H K'=0,

then, with `g=gcd(A,B)`, there are a polynomial `R` and nonzero constants
`a,b` such that

    H=a R^(A/g),    K=b R^(B/g).                        (P2)

This follows from valuations in the UFD, not from a numerical example.
The coefficient identity P1 remains valid over arbitrary coefficient rings;
P2 is only claimed over the stated field/domain scope.

## P3. Terminal excess decomposition

For a terminal contact

    F=t^(mD)(h(z)+sum_(r>=1) f_r(z)t^-r),
    G=t^(nD)(k(z)+sum_(r>=1) g_r(z)t^-r),

with `deg h=mE`, `deg k=nE`, define `S0=D+ell*E` and collect monomials by

    excess_F=ell*(p-mE)-r,
    excess_G=ell*(q-nE)-r.

After `z=w*t^ell`, the exact finite expansions should be

    F=sum_e t^(m*S0+e) H_e(w),
    G=sum_f t^(n*S0+f) K_f(w).                          (P3)

The radial source `C*t^((m+n)D-1)` lies in `(w,t)` total excess

    -ell*((m+n)E-1).                                     (P4)

Therefore every convolution grade above P4 is source-free.

## P4. The linear first-escape contradiction should FAIL after nonlinear completion

R12-15 proves that the first nonnegative escape tangent has top coefficients
obeying

    n*k0*f0=m*h0*g0.

A linearized calculation can misleadingly suggest that cancellation of both
F and G endpoint coefficients forces `m=n`.  The complete grade-zero block is
instead predicted to be a common-power pair

    H_0=a R(w)^m,   K_0=b R(w)^n.                       (P5)

If the leading centre coefficient is `a_L`, both endpoint coefficients vanish
simultaneously whenever

    R(-a_L)=0.                                           (P6)

The checker must exhibit explicit nontrivial examples, e.g. `R=w+a_L`, for
arbitrary coprime `m<n`.  Hence the first tangent cannot be used as a terminal
H10 separator.  This is expected to reconstruct the radial common-power
centre, not contradict it.

## P5. Exact triangular endpoint semantics

For the actual radial centre

    A(t)=a_L*t^L + lower,  ell=L-R,

one has at `x=0`

    w=-A(t)*t^(-L)=-a_L+O(t^-1).                        (P7)

Consequently the highest `t` coefficient of one excess block
`t^(m*S0+e) H_e(w)` is `H_e(-a_L)`.  If that value vanishes, lower centre
coefficients only move the contribution to STRICTLY LOWER `t` degrees.
Thus endpoint descent is triangular by excess, but a common-power root at
`-a_L` can remove an entire leading block without forcing `m=n`.          (P8)

## Decision rule

If P1--P8 hold, record the nonlinear completion as a negative control and
pivot from a first-escape scalar separator to the first NON-COMMON source
transgression.  The next candidate is the R12-15 coefficient at order
`c=(m+n)E-1`, coupled to the literal cap/endpoint normal form of R12-10.
