# Source gradient elimination: exact identities and a scoped no-gain

Worker packet, 2 October 2026. No promotion. Fresh independent review is
required for decisive integration. Terminal result: exact no-gain for the
gradient-ideal/Koszul/Hessian/finite-critical-discriminant mechanism below;
the full polynomial-extension problem remains open.

## Frozen inputs

Controller base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Controller tracked-patch SHA-256:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
These are supplied freeze identifiers, not a worker recertification.
Read-time SHA-256:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `research/coord-20260926/proof-paths/b0-path.md`:
  `ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae`.
- `research/jobs/B0/joint-factor-divisors/source-cross/astra-ultra-wave-20260926/result.md`:
  `16c5358ad1c005429723bfe0202a4658a4618a77e8924d3a8b6e49e768c1a0a7`.

No literature, tame-map theorem, properness, or absence of infinity
bifurcations is assumed. All rings have characteristic zero.

## 1. Exact transport and its elimination boundary

Let `S=C[x,y]`, `p=P-a`, `q=Q-b`,
`J(P,Q)=P_x Q_y-P_y Q_x=kappa in C*`,
`U=q^r-beta^r p^s`, `beta in C*`, `1<r<s`, `gcd(r,s)=1`.
Let `I=(p^(s-1),q^(r-1))`, `M=(r-1)(s-1)`, and

    B = [[P_x,Q_x],[P_y,Q_y]],
    A = -s beta^r p^(s-1), C = r q^(r-1).

Then `(U_x,U_y)^T=B(A,C)^T`, with `det B=kappa`.
This is an invertible basis change in the original ring, not a saturation.
In particular the gradient pair and the monomial pair define isomorphic
Koszul complexes. Their syzygies, quotient algebra, Fitting ideals of the
quotient, and all constructions functorial under this basis change contain
exactly the same data. The one-generator syzygy module of the regular pair
is transported by `B`; it does not supply an additional source condition.

The full chain rule has not been discarded: for example,

    Q_y U_x-Q_x U_y = -kappa s beta^r p^(s-1),
    -P_y U_x+P_x U_y = kappa r q^(r-1).

These equations are valid on any smooth source on which `p,q` are regular
and the displayed Jacobian is a unit. Consequently conclusions derived
only by this transport survive localization of the source. Requiring the
original `P,Q,U` to extend to all of A2 is a separate, stronger condition.

## 2. Hessian and finite critical-value identities

Differentiating again, terms involving second derivatives of `P,Q` have
coefficients `A,C`, hence vanish modulo `I`. Thus

    Hess(U) = B diag(-s(s-1) beta^r p^(s-2),
                      r(r-1) q^(r-2)) B^T  modulo I,

and therefore

    det Hess(U) = -kappa^2 sr(s-1)(r-1) beta^r
                   p^(s-2) q^(r-2)  modulo I.             (H)

At each retained point over the center, `p,q` are local coordinates. The
right side of (H) generates the one-dimensional socle of the local critical
algebra. This includes `r=2`, where the exponent `r-2` is zero. No infinity
point or branch label enters (H).

Now `U` is zero in `S/I`. If the center lies in the finite-etale target
open and the source degree is `mu`, this algebra has dimension `mu M`.
Multiplication by `U` is the zero operator, so its characteristic polynomial
and the zeroth Fitting ideal of its C[t]-module structure are respectively

    det(t id-m_U)=t^(mu M),       Fitt_0=(t^(mu M)).         (D)

The annihilator, and the elimination ideal

    (U_x,U_y,U-t) intersection C[t],

are `(t)` whenever the critical scheme is nonempty. This distinction avoids
mistaking multiplicity `mu M` for a different critical-value set. All
nonzero-value fibers are affine smooth, but (D) is a finite-critical-value
discriminant, not the full bifurcation polynomial of `U`. In particular it
does not exclude additional bifurcation values at infinity.

## 3. Full-J rational falsifier with all cusp sheets retained

For any integer `m>=2` and `a in C*`, use the single source

    S_m=C[x,x^-1,y],  p=x^m-a,  q=y/(m x^(m-1)),
    J(p,q)=1,        U=q^r-p^s.                            (R)

Here `beta=1`, `mu=m`, and the finite-etale target open is `p!=-a`.
The center `(p,q)=(0,0)` belongs to that open. Every one of its `m` points
`x^m=a,y=0` is retained. The critical algebra is

    S_m/(U_x,U_y)
      = C[x,x^-1,y]/((x^m-a)^(s-1),y^(r-1)),

of length `mM`. The identities in Sections 1 and 2 hold unchanged.

The complete normalization of `U=0` is obtained from

    x^m=z^r+a,   p=z^r,   q=z^s,
    y=m x^(m-1) z^s,

with `x!=0` on the retained affine normalization. The affine curve
`x^m-z^r-a=0` is smooth. It is irreducible: the polynomial `z^r+a` has
simple zeros, and is not a kth power in C(z) for any prime `k|m`; the
Kummer extension has degree `m`. Thus this is one actual component, not
a combination of controls with incompatible component counts.

All boundary points are as follows; put `d=gcd(m,r)`.

| Places | Number | Target stratum | Local degree of z |
|---|---:|---|---:|
| x=0, z^r=-a | r | finite nonzero z | m |
| projective infinity | d | z=infinity | m/d |

There are no missing zero places: the `m` points `z=0,x^m=a` are retained
cusps. There are no other boundary points. At infinity the orders are
`ord(x)=-r/d`, `ord(z)=-m/d`. This table retains every branch and neither
identifies distinct sheets nor assumes tame behavior.

The residue differential of the rational defining function, on its smooth
normalization, is exactly

    eta_U=dx/U_y = z^(-M) dz.

This equality follows from
`m x^(m-1)dx=r z^(r-1)dz`, without removing any boundary place.
Its order is `m-1` at each missing finite nonzero place, `-M` at each
retained cusp, and `(M-1)m/d-1` at each infinity place. If a polynomial
carrier equation is used, `U=H F` and `eta_F=H eta_U`, so the invariant
difference `ord eta_F-ord H` is exactly this order. Accordingly the
source-cross rational marked quantity has

    R_fin = r(m-1) > 0.                                   (Rfin)

This falsifies a proposed bound `R_fin<=0` based only on the identities
(H), (D), the transported critical algebra, and the full-J condition on
the regular source. It does not falsify the polynomial-plane B0 bound.
The special case `m=r=2,s=3,a=1` is the known architecture control; the
family displays arbitrary sheet degree and all its infinity branches.

## 4. The exact polynomial-extension row that fails

For (R), set `h=r(m-1)>0`. The highest y coefficient of `U` is
`m^(-r) x^(-h) y^r`. There is no cancellation with `-(x^m-a)^s`, whose
y degree is zero. Thus `U` has a genuine pole at the affine divisor x=0;
so does `q`. More specifically,

    U_x = -h m^(-r) x^(-h-1)y^r
          -sm x^(m-1)(x^m-a)^(s-1),
    U_y = r m^(-r) x^(-h)y^(r-1).                          (E)

These are the exact missing extension rows: their y-leading coefficients
must belong to C[x] in a polynomial A2 source, and here they do not.
The regular gradient identities on `S_m` do not repair these poles.

Clearing each minimal denominator changes the carrier. Its gradient
numerators generate, up to nonzero scalars,

    (x^(h+1)U_x, x^h U_y)
       = (y^(r-1), x^(h+m)(x^m-a)^(s-1)) in C[x,y].       (N)

Indeed the y^r term of the first generator is divisible by the second.
Besides the retained `mM` critical length, (N) introduces an extra scheme
at `x=y=0` of length `(r-1)(h+m)`. Saturation by x deletes this scheme
and returns to the punctured source; it is not a polynomial extension.
Nor are these separately rescaled numerators the gradient of the original
regular function on A2. This identifies the failure without declaring
denominator clearing or saturation to be harmless.

## 5. Verification and terminal interpretation

The proofs above are symbolic and uniform in all stated integers. As a
bounded exact arithmetic check, SymPy differentiation at `m=3,r=2,s=3,a=1`
gives `J=1`, exact gradient transport, and

    (det Hess(U)+12p)|_(y=0) = -4 (x^3-1)^2/x^3.

This lies in the asserted critical ideal. Minimal denominator clearing
gives `(2y/9, -(81x^13-162x^10+81x^7+4y^2)/9)`, equivalent to
`(y,x^7(x^3-1)^2)`: retained length 6 and added length 7.
The deliberately mutated mate `q+y` has Jacobian `1+3x^2`, so fails the
unit-J condition. The positive polynomial calibration `p=x,q=y` satisfies
(H), (D), has length `M`, and has no missing finite target place.
These checks support formulas rather than infer a theorem from counts.

The scoped no-gain is precise: algebraic consequences natural under the
invertible gradient-pair transport, including (H) and (D), do not imply
the B0 marked infinity bound. The rational family is a full-J falsifier
at exactly that scope. A proposed stronger elimination must use original
polynomial extension across every affine divisor, including the rows (E),
and retain the complete infinity bifurcation data. Whether those additional
global polynomial constraints yield the bound remains a precise block;
the present packet neither assumes nor resolves that adapter.
