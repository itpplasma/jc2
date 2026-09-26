# Same-pair all-row recurrence and its scope

26 September 2026. This note compresses the full finite Jacobian coefficient
array for a pair with terminal (Y)-degrees (p,s). It is an algebraic
recurrence, not an exclusion. It permits arbitrary nonzero polynomial leading
coefficients (a(X),b(X)), hence does not use a power-profile assumption on
their common factor. The q=2 membership specialization and the source/cover
boundary remain those in `result.md`.

Write

```text
P = a Y^p sum_(i=0)^p u_i Y^(-i),   u_0=1,
Q = b Y^s sum_(j=0)^s v_j Y^(-j),   v_0=1,
alpha = a'/a,   beta = b'/b.
```

The coefficients (u_i,v_j) are rational functions a priori; the actual
coefficient arrays are polynomial precisely when (a u_i,b v_j) are
polynomials. Define the row expression

```text
F_r = sum_(i+j=r) [ (u_i' + alpha*u_i)(s-j)v_j
                    - (p-i)u_i(v_j' + beta*v_j) ].
```

Direct differentiation gives

```text
P_X Q_Y - P_Y Q_X = ab sum_(r=0)^(p+s-1) F_r Y^(p+s-1-r).
```

Thus the exact same-pair system is (F_0=\cdots=F_{p+s-2}=0), followed by
`ab F_(p+s-1)=kappa`, where `kappa` is the constant Jacobian. This last row
is exactly `p_0' q_1-p_1 q_0'=kappa`, with `p_l,q_l` denoting coefficients
of (Y^l). This formulation retains every intervening row and both endpoints;
it does not drop low-degree terms or replace the finite polynomial pair by a
formal infinite series.

For each (r\ge1), isolate the new coefficients (u_r,v_r). Their linear
part is

```text
L_r(u_r,v_r) = s*u_r' + s*(alpha-(p-r)*beta)*u_r
                - p*v_r' - (p*beta+(s-r)*alpha)*v_r,
```

and the remaining known convolution is

```text
N_r = sum_(i=1)^(r-1) [ (u_i'+alpha*u_i)(s-r+i)v_(r-i)
                         - (p-i)u_i(v_(r-i)'+beta*v_(r-i)) ].
```

So every zero row is the first-order inhomogeneous equation
`L_r(u_r,v_r)=-N_r`. At (r=1), (N_1=0), giving the exact subdiagonal
relation. At (r=2), the convolution is quadratic in (u_1,v_1), and after
imposing the reviewed (Z=0) relation this recovers `R_2` in `result.md`.
For (r=p+s-1), only the endpoint coefficients contribute; use the endpoint
equation above rather than extrapolating a zero-row recurrence.

This is a compression into a triangular sequence of two-unknown differential
rows with explicit forcing, but it does not close the sequence: at each row
there are two new coefficient functions and one equation, subject to polynomial
termination, all q=2 weight-membership conditions, and compatibility with the
same source pair. In particular, the recurrence alone neither kills the
exceptional integration constant in `continuation.md` nor proves a compatible
completion exists. It gives a precise target for the unresolved intermediate
rows rather than another finite-prefix claim.

## Source and B2-map check

For the fixed pure q=2 chart, the reviewed intersection adapter uses
`x=Y`, `v=1-XY^2`, `w=X^2Y^2-X`, with inverse rational expression
`X=(1-v)/x^2` and relation `x^2 w=v(v-1)`. A source polynomial that satisfies
all q=2 membership rows maps into the intersection ring
`C[x,v,w]`; its image is obtained by this substitution. The recurrence above
is written in the original source coefficients, so this map preserves which
pair is being constrained. However, the map does not show that the image pair
belongs to any previously excluded Poisson subclass (such as a named
coordinate/mate class). No arbitrary bracket-one exclusion transfers from the
ring identification alone. For a genuinely nonpower beta chart, this fixed
Danielewski map is not asserted: its own exact source/ring map must first be
derived and checked before any Poisson result is used.

Accordingly this is a scoped narrowing of the algebraic organization, not a
proof/no-go for nonzero subdiagonal data, chart admission, W16, or JC2. The next
falsifier is a same-array completion of the recurrence satisfying every
polynomial lift and membership row, or a uniform contradiction at a named
intermediate row / endpoint compatibility; any B2 transfer additionally
requires explicit subclass entrance under the actual source map.
