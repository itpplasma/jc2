# R30 fiber-labelled valuation lemma — candidate

19 September 2026. **AUTHOR-PROOF / OPEN.** This note records a Luna Max
derivation for the reusable local valuation identity behind the q=3
fiber-labelled polar calculations. It is not independently reviewed and does
not promote the uniform fiber/delta programme.

## Frozen context and scope

The candidate was assembled on base commit
`d4f6bbeab5a95978de8331538e804e169dcdb390`. It uses the literal packet-13
q=3 notes and checkers already named by `R30_FIBER_LABELED_POLAR_DELTA_PROGRAMME`.
The statement below is local analytic algebra over `C`; no source-to-normal-form
bridge, global compactification theorem, or unrestricted JC2 implication is
claimed.

## Branchwise Euler valuation

Let `Psi(s,v)` be convergent near `(0,v_0)`, let

```text
F = Psi_v,             G = M*Psi - s*Psi_s,
f_c = Psi - c*s^M,
```

with `M >= 1`. Let `gamma` be a normalized branch of `F=0` through `s=0`
which is not contained in `s=0`. Write

```text
s = tau^n,
phi(tau) = Psi(tau^n,v(tau)),
N = ord_tau G(tau^n,v(tau)) < infinity.
```

If the branch occurs in `F` with polar multiplicity `e`, then along `gamma`

```text
phi' = n*tau^(n-1)*Psi_s,
G|gamma = M*phi - (tau/n)*phi'
       = (1/n)*sum_j (M*n-j)*a_j*tau^j,
```

for `phi=sum_j a_j*tau^j`. The resonant coefficient is

```text
K_gamma = a_(M*n).
```

The order `N` cannot equal `M*n`. Directly from the displayed coefficient
identity,

```text
ord_gamma(f_c) = N                         if N < M*n,
ord_gamma(f_c) = N                         if N > M*n and c=K_gamma,
ord_gamma(f_c) = M*n                       if N > M*n and c!=K_gamma.
```

The corresponding branch contributions are

```text
i_gamma(F,G)   = e*N,
i_gamma(F,f_c) = e*ord_gamma(f_c),
```

and must be summed over all normalized branches. If `N=infinity`, every
nonresonant coefficient vanishes and `phi=K_gamma*tau^(M*n)`; the branch is a
common local polar component. Thus infinite contact is precisely the excluded
common-component failure mode, rather than a source of an unbounded finite
capacity.

This identity is branch-labelled: it retains the ramification index `n`, the
polar multiplicity `e`, and the resonant critical value `K_gamma`. It does not
permit contacts belonging to different critical values to be charged to one
fiber.

## The Morse-to-delta special case and its limit

If additionally `Psi_vv(0,v_0) != 0`, the critical branch is smooth and simple,
so `n=e=1`. For a fiber `f_c` with local transverse Morse form,

```text
delta_gamma(f_c) = floor(ord_gamma(f_c)/2).
```

This conversion is not valid for a ramified branch merely from its polar order.
For example,

```text
Psi = v^4/4 - s^2*v,       M=4,
F = v^3-s^2,
s=tau^3,                   v=tau^2.
```

Here `phi=-3*tau^8/4`, `G=-tau^8`, `n=3`, `e=1`, `N=8<12`, and `K=0`.
The fiber `f_0=v*(v^3/4-s^2)` has delta `3`, whereas `floor(N/2)=4`.
Any uniform global theorem must therefore supply a ramified/non-Morse delta
conversion or separately control those branches.

## Replay on the literal q=3 double-root charts

For

```text
Psi=A0+s*B0+s^2*C0+s^3*D0+s^4*E0,
F=Psi_u,                         G=4*Psi-s*Psi_s,
```

at a double root `rho` of `A0`, `A0''(rho) != 0`; hence `n=e=1` and
`N=I_rho`. For `I_rho>4`, the resonant fiber has order `I_rho`, every other
fiber has order `4`, and the Morse deltas are respectively
`floor(I_rho/2)` and `2`. This reproduces the fixed-scope accounting in the
q=3 `[2,2,1,1]` same-value and distinct-value notes and the conditional
`[2,1,1,1,1]` leaf. It also explains why those arguments must keep the
critical-value labels `K_rho`.

## Smallest faithful native Hermite object

After the legal `h=1` scaling on the two-double-root chart, retain

```text
A0=(u-a)^2*(u-a-1)^2*(u^2-S*(u-a)+Pi),
B0=b*(u-a)*(u-a-1),
theta=(c0,c1,c2,d0),
R=1-S+Pi.
```

The linked packet tails are

```text
C=c0+c1*u+c2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D=d0-b*u,
```

with `E` linked to `A0,C`. The first coefficient-to-jet map, using the actual
native tail rather than independent toy jets, is

```text
H_nat(theta)=(J2,a,J3,a,J2,a+1,J3,a+1)
```

with coefficient matrix

```text
[[1, a,   a^2,       0],
 [0, b/(2*Pi), a*b/Pi, 1],
 [1, a+1, (a+1)^2,   0],
 [0,-b/(2*R),-b*(a+1)/R,1]].
```

Its determinant is `b*(1-S)/(2*Pi*R)`. Thus the generic `S != 1` lower-jet
map is invertible; there is no first-band Hermite obstruction on that chart.
The rank-drop `S=1` component and all zero/pivot divisors must remain explicit.

The next faithful fiber-labelled object is the restriction of

```text
R_nat=(g5,a, g5,a+1, K_a-K_(a+1))
```

to `H_nat^(-1)(0)`, with legal divisor
`b*Pi*R*(S^2-4*Pi)*(S-1)*lambda != 0`, and a separate `S=1` analysis. The
literal `(6,6)` g5 controls show that g5-only incompatibility is false. A
future native obstruction must use the linked-band image and the fiber label,
then append `g6/g7` only on the residual distinct-value components.

## Required review and failure criterion

Before promotion, a fresh independent Luna Max reviewer must check the
coefficient identity, the `N=infinity` common-component implication, the
ramified counterexample, the q=3 replay, and the displayed native-Hermite
matrix/determinant. A counterexample to any of these, or a legal q=3 native
survivor with the stated data but a different valuation, refutes this
candidate. The note remains a local lemma and does not prove a uniform contact
capacity or JC2.
