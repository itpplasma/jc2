# Independent Luna Max review of the other-double-root repair

18 September 2026. **PASS WITH EXPLICIT SCOPE.** This independent Luna Max
review covers the two-file worktree patch for
`A0=(u-a)^4(u-c)^2`, `h=c-a!=0`, `B0=b(u-c)^2`, `b!=0`, and `lambda!=0`.
The review base is commit `6fe286b896dcd1246515881039d75885872f50d1`; the
review-input patch digest is
`ebda67b39a8ff35027deef4e93262572b10b6964088b77b73a2015895877e4e6`.

## Independent result

No invalid bridge was found within this scope. The checker passes and the
packet-13 reconstruction is position-honest. Since `F_t(0,0)=2h^4`, the
double-root polar is a smooth graph. The complete continuation case split is:

- `g5=0` gives `X=0` or `X=2h^4`.
- `X=0` gives `g6=b^2/(2h^4)!=0`.
- `X=2h^4` gives `g6=R/(2h^4)`; continuation requires `R=0`.
- Modulo `R`, `g7=0` gives `Y=0`.
- Modulo `R,Y`, `g8=0` gives `c=0` or `8c=17h`.
- On `g3=0`, `lambda=d0-2bc=-bc`, so legality excludes `c=0`.
- At `8c=17h`, modulo `R`, `g9=1105b/(128h^2)!=0`.

Therefore `I_c<=9`. At the fourfold root, `B0(a)=bh^2!=0` gives `I_a=3`,
so the coupled contribution is at most `12<24`.

## Explicit scope limits

The `b=0` case is `B0=0` and remains covered by note 03, not this repair.
The case `h=0` merges the roots and is not `[4,2]`. Other quadratic-`B`
distributions and the complete `[4,2]` exclusion are not reviewed or claimed
here.
