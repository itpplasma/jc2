# Luna Max review — q=3 source/mate adapter blocker

19 September 2026. **PASS WITH SCOPE.** This is an independent review of
`71-q3-source-mate-adapter-blocker.md` and its checker. Both cited exact
controls pass, and a separate symbolic replay confirms the support,
Groebner, Jacobian, and terminal-order claims. The note is a bounded
source/mate obstruction control only: the source-faithful q=3 Keller adapter
remains **OPEN**. No PLAN or proof-graph edit was made.

## Frozen inputs and hashes

The reviewed base is

```text
754cc0b5f7f89f17be19bf167e2a24f3e2bbe822
```

The current reviewed bytes have these SHA-256 hashes:

```text
744971810fac3e6754f6165d9354b0248021f0ec947e58d460760d25140da55c  71-q3-source-mate-adapter-blocker.md
cf44c86479b26860b7eb26125ff28a354f023ef1e526c8169af82bebf874afcd  check_q3_source_mate_adapter_blocker.py
bd7087e88131912e325fb0c27a8f6c1fdfac896df265b4e5448aeb0700222e4b  ../r24-common-prefix/check_native_degenerate_cusp_control.py
a767bf6b61e7de9aeb955bbd26d87013f3406afcab6af73f8e259eabc9925d52  ../r24-common-prefix/04-native-degenerate-cusp-control.md
3d39661bd9adaeb86ba53e5c9e2f38051e194e3bc4ed028ea29f2a4de6e74404  ../r24-common-prefix/24-q3-source-bridge-current-main-obstruction.md
adbcd3861df7b001897f70d02ca4eaeff3aa253e16845f696d3948e7c3346f4c  ../r24-common-prefix/25-q3-source-bridge-current-main-obstruction-luna-review.md
```

## P-only prefix control

For

```text
H=y^2*(x^2*y-1),  K=H+y+x*y,  P_ctrl=K^2+K+x,
```

direct expansion has 13 nonzero terms in the literal rectangle
`0<=i<=4`, `0<=j<=6`, with `[x^4*y^6]P_ctrl=1`. Substitution
`x=T*Z`, `y=T^(-2)*Z^(-1)` gives exactly

```text
T^4*K=(Z-1)/Z^2+T^2/Z+T^3.
```

With `Z=1+u`, substituting `u_0=-T^2-T^3` into

```text
E=u/(1+u)^2+T^2/(1+u)+T^3
```

has residual order four. The selected prefix is therefore
`h(T)=1-T^2-T^3+O(T^4)`, as stated.

The exact lexicographic Groebner basis of `(P_x,P_y)` is the displayed pair
`(L,R)` in the note. The independent replay confirms that the ideal is
zero-dimensional and proper, and that `R` is nonconstant of degree nine.
Hence `R` has a complex root and the linear polynomial `L` supplies a finite
`x`; this is an affine common critical point of `P_ctrl`. At that point
`J(P_ctrl,Q)=0` for every polynomial `Q`, so this P-only control cannot be
the first coordinate of a Keller pair. The support/face/prefix conclusion is
valid precisely at this P-only scope.

## Native polynomial shadow

For `z=x^2*y`, `H=y^2*(z-1)`, and `15*c^3=1`, the pair

```text
P=H^2+2*c*x,
Q=H^5+H^4+c*x*(5*H^3+4*H^2)+c^2*x^2*(4+(15/2)*H)
```

has exact support in `[0,4]x[0,6]` and `[0,10]x[0,15]`, respectively, and
both northeast coefficients are one. The two exact replays agree on the
terminal substitution `x=T*Z`, `y=T^(-2)*Z^(-1)`, `Z=1+T^4*W`:

```text
P=W^2+2*c*T-4*W^3*T^4+2*c*W*T^5+O(T^7),
Q=W^5+W^4+c*(5*W^3+4*W^2)*T
  +c^2*(4+(15/2)*W)*T^2
  -(10*W^6+8*W^5)*T^4
  -c*(25*W^4+12*W^3)*T^5
  +8*c^2*W*T^6+O(T^7).
```

The terminal leading pair has `gcd((W^2)',(W^5+W^4)')=W`, with
`Wr(2,5W^3+4W^2)(0)=0`, and the first leakage class is `h_1=c`, nonzero
modulo `(W)` because `15*c^3=1`.

Independent differentiation gives

```text
J(P,Q)=15*c^3*z*(3*z-2),
J(P,Q)|_(15*c^3=1)-1=(z-1)*(3*z+1),
```

so this actual polynomial pair is not Keller. The correction
`Q_plus=Q+(2/7)*x^7` remains in the Q rectangle, leaves the leading face and
first leakage row unchanged, and has exact defect

```text
J(P,Q_plus)-1=-(z-1)^2*(12*z^3+4*z^2+4*z+1).
```

The independent terminal expansion gives zero defect rows below `T^10` and
leading coefficient `-21*W^2` at `T^10`; before the correction the first
mismatch is `4*W` at `T^6`. Thus the finite terminal shadow is genuinely
support-legal but remains non-Keller.

## Replays

The two cited commands exited successfully:

```text
python3 research/r30-general-polar-rules/check_q3_source_mate_adapter_blocker.py
PASS bounded q=3 source/mate adapter controls
P-only prefix/critical-point control: proper zero-dimensional critical ideal;
  Keller mate possible: False
native polynomial shadow control: leakage h_1=c at g=W;
  Jacobian defect (z-1)(3z+1); corrected first terminal mismatch T^10;
  Keller: False
source-faithful q=3 Keller adapter: OPEN

python3 research/r24-common-prefix/check_native_degenerate_cusp_control.py
PASS native degenerate-cusp leakage control
first terminal mismatch before x^7 correction: 4*W at row k=6
first terminal mismatch after correction: -21*W^2 at row k=10
```

A separate exact SymPy audit, written independently of the new checker,
also passed all support, Groebner-properness, Jacobian-factorization,
coefficient-reduction, and terminal-order assertions.

## Verdict and boundary

**VERDICT: PASS WITH SCOPE.** The P-only control establishes an exact affine
critical point and therefore cannot be a Keller source. The native pair and
its `x^7` correction establish literal support, the leakage class, and a
delayed but nonzero global Jacobian defect. Neither is a Keller source or a
JC2 counterexample.

The first unsupported implication remains:

```text
literal q=3 RNS Keller source
  => maximal-span face + legal normalization + nonzero direct row
     + the retained-prefix/native coefficient family.
```

Support, polynomiality, a P-only face control, and any finite terminal shadow
do not supply that adapter. The source-faithful q=3 Keller adapter, arbitrary
passport coverage, constant-prefix assertion, and any unrestricted JC2
conclusion remain **OPEN**. No scoped repair to the candidate or checker was
necessary.
