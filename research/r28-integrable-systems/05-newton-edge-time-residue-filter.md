# R28 packet 05 — Newton-edge residue filter for the canonical Hamiltonian time

18 September 2026. **AUTHOR-PROOF.** JC2 remains **OPEN**. Companion checker: `check_newton_edge_time_residue.py`.

This packet continues packets 03-04. Packet 04 showed that the split nonzero
R24 face-root branches have zero residue for the canonical generic-fibre time
form. The present packet gives a general, purely Newton-boundary criterion for
when a *different* infinity branch forces a nonzero residue and therefore
rules out every rational Hamiltonian time for the source polynomial.

The theorem is P-only. It does not assume a mate.

## 1. Generic fibre at one projective infinity chart

Let `P in C[x,y]` have total degree `D`, let `p` be transcendental over
`C`, and consider the generic fibre `P=p`. In the projective chart
`X=1` put

```text
x=1/s,    y=Y/s,
Phi(s,Y)=s^D ( P(1/s,Y/s)-p ).
```

The canonical relative time differential of R28 packet 03 is

```text
eta_P=-dx/P_y.
```

Since

```text
dx=-s^-2 ds,
Phi_Y=s^(D-1) P_y,
```

one has the exact identity on the generic fibre

```text
boxed:
eta_P = s^(D-3) ds / Phi_Y.                            (1)
```

The `Y=1` projective chart is symmetric, with `X` replacing `Y` and the
equivalent form `eta_P=dy/P_x`.

## 2. One Newton edge

Take a compact edge `E` of the Newton polygon of `Phi(s,Y)`. Use the
**local chart exponent coordinates** `(i,j)`, meaning the monomial
`s^i Y^j`, not the original `(x,y)` exponents.

Write its endpoints as

```text
(i0,j0), (i1,j1),
i1>i0,   j0>j1,
Delta_i=i1-i0,
Delta_j=j0-j1,
h=gcd(Delta_i,Delta_j).
```

Assume the edge polynomial has a simple nonzero root `c`. Newton-Puiseux
then gives the corresponding branch in the form

```text
s=tau^(Delta_j/h),
Y=c tau^(Delta_i/h)+higher terms.                     (2)
```

The simple-root hypothesis implies that the edge contribution to `Phi_Y`
does not cancel. Hence

```text
ord_tau Phi_Y
 = [ i0 Delta_j + (j0-1) Delta_i ]/h.                (3)
```

Insert (2)-(3) into (1). Since
`ds=(Delta_j/h) tau^(Delta_j/h-1)dtau`,

```text
boxed:
ord_tau eta_P
 = R_E/h - 1,                                         (4)

R_E=(D-2-i0)Delta_j-(j0-1)Delta_i.
```

The integer `R_E/h` is forced by the lattice edge data.

## 3. Resonant edge = forced nonzero residue

If

```text
R_E=0,                                                (5)
```

then `eta_P` has order exactly `-1`. Its leading coefficient is a nonzero
scalar: the numerator contributes `Delta_j/h`, while the denominator is the
nonzero derivative of the edge polynomial at its simple root `c`.
Therefore

```text
boxed:
R_E=0 and c simple nonzero
  ==> Res_branch(eta_P) != 0
  ==> eta_P is not rationally exact
  ==> no R in C(x,y) satisfies J(P,R)=1
  ==> P has no polynomial Keller mate.                (6)
```

Geometrically, (5) has a simple interpretation. It is equivalent to saying
that the affine line containing the local Newton edge `E` passes through the
lattice point

```text
boxed: (D-2,1).                                       (7)
```

Indeed (5) is exactly the vanishing of the oriented area determinant between
the edge direction `(Delta_i,-Delta_j)` and the vector from
`(i0,j0)` to `(D-2,1)`.

Thus (7) is a cheap P-only no-mate test.

If `R_E>0`, equation (4) gives `ord eta_P>=0`, so this branch has zero
residue. If `R_E<0`, the differential has a pole of order at least two and
the residue depends on later Puiseux coefficients; this packet makes no
claim in that case.

## 4. Exact hostile/control example

Take the polynomial submersion from packet 03,

```text
P=x+x^2 y^2,     D=4.
```

At the `x=infinity` chart,

```text
Phi=s^3+Y^2-p s^4.
```

The relevant edge joins `(0,2)` to `(3,0)`, so

```text
R_E=(4-2-0)*2-(2-1)*3=1.
```

Equation (4) gives order zero: no residue is forced there.

At the opposite `y=infinity` chart,

```text
Phi=X^2+X s^3-p s^4.
```

The lower edge joins `(0,2)` to `(4,0)`; here `h=2` and

```text
R_E=(4-2)*2-1*4=0.
```

The two simple nonzero edge roots satisfy `X^2=p s^4`, and (6) gives a
nonzero residue. This is exactly packet 03's differential
`dz/(p-z^2)` in Newton-edge language.

So the theorem detects the generic-time obstruction in the known control
without using its rational parametrization.

## 5. Interaction with R24/R27

Packet 04 showed that on the split nonzero R24 face-root branches

```text
ord eta_P=Delta-2>=2,
```

so their Newton edges are nonresonant in the sense of (5). The new theorem
therefore does not repackage that already-silent calculation: its value is to
scan the **other** edges/endpoint charts of an RNS source before performing a
full Hermite/de-Rham reduction.

For any candidate critical-point-free q=3 source produced by R27, the order of
work should now be:

1. build the two projective local Newton polygons of the generic fibre;
2. inspect every simple nonzero edge root;
3. if one edge line passes through `(D-2,1)`, exclude the source immediately
   by (6);
4. otherwise compute higher-pole residues / the second-kind de-Rham class only
   on the surviving edges.

This is degree-uniform and depends on the actual source coefficients through
which edge roots are simple and nonzero.

## 6. Scope

Established here at **AUTHOR-PROOF** scope:

- the exact chart identity (1);
- the edge order formula (4);
- the resonant-edge nonzero-residue theorem (6);
- the geometric lattice criterion (7).

The companion checker verifies the exponent formula symbolically and replays
the packet-03 control in both infinity charts. It is corroboration, not an
independent review.

Not established:

- a resonant edge for every RNS/q=3 survivor;
- the residue when `R_E<0`;
- the second-kind de-Rham class when all residues vanish;
- the vertical polar class after a rational time exists;
- a polynomial inverse or counterexample.
