# Lane B — sharpness of the finite coordinate-trace cutoff

19 September 2026. **EXACT-COMPUTATION-SCOPED / NEGATIVE CONTROL.**
This note is a calibration for the positive trace branch; it is not a Keller
counterexample and it does not advance JC2.

## CLAIM / SCOPE

For every integer `N>=2`, consider the plane polynomial map

```text
F_N=(P,Q)=(x*y, y^N): A^2_C -> A^2_C,
```

and write `c=P`, `d=Q`. The map is dominant and generically finite of
geometric degree `N`, but is not finite. Nevertheless,

```text
Tr(x^k)=Tr(y^k)=0       (1<=k<N),
```

so all `2(N-1)` coordinate-power traces below the existing detector cutoff
are regular in `C[c,d]`. At the endpoint,

```text
Tr(x^N)=N*c^N/d,    Tr(y^N)=N*d.
```

Thus the statement

> regularity of `Tr(x^k)` and `Tr(y^k)` for `1<=k<N` forces a dominant
> generically finite plane map to be finite

is false for every `N>=2`. The exponent `N` in the existing finite detector
cannot be lowered for arbitrary dominant generically finite plane maps.

The scope is deliberately not Keller: `J(P,Q)=N*y^N=NQ`, not a nonzero
constant. No assertion here concerns a hypothetical Keller pair. In
particular, this control cannot refute a stronger trace-regularity theorem
whose hypotheses include `J(P,Q)=kappa!=0`; it only shows that such a theorem
would need that extra hypothesis (or another source restriction) rather than
the general finite-detector argument alone.

## FIELD AND DEGREE

Let

```text
A=C[c,d],       K=Frac(A),       L=C(x,y).
```

The identities `c=xy` and `d=y^N` give

```text
L=K(y),       y^N=d,       x=c/y.
```

The polynomial `T^N-d` is Eisenstein at the prime `d` in
`C(c)[d][T]`, hence irreducible over `K`. Therefore

```text
[L:K]=N.
```

The Jacobian is

```text
J(xy,y^N)=det[[y,x],[0,N*y^(N-1)]]=N*y^N,
```

which is nonzero, so the map is dominant in characteristic zero. A generic
fibre with `d!=0` consists of the `N` points

```text
y=zeta*d^(1/N),       x=c/y,       zeta^N=1.
```

The map is not finite: the fibre over `(c,d)=(0,0)` contains the affine line
`y=0`. On a generic `P=c` fibre with `c!=0`, the escaping description is
`x=c/y`, `d=y^N`, with `y->0`.

## TRACE CALCULATION

The `N` roots of `T^N-d` give, for every integer `k>=1`,

```text
Tr(y^k) = { 0,              N*d^(k/N),  if N divides k },
```

where the second case is written only when `N|k`. Since `x^k=c^k y^{-k}`,

```text
Tr(x^k) = { 0,              N*c^k*d^(-k/N),  if N divides k }.
```

For `1<=k<N`, neither exponent is divisible by `N`, so both traces vanish.
For `k=N`, `x^N=c^N/d` already lies in `K`, and its field trace is
`N*c^N/d`; this has a genuine pole on `d=0` because `d` does not divide
`c^N` in `C[c,d]`. The `y^N` trace is regular because `y^N=d`.

This is exactly the finite-detector pattern: every lower coordinate power is
blind to the `N`-sheet escaping orbit, while the first endpoint power records
it. No cancellation between different target poles is involved; there is one
finite escape value `d=0` on the generic `P=c` fibre.

## INDEPENDENT EXACT EVIDENCE

`check_sharp_coordinate_trace_cutoff.py` uses a quotient-algebra oracle,
independent of the R27 branch-residue checkers. On the basis
`1,y,...,y^(N-1)` of `K[y]/(y^N-d)`, it constructs the exact multiplication
matrices

```text
Y: y,                 X=(c/d)*Y^(N-1): x=c/y,
```

and computes matrix traces of all powers `1<=k<=N`. It separately checks the
finite-escape Laurent residue of

```text
x^k dQ/(Q-d) = c^k*y^(-k) * N*y^(N-1) dy/(y^N-d)
```

at `y=0`, as well as the Jacobian and the relation `XY=cI`. The matrix trace
and local-pole calculations are separate exact oracles.

The replay command is:

```text
python3 research/r30-general-polar-rules/112-positive-trace-lane/check_sharp_coordinate_trace_cutoff.py
```

The checker covers `N=2,...,8`; the displayed formulas prove the all-`N`
statement.

## FIRST UNSUPPORTED BRIDGE

There is no unsupported bridge inside this countercontrol: dominance, degree,
nonfiniteness, traces, and the finite pole are all explicit. The first open
step for any stronger use would be a **Keller-specific** theorem upgrading
lower-power trace regularity to finiteness, or excluding this cancellation
pattern under `J(P,Q)=kappa`. No such upgrade is claimed or supplied here.

## STOP CONDITION

Stop this lane at the sharpness result. Do not promote `F_N` to a Keller
control, do not infer a nonfinite Keller map, and do not use the family to
claim any restriction on an actual RNS/Keller source. The useful handoff is
only that the existing endpoint range `1<=k<=N` is quantitatively necessary
for the unrestricted dominant-generically-finite plane setting.
