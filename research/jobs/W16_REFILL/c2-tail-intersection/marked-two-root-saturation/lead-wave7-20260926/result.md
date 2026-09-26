# Marked-root saturation through the next tail row

26 September 2026. **Scoped mechanism block.** Keep the original distinct
marked roots `a != b` of `S=(s-a)^3(s-b)` and the unchanged arrays. At the
next later row `n=w+2`, since `g_n=0`, the same-array power/Jacobian equations
give

```text
N^P_n := -a0'*ell_n-(h/n)*b0^(h-1)*tau_n = r'*a_n,
N^Q_n := -b0'*ell_n-(k/n)*a0^(k-1)*tau_n = r'*b_n.
```

At either marked root `x=a,b`, these identities force numerator vanishing
only to the order of `r'` at `x`; if `r'(x) != 0`, they force no vanishing.
The stated hypotheses do not connect the roots of `S` to the roots of
`r'=(b0^h-a0^k)'`. The displayed rows also do not constrain `g_w`, which is
already fixed by the top data. Further `B_n` rows repeat divisibility by this
same `r'` with new full-prefix terms. Therefore this argument supplies no
combined marked-root order exceeding `deg(a_n)<=p+2n` or `deg(b_n)<=q+2n`.

The prescribed top coefficient `g_w` still has degree `2w` and marked-root
orders `3w/2` and `w/2`, summing exactly `2w`; it gives no excess order at the
top row. A stronger saturation proof needs an independently established
relation between the marked divisor and the bottom divisor `r'`. No root
normalization, full-array verdict, or W16/JC2 conclusion follows.

Worker: `/root/wave7_lead3_integrality/wave7_content_root`. This is an exact
row derivation and scoped block; the worker did not modify shared state or
promote the parent claim.
