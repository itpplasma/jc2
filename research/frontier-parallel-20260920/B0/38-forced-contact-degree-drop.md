# B0 forced degree drop for every actual contact polynomial

20 September 2026. **AUTHOR-PROOF; independent review required.**
Base: `9dd9cd379d10f6707805835559046bb41066f0e2`.

This proves the first requested RNS-specific restriction on the actual contact
polynomials.  Every component has leading cancellation.  The resulting
one-degree deficit is universal but does not by itself close B0.

## 1. Statement

Let

    P=H^r+U,       Q=beta H^s+V,
    H=x^u y^v,

be a literal RNS Keller pair, with `1<=r<s`, `gcd(r,s)=1`, and `beta!=0`.
For an irreducible component `D_alpha` of the actual nonproper set, use its
proper normalization parametrization in the target coordinates,

    xi |-> (p_alpha(xi),q_alpha(xi)),
    deg p_alpha=m'_alpha r,
    deg q_alpha=m'_alpha s.

Write

    a_alpha=lc(p_alpha),       b_alpha=lc(q_alpha),
    G_alpha=q_alpha^r-beta^r p_alpha^s.

Then

    b_alpha^r=beta^r a_alpha^s,                         (1)

and consequently

    deg G_alpha <= m'_alpha r s-1.                      (2)

The same conclusion holds after every legal source translation and target
recentring used in packets 25, 35 and 36.

## 2. Shared leading ratio from the literal RNS top forms

Chau's reviewed theorem is stated after a generic linear source-coordinate
change for which total degree equals degree in the second source variable.
Make such an auxiliary change only to invoke that theorem; it does not change
the target coordinates or the target nonproper set.

Let `h!=0` be the coefficient of the top power of the new second source
variable in the transformed homogeneous form `H`.  The literal RNS top forms
then have leading coefficients

    A=h^r,              B=beta h^s.                     (3)

Chau's theorem supplies, for every nonproper component, a polynomial
parametrization

    eta |-> (A eta^(M_alpha r)+lower,
             B eta^(M_alpha s)+lower)                   (4)

with these same `A,B`.  In particular,

    B^r/A^s=beta^r.                                      (5)

This use of a generic source frame does not assert that the transformed pair
is still in literal rectangular coordinates.  It is only a theorem-level
adapter for the unchanged target curve and its target-coordinate leading
ratio.  Formula (3), which comes from the original RNS common top form, is the
only RNS input to that adapter.

## 3. Passage to the proper normalization parametrization

The parametrization (4) need not be birational.  Factor it through the
normalization `A1_xi -> D_alpha`.  Thus

    xi=phi(eta),       deg phi=h_alpha,

and `(p_alpha(phi(eta)),q_alpha(phi(eta)))` is (4).  Degree comparison gives

    M_alpha=h_alpha m'_alpha.

If `c=lc(phi)`, comparison of leading coefficients gives

    A=a_alpha c^(m'_alpha r),
    B=b_alpha c^(m'_alpha s).                            (6)

Raise the second equality to the `r`-th power and the first to the `s`-th.
The powers of `c` agree and cancel, so

    b_alpha^r/a_alpha^s=B^r/A^s=beta^r.

This proves (1).  It also explains why the normalized parametrizations may
have different individual leading coefficients without changing the common
ratio.

## 4. Contact degree drop

Both terms in

    G_alpha=q_alpha^r-beta^r p_alpha^s

have degree `m'_alpha r s`.  Their leading coefficient is

    b_alpha^r-beta^r a_alpha^s,

which vanishes by (1).  The polynomial itself is nonzero because the centred
cusp is not a component of the actual nonproper set at the scope of packet 33.
Therefore (2) follows.

Source translation preserves the top homogeneous forms of `P,Q`; target
translation subtracts constants.  Neither changes (3) or the leading
coefficients of a target nonproper parametrization.  Hence (1)--(2) apply in
the generic-centred frame used for the exact boundary/contact identities.

## 5. Quantitative consequences

With the notation of packet 36,

    d_alpha=deg G_alpha,
    D=B=sum_alpha m_alpha d_alpha,
    R_fin=sum_alpha kappa_alpha d_alpha.

The forced drop gives

    D <= sum_alpha m_alpha(m'_alpha r s-1)
       = r s sum_alpha m_alpha m'_alpha-sum_alpha m_alpha,       (7)

and

    R_fin <= r s sum_alpha m'_alpha kappa_alpha
             -sum_alpha kappa_alpha.                    (8)

Thus equality in the raw capacity bound of packet 33 is impossible on every
actual component, not merely on one selected component.

The known lower bounds remain compatible with (7)--(8).  In particular,
`D=B>=mu-1` and the reviewed generation inequality

    r sum_alpha m'_alpha kappa_alpha>=mu-1

do not contradict a one-degree loss.  No B0 or JC2 closure is claimed.

## 6. Sharpened remaining target

The leading coefficient of every `G_alpha` is now forced to vanish by one
same-source global ratio.  A closing theorem must control the **next**
coefficient, or prove a larger aggregate deficit.  Concretely, one needs an
RNS/Keller relation among the first subleading coefficients of the different
normalized parametrizations strong enough to improve (7), or an infinity
identity that makes the current deficit incompatible with `D=B>=mu-1`.

This is strictly narrower than asking whether any degree drop occurs.

## 7. Review obligations

1. Check Chau's common `A,B` statement in the auxiliary generic source frame.
2. Verify (3) after that source-linear change and that the target curve is
   unchanged.
3. Check the factorization through normalization and the leading-coefficient
   scaling (6), including non-birational parametrizations.
4. Verify that legal generic recentering does not change the leading ratio.
5. Keep the universal one-degree drop separate from any stronger, presently
   unproved aggregate deficit.

