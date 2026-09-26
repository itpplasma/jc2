# Independent review: W2 support correction

**Outcome: PASS WITH SCOPE; one wording qualification.** The displayed `U,V` satisfy `J1=0`, but their second-order power coefficient fails the required coefficientwise support row.

With the packet's exact `p,q,r,v,U,V`, direct rational expansion gives

```text
W2 = [s^2](Q^2-P^3) = v^2 + 2*q*V - 3*p*r^2 - 3*p^2*U,
[t^10]W2 = -107639447832/18420660721,
[t^9] W2 = -754224614190/18420660721.
```

`deg_t(W2)=10`; the coefficients of `t^11` through `t^18` vanish. Independently, the exact `J1` residual is zero. Thus the displayed second jets satisfy the Jacobian row but fail `deg_t([s^2](Q^2-P^3))<=8`. The first failure by normal order is already at `s^2`, with `t^10` the leading offending term in that row.

The `t^33` qualification is important. The old verifier still confirms that, for its particular full polynomial extension, `[t^33](Q^2-P^3)=-193599756288*s^18/18420660721`, while the `t^34,t^35,t^36` coefficients vanish. So `t^33` remains the first nonzero term when scanning the *full polynomial by descending t-degree*. It is not the first failed *coefficientwise-in-s support row*: the `s^2` row already fails at `t^10`. The erratum is correct to move the support failure to order `s^2`; any unqualified claim that `t^33` is not first should specify this distinction.

I ran the corrected collision-prefix verifier successfully. For its one displayed `d=6,h=2,k=3` collision prefix it checks the endpoint collision and exact same-pair realization in `I=C[t,st,s^2*t,c]`, Jacobian rows `s^0..s^4`, power-support rows `s^0..s^5`, and the terminal degrees. Holding those lower jets and the prescribed leading coefficient fixed, its unrestricted degree-compatible order-six correction ansatz has 30 unknowns; the 36 equations from the next Jacobian row and forbidden power coefficients `t^9..t^23` have coefficient/augmented ranks `27/28`. This rules out that order-six repair for that fixed prefix, even before membership restrictions. It does not exclude another lower collision jet, all resonant branches, or an actual Keller source.
