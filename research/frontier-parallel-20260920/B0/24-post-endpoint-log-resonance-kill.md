# B0 — Canonical potential kills the first post-endpoint logarithmic resonance

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.** B0 remains OPEN.

This packet returns to the complete x-edge generating series of R17 note 10 and adds one source-global condition that is invisible in the Jacobian edge equation alone.

## 1. Exact setup

Use the literal x-edge notation

    P=x^(ru) p(t,y),   Q=x^(su) q(t,y),   t=x^(-1),
    p=h^r,             h(0,y)=a(y),
    K=h/a,
    z=t K^(-1/u).

Put C=r+s and n=uC. R17 note 10 constructs the unique series

    Theta(z,y)=sum_(j>=1) T_j(y) z^j

such that

    q=beta h^s+K^s Theta.                                (1)

Its exact Jacobian recurrence has endpoint N=n-1.

Now use the ACTUAL canonical polynomial potential S defined by

    dS=rP dQ-sQ dP-C x dy.                              (2)

No target-membership or finite-orbit premise is used.

## 2. A differential identity in the rectified formal coordinate

Set

    G=x^u h.

Then P=G^r and Q=G^s F with

    F=q/h^s=beta+a^(-s)Theta.

The common-root terms cancel identically:

    rP dQ-sQ dP = r G^C dF.                             (3)

Since z=t K^(-1/u),

    G=a z^(-u).                                         (4)

Substituting (4) and F into (2) gives, in the Laurent-series field over C(y),

    dS =
      r a^r z^(-n) Theta_z dz
      + r a^r z^(-n)(Theta_y-s a'/a Theta)dy
      - C x dy.                                         (5)

This is an equality obtained from the original polynomial S; z is only a formal parameter at the x-edge.

## 3. The resonance kill

Differentiate the pulled-back polynomial S with respect to z at fixed y.
Because x(z,y)=z^(-1) times a unit in C(y)[[z]], every polynomial in x,y
pulls back to a Laurent series in z with a finite lower bound. The derivative
of a Laurent series has zero z^(-1) coefficient.

The dz coefficient of (5) is

    S_z = r a^r sum_(j>=1) j T_j z^(j-n-1).              (6)

The z^(-1) coefficient is exactly

    r a^r n T_n.

Therefore

    BOXED: T_(u(r+s)) = 0.                               (7)

This is stronger than the diagonal Jacobian equation at that index.

## 4. Why R17's generating equation does not already give (7)

Write

    L_j=u a T_j'-(su-j)a' T_j.

R17 note 10 proves

    M(t,y) sum_(j>=1) L_j z^j=t^(n-1),                  (8)

with M a unit. Equation (8) implies L_n=0: the coefficient immediately after
the endpoint cancels identically when the unit and t<->z change are expanded.

But the homogeneous equation L_n=0 has the nonzero rational solutions

    T_n=c a^(-r), c in C.                               (9)

Thus (8) leaves one scalar resonance constant c completely free. Equation (7)
uses the existence of the same SOURCE-GLOBAL polynomial potential S to kill
precisely this constant.

This is not a finite-depth extrapolation: it is the exact residue-zero property
of the derivative of a Laurent series.

## 5. Residue formula in native t-data

The scalar can be extracted without inverting the z-series explicitly:

    T_n = Res_(t=0) (q-beta h^s) K^r
                    (1-(1/u) Dlog K) t^(-n-1) dt,        (10)

where D=t d/dt.

Indeed Theta=K^(-s)(q-beta h^s) and

    z^(-n-1) dz
      =t^(-n-1) K^C(1-(1/u)Dlog K)dt.

Since C-s=r, (10) follows from coefficient extraction
T_n=Res Theta z^(-n-1)dz.

For an actual polynomial Keller source, (7) says that the literal residue
in (10) vanishes. Formula (10) depends only on the finite native p,q together
with the uniquely defined formal root h=p^(1/r); it is an exact scalar source
condition, not a free formal normalization.

## 6. Symmetric endpoint

Exchange x and y and use the corresponding highest-y edge construction. If
the exchanged primitive edge exponent is v, its complete corrected series
satisfies the symmetric condition

    T^y_(v(r+s))=0.                                      (11)

Both scalar resonance constants therefore vanish on the same original
polynomial source.

No claim is made that (7),(11) are already inconsistent.

## 7. Relation to the canonical S equation

Integrating the dz coefficient in (5) for j!=n gives

    S_j = r a^r [j/(j-n)] T_j z^(j-n).

At j=n an ordinary primitive would contain log z unless T_n=0. Thus (7) is
equivalently the absence of a logarithmic term in the canonical potential.

The dy coefficient of (5) recovers R17's endpoint equation at j=n-1; the
missing z^(-1) term is exactly supplied by -C x dy. Hence the new scalar is
consistent with, but not contained in, the previous endpoint ODE.

## 8. Exact consumer and remaining gap

A complete RNS solution must now satisfy simultaneously:

    all native Jacobian rows;
    the inhomogeneous endpoint L_(n-1);
    the post-endpoint resonance kill T_n=0;
    its exchanged y-edge analogue;
    the reviewed negative-face rational-time conditions;
    the global equilibrium ideal/determinant condition.

A useful next theorem would express (10) in the first repeated mixed-face data
or prove that the two vanishing resonance constants are incompatible with
finite native support.

No such theorem is asserted here. The rational bracket-one controls are
allowed to carry nonzero resonance constants because their source functions
have finite poles and need not possess a whole-plane polynomial S.

## 9. Fresh review obligations

1. Re-derive (3)--(6) from the original P,Q and sign convention.
2. Verify that a polynomial S pulls back to a Laurent series with no logarithm
   under the formal z change.
3. Check n=u(r+s), and that the resonant coefficient is exactly T_n.
4. Independently expand (8) one step beyond the endpoint and verify L_n=0.
5. Verify the homogeneous kernel T_n=c a^(-r).
6. Derive residue formula (10), including the Jacobian dz/dt factor.
7. Repeat the argument on the exchanged edge and keep both constants attached
   to the same source.

No CAS/gate/Lean or independent review is claimed.