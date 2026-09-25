# Independent review: quintic-root E2 valuation at (h,k)=(2,5)

**VERDICT: PASS WITH SCOPE.** The stated same-array E2 argument forces
`ord_(s=a)(A1) >= ceil(5(d-2)/4)` for the selected `(h,k)=(2,5)` branch.
The extension argument correctly identifies why this particular below-`M-1`
valuation separation yields no order bound in the other residual `k>=2h`
cases. This is a necessary narrowing only; it does not settle any full array.

## Frozen scope and integrity

The audited result is
`research/jobs/W16/delta-one-survivor-lifts/quintic-root/children/e2-leading-valuation-k25-20260925/result.md`,
SHA-256 `1dda7c832db5b8638536b991312386829ee2dd66b5e0a97a273ab4f730219c4e`.
Its candidate patch SHA-256 is
`f27dccab0024e2746595264c0c1feea9294239ef48d6cd5549695e04c3036737`,
matching the child freeze and worktree-patch digest. The frozen base
`16f152f6f5e430ddeea25de90f6a3b0c50b8ffc2` exists. The current HEAD at this
review is `dc300bdeea4182e2f8f3f548cbf42b2780ea92ad`; it is later than that
base, but all 20 input hashes and both artifact hashes recorded in the child
freeze match the current files. No exact executable verifier is supplied;
the claim is an exact symbolic valuation calculation.

I use the already reviewed selected `q_chart=1,n=3,beta=s` quintic-root
scope, even `d>=6`, and same polynomial coefficient arrays. The E1/G1
correction and root-order profile are imported only in their reviewed scope.
No source transfer or full-pair claim is used.

## Independent reconstruction for (2,5)

Here `p=2d`, `w=3d+2`, `M=5p/2=5d`, and `C=5w/2=15d/2+5`.
Also `D=d(h+k)-2=7d-2>2`, so R1 is an unshifted power row and gives
`B1=(5 beta/(2 alpha))*x^(15d/2) A1`. Specializing the reviewed E1
identity gives

```text
G1 = (w*c0/(p*alpha))*x^(5d/2+5) A1
     - (c0*eta/(3*sigma))*x^(15d/2+1).
```

Let `v=ord_x(A1)` be finite and suppose `v<5d-4`. The first summand of G1
then has order `r=v+5d/2+5`, strictly below the second summand's order
`15d/2+1`. Its leading coefficient is nonzero, so `ord(G1)=r`. If
`A1=a*x^v+...` and `G1=g*x^r+...`, the leading coefficient of
`S=(w-1)A1'G1-(p-1)A1G1'` is

```text
a*g*((w-1)v-(p-1)r)
 = a*g*(d+2)*(v-(5d-5/2)).
```

Both `a` and `g` are nonzero, and `5d-5/2` is not an integer. Thus this
coefficient cannot vanish and `ord(S)=v+r-1=2v+5d/2+4`.

The other E2 terms have orders at least `M-1`: the `(A0,G2)` term has order
at least `M-1` by polynomiality of G2; the `(A2,G0)` term has order at
least `C-1>M-1` by polynomiality of A2; and the right side `2*kappa*B1`
has order `15d/2+v>M-1`. Consequently E2 cannot hold when

```text
2v+5d/2+4 < M-1=5d-1,
equivalently v < 5(d-2)/4.
```

Combining this with the dominance assumption is valid: for `d>=6`,
`5(d-2)/4 < 5d-4`. Since `v` is integral, the necessary order is
`v>=ceil(5(d-2)/4)`. If `A1=0`, the infinite-order convention satisfies the
same conclusion directly. The examples `d=6 -> v>=5` and `d=8 -> v>=8`
are correct. No parity issue remains: the displayed monomial exponents are
integers for even `d`, while the nonvanishing comparison value is a
half-integer.

## Remaining `k>=2h` cases and scope

For `k>=2h`, `w-p=d(k(h-1)-2h)+2>0`. Moreover, since `d>=6`,
`w<2p` is equivalent to `hk-h-k<2h`, or `k(h-1)<3h`. If `h>=3`,
`k(h-1)>=2h(h-1)>=4h`; if `h=2`, the inequality and coprimality leave
only `k=5`. Thus `(2,5)` is exactly the exceptional case with `w<2p`;
in all other residual cases `w>=2p`, hence `C>=2M`.

For those other cases, if `v<M-4`, the first G1 summand is lower and
`ord(S)>=C-M+2v-1>=M-1`. If `v>=M-4`, both G1 summands have order at
least `C-4`, so `ord(S)>=C+v-5>=M-1` (here `M>=30`). The `(A0,G2)`
term is at least `M-1`; the `(A2,G0)` term is at least `C-1`; and the E2
right side has order `(5d/2)*(k(h-1)-h)+v >= M`. Therefore this valuation
test isolates no known E2 term below `M-1` in the remaining cases. It gives
no A1 order bound there, but does not assert E2 solvability.

**FIRST INVALID BRIDGE:** None in the stated calculation.

**BOUNDARY:** For `(2,5)`, this is only a necessary local-order condition.
R2 and later power rows, E3 onward, every literal membership row, and both
lowest-t endpoint equations remain unsolved. The result establishes neither
full-array incompatibility nor existence. For other `k>=2h`, only the
failure of this particular low-order separation is established. No chart
admission, literal target integrality, or JC2 conclusion follows.
