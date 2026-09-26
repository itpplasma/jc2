# Correction: the m=6 E3 coefficient contains A3 G0'

25 September 2026. This dated correction preserves the original
`r3-e4-support-coupling-20260925` packet and its frozen hashes. It corrects
only that packet's claim excluding `ord_a(A1)=m+2` for `m>=6`: the checked
range is `m>=7`; the `m=6`, `ord_a(A1)=8` branch remains unresolved by these
rows.

## Exact correction

Keep the selected `q_chart=1,n=3,beta=s` simple-root carrier, `(h,k)=(2,3)`,
one unchanged array, arbitrary marked root `a`, and `x=s-a` only for Taylor
coefficients. Assume an array satisfies the reviewed cut and suppose
`ord_a(A1)=m+2`, with leading coefficient
`c1=[x^(m+2)]A1!=0`. The prior E2 calculation gives

```text
c_{2,2}=c_{2,3}=0,
g3=[x^3]G1=gamma*(m+1)*c1/(2m*alpha),
c24=[x^4]A2=(m-1)*c1^2/(4m*alpha) != 0.
```

The full E3 row includes the `(i,j)=(3,0)` pair
`w*A3'*G0-(p-3)*A3*G0'`. Its constant-in-`A3` part contributes to
`[x^6]E3` exactly when `m=6`. Including every pair in E3 and the R2-derived
right side gives

```text
[x^6](E3-2*kappa*B2)
  = 2*(5-2m)*c24*g3 - 1_{m=6}*147*gamma*A3(a).
```

Indeed, the omitted term is
`-(p-3)*A3(a)*G0' = -(4m-3)*(m+1)*gamma*A3(a)*x^m + ...`.
At `m=6` its coefficient is `-147*gamma*A3(a)`. The right side has no
`x^6` term because `B2=O(x^(m+4))` in this subbranch.

For `m=6`, E3 therefore determines

```text
A3(a) = -2*c24*g3/(21*gamma)
       = -35*c1^3/(3024*alpha^2).
```

This is a compatible value in that coefficient equation, not an exclusion;
the full array and literal membership rows remain untested for this branch.

For every integer `m>=7`, the omitted pair starts at Taylor order `x^m`,
strictly above `x^6`. Thus the complete coefficient is
`2*(5-2m)*c24*g3`, which is nonzero since `alpha,gamma,c1!=0` and
`m>=7`. This excludes `ord_a(A1)=m+2` for every `m>=7`, every marked
`a`, and every same-array candidate in the stated conditional carrier and
reviewed leading profile. The remaining valuation alternatives are
`ord_a(A1)>=m+3` or `A1=0`. No exclusion is claimed at `m=6` or for the
whole simple-root branch.

## Verification and preserved provenance

`verify_correction.py` constructs the complete E3 coefficient, retaining
generic `A3`, `G2`, `G3` and higher Taylor terms. It checks the `m=6` value
solved for `A3(a)` and the nonzero full coefficient for `m=7,8,12`, after
substituting the exact E2 value of `c24`. It also reconstructs the E2
coefficient used to determine `c24`; all checks use exact SymPy arithmetic.

The original packet was not edited. Its frozen patch SHA-256 is
`070274f883f37d40b41e26ee27e889eaa0aebce5e3ab46b8b0e5683da847f95c`, its
result SHA-256 is
`decd800d434b04350d2b94b75a9cbe447c2f6a6b93010d80de7001ea71f533b6`, and
its verifier SHA-256 is
`d0cf2d2db4ec0fab17e7b9849d0b79ff74fe909c77eba72f510a9a61af154910`.
This correction supersedes only the `m>=6` scope of that exclusion claim;
the separate `m=3` root-coefficient control and the support-row equation are
unchanged. Exact base and input hashes for this correction are in
`freeze.json`. Fresh independent review is requested before reuse of the
corrected narrowing.
