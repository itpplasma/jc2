# R25 first native cokernel: terminal-origin control and corrected frontier

17 September 2026. **EXACT NATIVE CONTROL / AUTHOR ANALYSIS.** Terminal verdict **OPEN**.

This note records the first exact calculation requested by the R25 native-algebraization programme and, more importantly, a control that prevents a false promotion.

The first calculation was initially tempting to read as a one-dimensional cokernel obstruction after putting the quadratic-cubic terminal pair into the centered nodal normal form. That reading is **not native-invariant**. The affine change of the terminal coordinate `W` used in R24 to center the quadratic changes the native admissible subspaces. Once the terminal-origin parameter is retained, the same restricted Bezout map is generically surjective.

The durable result is therefore a correction: **do not quotient the terminal affine `W`-origin before deriving the native spaces.** The exact native restricted cokernel must be computed in the raw terminal coordinate, or the induced transformation of the native spaces must be carried along.

This is a substantive narrowing of the R25 frontier, not a JC2 proof.

## Working packet

**TERMINAL CLAIM.** Exclude every literal RNS survivor, or algebraize one to an exact polynomial Keller counterexample.

**ESTABLISHED.** R24 globalizes the common root through `j=delta+1`; the first support-allowed nonnative root term is at `j=delta+2`, where `t^2 z=1/y`. R25 shows unrestricted one-variable Bezout rows are saturated.

**FIRST GAP.** Derive the actual finite-dimensional terminal coefficient spaces from the original rectangles **before** any non-native tangent/affine quotient, then test the exact Keller endpoint class.

**FALSIFIER.** A formal affine recentering of `W` can turn a codimension-one restricted map into a surjective one.

**CHECK.** `check_first_native_cokernel.py` derives the raw spaces from the rectangles, verifies explicit original-polynomial witnesses, and checks the prefix and terminal-origin rank controls exactly.

## 1. Raw first-boundary spaces in the smallest sector

Restrict to

```text
(u,v;r,s)=(2,3;2,3), delta=4.
```

A determinant-one diagonal source scaling normalizes the chosen nonzero face root to `1`. In the raw R24 chart

```text
x=t z,  y=t^-2 z^-1,  z=x^2 y,
```

write the pre-splitting common prefix

```text
h(t)=1+A t^2+B t^3,  z=h(t)+t^4 W.                   (1)
```

Here `d1=0` is the R24 even-`u` result. For a native monomial,

```text
x^i y^k = t^(i-2k) z^(i-k).                           (2)
```

Define `V_6^P,V_6^Q` to be the fresh `t^6` coefficients of polynomials in the literal rectangles `0<=i<=4,0<=k<=6` and `0<=i<=6,0<=k<=9`, respectively, after requiring every lower terminal coefficient to vanish.

For `A=B=0`, exact elimination gives

```text
V_6^P=span(W,W^2),
V_6^Q=span(1,W,W^2,W^3).                              (3)
```

Literal native witnesses are

```text
x^2(x^2 y-1)       -> t^6 W   + O(t^7),
y(x^2 y-1)^2       -> t^6 W^2 + O(t^7),
x^6                 -> t^6     + O(t^7),
y^3(x^2 y-1)^3     -> t^6 W^3 + O(t^7).               (4)
```

So (3) is original-ring information, not a formal degree count.

## 2. Why the centered nodal calculation is not a native obstruction

If one now **formally centers** the terminal quadratic and writes

```text
A0(W)=W^2,
B0(W)=beta W^3+bW,  beta*b!=0,
```

the restricted operator

```text
T_6(u,v)=u(3 beta W^2+b)-2Wv                          (5)
```

maps (3) onto `span(W,W^2,W^3,W^4)`, leaving the constant coefficient as a one-dimensional cokernel.

Together with the centered R24 jet

```text
P=W^2+a_* t^3+O(t^4),
Q=beta W^3+bW+(3/2) beta a_* W t^3+O(t^4),
```

one finds `F_6=(9/2) beta a_*^2`, while the centered constant-prefix determinant has no `t^5` coefficient. In the **centered formal coordinate** the row therefore has a nonzero constant obstruction.

That is not yet a native theorem, because the centering of `W` is exactly one of the tangent/affine operations whose original-ring legality was left open by R24.

Retain the raw native `W`-origin and let the critical point of the terminal quadratic be displaced by `c`:

```text
A0=(W-c)^2,
B0=beta (W-c)^3+b(W-c).                               (6)
```

The native spaces are still (3), because they came from the raw substitution (1). The corresponding restricted map is

```text
T_6,c(u,v)=u(3 beta (W-c)^2+b)-2(W-c)v.               (7)
```

For `c=0` it has rank `4`, reproducing the centered calculation. For every `c!=0` it has rank `5` onto `C[W]_(<=4)`. An exact maximal minor is

```text
16*b*c^2.                                              (8)
```

Thus the apparent constant cokernel is destroyed by a nonzero terminal-origin displacement.

This control is decisive: the first native cokernel cannot be computed after silently replacing the raw terminal coordinate by the centered nodal coordinate.

## 3. Prefix dependence gives the same warning

The pre-splitting prefix itself also changes the native spaces.

If `B=0,A!=0`,

```text
V_6^P=span(W-2A^2,(W-2A^2)(W+A^2)),
V_6^Q=V_6^P + span(1,(W-A^2)^3).                      (9)
```

For the centered nodal derivatives, a maximal restricted-Bezout minor is `-32 A^2 b`, so the map is already surjective.

If `B!=0`, exact elimination gives a constant direction in `V_6^P` and `V_6^Q=C[W]_(<=3)`, again forcing surjectivity at the first boundary.

At `A=1,B=0`, explicit original-polynomial directions include

```text
x^2(x^2y-x^2-1)
  -> t^6(W-2)+O(t^7),
(x^2y-x^2-1)(x^2y^2+x^2y+x^2-y-2)
  -> t^6(W-2)(W+1)+O(t^7),
x^6
  -> t^6+O(t^7),
(x^2y^2-y-1)^3
  -> t^6(W-1)^3+O(t^7).                              (10)
```

Again, these are native polynomial witnesses.

## 4. Corrected conclusion

The first-boundary computation does **not** yet exclude a genuine RNS stratum.

What it proves is the following control structure:

1. in the raw constant-preprefix coordinate, the native spaces are exactly (3);
2. after centered nodal normalization, those spaces exhibit a one-dimensional constant cokernel;
3. but a nonzero raw terminal-origin displacement `c` makes the restricted map surjective;
4. any nonzero allowed preprefix coefficient `A` or `B` also supplies enough native directions to saturate the centered first-boundary map.

Therefore a proof that uses the centered cokernel must first establish, in the original native algebra, that the required terminal affine shift is zero (or transport the native spaces through that shift). R24 supplies no such legal source-coordinate theorem.

This is exactly the distinction R25 was supposed to preserve: native algebraization data cannot be quotiented away as a formal tangent convenience.

## 5. Revised next action

Do **not** advance to the next terminal row yet.

First derive the raw terminal pair and the native admissible spaces simultaneously, retaining:

- the order-`delta` terminal-origin/mean parameter;
- the lower `t`-dependent affine tangent terms used by the R24 quadratic normalization;
- the exact transformation of `V_n^P,V_n^Q` under any permitted recentering;
- the full scalar-Faber/Laurent-cancellation constraints.

The acceptance test is coordinate-invariant: a proposed cokernel functional must be defined on the raw native coefficient spaces and remain nonzero after every terminal affine change that is actually induced by the same original polynomial data.

If this corrected first-boundary map is generically surjective, follow the R25 stop rule and move to the off-diagonal collision/conductor producer rather than extending a coordinate-dependent row staircase.

No polynomial inverse and no genuine polynomial Keller counterexample is obtained here.
