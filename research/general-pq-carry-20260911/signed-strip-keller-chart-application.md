# Signed-strip application of the Keller chart theorem

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted plane JC2 remains OPEN.

Assume an actual zero-end signed-strip branch with primitive coordinates

    x=z^beta,       t=z^alpha Y+kappa*z^(-Delta),
    Delta=beta-alpha,

and top powers `p=d*a`, `q=d*b`, where `gcd(a,b)=1`. Put
`w=z^Delta*t=xY+kappa`. The signed-strip rectangle gives
`j-i<=p*Delta` for every monomial `x^iY^j` of `P`, and analogously for `Q`.
Therefore

    Ahat=x^(p*Delta)P(x,(w-kappa)/x),
    Bhat=x^(q*Delta)Q(x,(w-kappa)/x)

are in `C[x,w]`. Their endpoint rows are the actual proper powers
`Ahat(0,w)=G(w)^a`, `Bhat(0,w)=G(w)^b`, when the standing endpoint hypotheses
hold. Translating `W=w-kappa` gives the polynomial chart with parameter
`d_chart=d*Delta`.

Applying the polynomial-chart theorem yields

    G^(a-i) | [x^i]Ahat       (i<a),
    G^(b-j) | [x^j]Bhat       (j<b).

The full canonical tail is essential in normalizing the Keller value: under
`R_1=...=R_(p-1)=0` and `R_p=eta*z^Delta*t+rho`, the source-chart bracket
calculation gives `J(P,Q)=p*Delta*eta`. Thus `J(P,Q)=1` fixes
`eta=(p*Delta)^(-1)` without setting later tail rows to zero.

This removes chart construction as a missing step for the actual zero-end
branch, conditionally on the signed-strip rectangle and actual endpoint-power
hypotheses. It does not attach the opposite endpoint, eliminate later normal
defects, or prove original-plane descent on the unrestricted branch.

Replay: `check_signed_strip_keller_chart_bridge.py`.
