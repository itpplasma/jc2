# The low ordinary-t endpoint is a Bezout condition on the same pair

25 September 2026. **ENDPOINT-LOCAL CONTROL; not a carrier survivor.** For
every retained square ODE profile and source cutoff, the low endpoint can be
analyzed exactly at the level of ordinary t-jets. Its sole local condition
is a polynomial Bezout equation. Membership in the selected ring leaves these
first jets free. This does not solve the finite-array power support or the
higher Jacobian rows.

## Exact same-pair bottom equations

Use `I = C[t, st, s^2 t, c]`, `c = s + s^3 t`, and one pair `P,Q`. Write

```text
P=f(s)+u(s)t+O(t^2),   Q=g(s)+v(s)t+O(t^2),
W=Q^h-lambda*P^k.
```

Then the low ordinary-t Jacobian row and the first two power coefficients
are exactly

```text
kappa=f'*v-u*g',
W_0=g^h-lambda*f^k,
W_1=h*g^(h-1)*v-lambda*k*f^(k-1)*u.
```

For fixed `f,g`, polynomial `u,v` can satisfy the endpoint with nonzero
`kappa` exactly when the ideal `(f',g')` is `C[s]`, equivalently
`gcd(f',g')=1`. If `(u_0,v_0)` is one Bezout solution, every solution is

```text
u=u_0+f'*r,   v=v_0+g'*r,   r in C[s].
```

Thus the row has a free polynomial parameter whenever its derivative ideal is
the unit ideal. It does not by itself select an ODE profile or the resonance
constant `C`.

The same-pair chain row for `W` adds no bottom equation. Direct substitution
gives

```text
f'*W_1-u*W_0' = h*g^(h-1)*(f'*v-u*g') = h*kappa*g^(h-1).
```

This is the t^0 coefficient of `J(P,W)=h*Q^(h-1)*J(P,Q)`; it uses the same
`P,Q,W`, not an independent endpoint surrogate.

## Membership leaves the first jet free

For arbitrary polynomials `f,u`, the polynomial

```text
P_f,u=f(c)+t*(u(c)-c^3*f'(c))
```

lies in `I` and has `P_f,u(s,0)=f(s)`, `dP_f,u/dt(s,0)=u(s)`. The same
construction applies to `Q`. Consequently the membership rows
`H^P_j,H^Q_j`, which characterize `I`, do not impose a local first-jet
relation beyond any separate degree cap.

An explicit nonzero-endpoint local control is

```text
P*=c-(st)*c^2 = s-2*s^5*t^2-s^7*t^3,
Q*=kappa*t,       kappa in C*.
```

Both are displayed in the generators of `I`, so every applicable literal
membership row passes. Their low jets are `f=s,u=0,g=0,v=kappa`, hence
`J(P*,Q*)|t=0=kappa`. For the same pair,

```text
W*_0=-lambda*s^k,   W*_1=0,
f'*W*_1-u*W*_0'=0=h*kappa*g^(h-1)  (h>=2).
```

The exact power relation and its bottom t^0,t^1 coefficients therefore
coexist with the nonzero low endpoint and membership. The verifier also checks
the padded literal membership expressions for sample bounds `p=6,q=9`.

## Exact carrier failure and scope

This control is not a source-profile array. It has `deg_t(P*)=3` and
`deg_t(Q*)=1`, while every dispatched case has `p=dh>=6`, `q=dk>=6`, with
nonzero top coefficients `A_0=alpha*eta^p`, `B_0=beta*eta^q`. For the
constant profile the degrees in t already fail, and the top coefficients
`-s^7,kappa` are not the required nonzero constants. For the quartic and
sextic profiles they also fail the required s-degrees `2p,2q` and `3p,3q`.
At `(d,h,k)=(3,2,3)`, `w=5` but
`deg_t(Q*^2-lambda*P*^3)=9`, with nonzero t^9 coefficient `lambda*s^21`.
Thus this example fails the required power support as well. It is not a
full-array nonzero-kappa control.

The calculation is uniform in the three profile labels because the low row
contains none of their leading data. It rules out an endpoint-only exclusion:
any profile-specific obstruction must use the coupling to the high R support,
later `J_m`, or the full membership rows on one array. I obtain no uniform
all-array obstruction or extension. The reviewed high endpoint dependency
remains unchanged; no actual endpoint is discarded.

No source admission, W16, or JC2 conclusion is claimed.
