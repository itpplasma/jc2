# Corrected J2 gate on the full quintic-simple A1 family

25 September 2026. **Exact family characterization and a same-prefix
survivor.** For the frozen roots and degrees below, the corrected J2 gate is
not empty after varying the entire degree-34 root-divisible A1 family, the
R2 top-cap parameter, and the nonzero J1 forcing constant. The gate has an
exact congruence description; this is not a full-array or source result.

## Scope and complete prefix parametrization

Keep the selected `q_chart=1,n=3,beta=s` carrier, the original marked
coordinate `s`, and

```text
x=s-2, y=s-5, rho=x^5*y, d=4, h=3, k=2,
p=12, q=8, w=6, D=18, lambda=1,
A0=rho^6, B0=rho^4, G0=rho^3.
```

The two marked roots remain `2` and `5`; neither is moved to `s=0`. Write
`H` for any monic degree-16 polynomial. The full degree-34 root-divisible
first row and its same-pair companions are

```text
A1=12*x^15*y^3*H,                 B1=(2/3)*rho^(-2)*A1,
Z=eta*(2*x+3)/(27*x^4),           G1=6*H+G0*Z,
kappa=-2*eta,                     eta in C^*.
```

These are all first-row `A1` choices: the two-root divisor is `x^15*y^3`,
the top P cap fixes the leading coefficient to 12, and the remaining factor
is exactly an arbitrary monic degree-16 `H`. The J1 row gives
`E1=-6*eta*rho^8=3*kappa*B0^2`; thus `eta` is the retained nonzero J1
integration/forcing constant.

Every polynomial R2 completion is parameterized by a polynomial `K`:

```text
A2=24*H^2+rho^2*K,                 B2=(2/3)*K.
```

Indeed `A1^2/(6*A0)=24H^2`, and subtraction of this particular R2 solution
reduces the homogeneous row to `delta(A2)=(3/2)*rho^2*delta(B2)`. The P-side
`H^P_(p-2)` top cap fixes exactly

```text
K_20=42,  K_19=84*H_15+1260,
```

where `H_15=[s^15]H`; the lower coefficients of `K` remain free. R1 and the
first P/Q caps follow from the displayed leading terms. The reviewed
coefficient-order implication supplies the Q-side second cap from R1, R2,
and this P cap.

## Exact corrected-J2 gate for the whole family

Use the corrected residual

```text
F2=(w-1)A1'*G1-(p-1)A1*G1'
   +w*A2'*G0-(p-2)A2*G0'
   -h*(h-1)*kappa*B0^(h-2)*B1.
```

The reviewed J1/R1 normal form gives, with `a1=A1/A0` and
`T=rho'/rho`,

```text
F2/(A0*G0)=M'+T*M,
M=-1/2*a1^2+6*K/rho^4+5*a1*Z.
```

Here `A0*G0=rho^9`; hence the corrected root gate
`x^29*y^5 | F2` is equivalent to `ord_x(M)>=-15` and
`ord_y(M)>=-3`. Multiplying by `rho^4` turns these into divisibility by
`rho=x^5*y`. The `Z` term contributes a multiple of `rho` once the gate
holds. Since

```text
rho^4*a1^2 = 144*(H/rho)^2
```

the exact necessary and sufficient conditions on this entire prefix are

```text
rho | H,       K = 12*(H/rho)^2 + rho*L  for some polynomial L.
```

The first condition is forced locally: if `ord_2(H)<5` or `ord_5(H)<1`,
the square term in `M` has a pole too large for the gate, and polynomial `K`
cannot cancel it. Once `rho|H`, the second condition is precisely the
remaining local cancellation modulo `x^5` and `y`. It includes every
possible cancellation between the square and K terms; no generic-root or
noncancellation assumption is used. The J1 constant `eta` is unrestricted
apart from `eta!=0` because its term is already divisible by `rho` in this
test.

This characterization is compatible with the fixed top cap for every monic
`H` divisible by `rho`. Since `H/rho` is monic of degree 10, the cap on `K`
is equivalent to

```text
deg(L)=14,  L_14=30,  L_13=60*H_15+1350;
```

all lower coefficients of `L` are free at this gate. Thus the full gate
locus is nonempty and has an explicit free-polynomial description.

## Exact survivor and limits

Take

```text
H=rho*(s+1)^10,
L=30*s^14+1050*s^13,
K=12*(s+1)^20+rho*L,
eta=1,  kappa=-2.
```

This preserves the same two marked roots and leaves the coordinate `s`
unchanged. Exact rational-polynomial arithmetic gives `R1=R2=0`; all P/Q
second top caps hold. The corrected residual satisfies

```text
F2 = x^29*y^5 * Q(s),
Q(2)=1636761600,  Q(5)=-52734375000000.
```

Thus the gate holds with exact orders `(29,5)`. The normalized J2 differential
equation has the polynomial solution `G2=(G0/12)*M` (plus any constant
multiple of `rho^2`); this solution has degree 14 and leading coefficient
15. It satisfies the exact corrected J2 row, and its G-side second top-cap
degree bound also holds.

This is a same-prefix survivor for corrected J2 and the stated top caps. It
does not assert that this `G2` equals the later common-power coefficient
`[z^20](B^3-A^2)`. The remaining power rows, lower membership rows, bottom
coefficients, and both ordinary-t endpoints are still imposed on any full
array and have not been solved here. No profile-wide exclusion, chart
admission, source transfer, W16, or JC2 conclusion follows.

The adjacent exact verifier checks the complete parameter identities,
top-cap coefficients, corrected gate factor and local orders, polynomial
J2 solution, and a constant-K mutation that keeps the top caps but fails the
gate. Fresh independent review is required before integration or promotion.
