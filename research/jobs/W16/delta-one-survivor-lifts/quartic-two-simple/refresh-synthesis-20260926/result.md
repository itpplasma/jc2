# Refreshed quartic two-simple reduction

**Disposition: narrowing; full compatible lift unresolved.** This synthesis
applies the reviewed vertical-content criterion to the corrected first layer
and checks its exact next-row consequences. It keeps the same source pair
`P,Q in C[s,t]`, exact `J_(s,t)=kappa in C*`, the selected `q_chart=1,n=3`
carrier, and literal membership coordinate `s`. Here `x=s-a` is only notation.

The scoped obstruction in `astra-xhigh-20260926T013522Z/result.md` excludes the
old `H=A1/A0=p/x^2` layer uniformly: at either simple root of
`F=x^2-delta^2`, its regularity contradicts the content derivative condition.
It also excludes the weak repair `p/x^2+epsilon/(x^2 F)` through the central
root condition. These are exclusions of those first layers, not of the profile.

For `H_epsilon=p/x^2+epsilon/(x^4 F)`, with `epsilon!=0`, the full linear
Wronskian factor has

```text
Xi=xi0+xi1*z,
xi0=C*x^4*F,
xi1=C*(x^2*F+epsilon/p+(D+1)*zeta*x*F/D).
```

At `x=0,+delta,-delta`, `xi0=0` while `xi1=C*epsilon/p!=0`. Thus the
vertical-content criterion's simultaneous-vanishing hypothesis does not
apply at any of the three leading-content roots. This establishes first-layer
compatibility for every nonzero epsilon; it supplies no later rows.

With `D>=18`, corrected `R2` is the zero-shift power row and gives

```text
B2=(k/h)*(B0/A0)*A2
   +B0/(h*x^4)*(binom(k,2)*p^2-binom(h,2)*q^2).
```

Writing `A2=binom(p,2)*A0/x^4+C2(s)`, the literal rows
`H^P_(p-2)` and `H^Q_(q-2)` require respectively
`deg C2<=3p-6` and `(B0/A0)C2` polynomial of degree at most `3q-6`.
These bounds can leave a nonempty family (in the retained `k>h` sample,
`B0/A0` is polynomial); they do not settle other membership rows or the
literal endpoints `A_p,B_q`.

The unresolved coupling is exact `J2` with this `R2`, both endpoint rows, and
`G2=[z^(D+2)](B(z)^h-lambda*A(z)^k)` from the complete power identity. No
solution or contradiction for that same-array system is established here.
The retired `R21-R27` fiber test is not applicable to the changed `A1` layer.
Next falsifier: eliminate the displayed `C2` family against this full support
coefficient and actual `A_p,B_q` in one fixed retained sample with
`epsilon!=0`, then impose further rows only if it survives. No source
admission, q>1 transfer, integrality, or W16/JC2 closure is claimed.

Evidence read: `continuation-epsilon-r2-j2-20260926/result.md`,
`astra-xhigh-20260926T013522Z/result.md`, and the reviewed
`W16/equality-strictness/vertical-content` criterion. This synthesis has no
new independent Luna review or verifier freeze.
