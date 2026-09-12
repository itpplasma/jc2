# Signed-strip application of the Keller chart theorem

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This applies the polynomial-chart endpoint theorem to an actual zero-end
signed-strip branch, under the standing full-tail hypotheses. Put

    Delta=beta-alpha, p=d*a, q=d*b, gcd(a,b)=1,
    t=z^alpha Y+kappa*z^(-Delta), x=z^beta,
    w=z^Delta*t=xY+kappa.

The signed-strip rectangle gives `j-i<=p*Delta` for every monomial `x^iY^j`
of `P`, and the analogous bound for `Q`. Therefore

    Ahat=x^(p*Delta) P(x,(w-kappa)/x),
    Bhat=x^(q*Delta) Q(x,(w-kappa)/x)

are polynomials in `C[x,w]`. After translating `W=w-kappa`,

    A(x,W)=Ahat(x,W+kappa)=x^(a*(d*Delta))P(x,W/x),
    B(x,W)=Bhat(x,W+kappa)=x^(b*(d*Delta))Q(x,W/x).

Thus the polynomial-chart theorem applies with chart parameter
`d_chart=d*Delta`.

The common endpoint powers are forced by the full Keller equation; they are not
an extra endpoint hypothesis. The exact hatted equation is

    (x*Ahat_x-p*Delta*Ahat)Bhat_w
      -Ahat_w(x*Bhat_x-q*Delta*Bhat)=x^((p+q)*Delta).       (3)

At `x=0`, its right side vanishes and the monic endpoint rows satisfy

    q*Ahat_0' * Bhat_0-p*Ahat_0 * Bhat_0'=0.                (4)

Writing `p=d*a`, `q=d*b`, `gcd(a,b)=1`, integration in `w` gives
`Ahat_0^b=Bhat_0^a`. Unique factorization and monicity therefore give a monic
`G` with

    Ahat_0=G^a,  Bhat_0=G^b.                                (5)

This removes the common-endpoint-power part of the chart-construction gap once
the signed-strip polynomiality and the full Keller equation are available.

The full canonical tail boundary is essential. With constant Magnus
coefficients and

    R_1=...=R_(p-1)=0,
    R_p=eta*z^Delta*t+rho,

the canonical D-adic normal form gives the first nonzero negative tail and the
source-chart bracket calculation gives

    J(P,Q)=p*Delta*eta.

Hence the normalized Keller value `J(P,Q)=1` corresponds to
`eta=(p*Delta)^(-1)`. No post-scalar tail is set to zero in this implication.

Under these standing hypotheses, unique factorization and the monic endpoint
rows give the chart theorem’s exact conclusion

    G^(a-i) | [x^i]Ahat       (i<a),
    G^(b-j) | [x^j]Bhat       (j<b).

This removes chart construction as the missing bridge for the actual
zero-end signed-strip branch. The remaining arbitrary-p,q gap is narrower:
full scalar-tail compatibility must still be established on the unrestricted
branch, the opposite endpoint and later normal defects must be coupled, and
the boundary Newton face at `i=a` only gives a shared binomial parameter
`lambda_xi`, not its vanishing.

Replay: `check_signed_strip_keller_chart_bridge.py`.
