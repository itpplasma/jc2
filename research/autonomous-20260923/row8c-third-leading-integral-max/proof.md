# Third inverse coefficient on the first-free original-plane carrier

23 September 2026. Technical exact computation and theorem candidate; no
authority or route-ledger update is proposed.

Frozen base: `ef5437ca228b6cdd1581662823d130f71e40a428`.

## Carrier and exact coefficient constraints

Work in the same original ring `C[x,y]` with

```text
t=xy, B=x^3 y^2, x=B/t^2, y=t^3/B,
E: B=1+ts, M: s=tw.
```

For an original polynomial written as a finite Laurent sum
`A(t,B)=sum_k t^k a_k(B)`, its support is exactly the lattice cone
`k+3n>=0, k+2n>=0` on monomials `t^k B^n`. At the `k=-4` layer this
forces `n>=2`, so its coefficient is divisible by `B^2`. The E-pole
bound two forces `ord_(B=1) a_-4>=2`, since this layer has E order
`-4+ord_(B=1) a_-4`. At M with `ell=0`, `B-1=t^2w`, and the same layer
has order `-4+2 ord_(B=1) a_-4`; M-regularity again forces order at
least two. These are the full original-support, E, and M constraints on
this layer: write

```text
c2(B)=B^2(B-1)^2 j(B),   j in C[B].
```

There is no extra divisibility condition on `j`. For the marked control
`P=S^2-y`, the value `j(1)=1` records both the `s^2` coefficient in
the E principal part and the restriction `P|_M=w^2`. Preserving these
marked data is exactly the condition `j(1)=1` at this layer.

At `k=-5`, the same support and boundary conditions give
`b=B^3(B-1)^3h(B)`. We retain the reviewed GI2 hypothesis
`3h'(0)=h(0)` and, for the corrected control, the marked value
`h(1)=-2`. The first layer is
`a=B^6(B-1)^4`; choose `w^3=B-1` and `u=Bw^2`, so `u^6=a` and
`K=C(B,u)=C(w)`.

## Exact GI3 criterion

Let

```text
P=t^-6 a+t^-5 b+t^-4 c2+O(t^-3),
Z=P^(1/6),
t=sum_(n>=1) v_n Z^-n.
```

The formal root and reversion through order three give

```text
Z = u/t + (u p1)/6 + u(p2/6-5p1^2/72)t+O(t^2),
v3 = u^3(p2/6-p1^2/24),   p1=b/a, p2=c2/a.
```

Substitution of the displayed `a,b,c2,u` simplifies without a remaining
algebraic factor:

```text
v3 = j(B)/(6B) - h(B)^2/(24B^3),
omega3 = v3 dB/B
       = (j(B)/(6B^2)-h(B)^2/(24B^4)) dB in C(B) dB.
```

This is an exact necessary condition for an actual polynomial Keller
mate by the reviewed full-Jacobian inverse-coefficient identity: every
`v_n dB/B` must have a primitive in `K`. This packet determines exactly
when the `n=3` differential has such a primitive; it does not assert
that passing GI3 produces a mate.

Put `j(B)=sum J_k B^k` and `h(B)^2=sum H_k B^k`. The only possible
finite pole of `omega3` in the B-line is at `B=0`. Above it, `B` is a
local parameter at each of the three points `w^3=-1`. The residue at
each such point is

```text
r0 = J_1/6-H_3/24 = (4 j'(0)-[B^3]h^2)/24.
```

The differential is regular above every other finite B-value. Its
residue at `w=infinity` is `-3r0`. Therefore it is exact in `C(w)` iff

```text
GI3: 4 j'(0)=[B^3]h(B)^2.
```

The converse also has an explicit primitive. When GI3 holds, set

```text
R(B) = sum_(k>=0,k!=1) J_k B^(k-1)/(6(k-1))
        -sum_(k>=0,k!=3) H_k B^(k-3)/(24(k-3)).
```

Both sums are finite Laurent polynomials and `dR=omega3`. Thus exactness
in `C(w)` is equivalent here to exactness already in `C(B)`; this
equivalence is specific to this invariant differential and is not used
for the general inverse coefficients.

## Consequence for the corrected marked layer

For `h=-(B+3)/2`, one has `[B^3]h^2=0`. The original control
`c2=B^2(B-1)^2`, i.e. `j=1`, satisfies GI3 and `j(1)=1`. In this case

```text
omega3 = (5B^2-2B-3)/(32B^4) dB,
R(B) = (-5/B+1/B^2+1/B^3)/32.
```

Differentiating `R` gives `omega3`. The corrected `h` and original
`c2` therefore pass both GI2 and GI3 while preserving the named E/M
data. GI3 does not exclude this correction.

More generally, for every polynomial `h` (in particular every GI2
survivor) and every prescribed marked value `j(1)=1`, the admissible
choice

```text
j(B)=1+([B^3]h^2/4)(B-1)
```

satisfies GI3 and preserves `j(1)=1`. Thus no exclusion of all GI2
survivors can follow from GI3 plus these marked data. This is a precise
no-go for using the third coefficient alone as the next obstruction;
it is not a no-go for later coefficients or for a global source
argument.

For a deliberately altered marked-layer control,
`h=-(B+3)/2`, `j=1+lambda(B-1)`, the marked value remains `j(1)=1`
but each of the three residues over `B=0` is `lambda/6`. For
`lambda!=0` the primitive test fails. As another control, the former
`h=-2B,j=1` gives `omega3=0`; GI3 passes despite the already reviewed
GI2 failure, so the third test cannot replace the second.

## Exact triangular repair through GI7

Continue with the corrected `h=-(B+3)/2`, `j=1`, and choose the next
three original-polynomial layers as follows:

```text
d(B)=B^2(B-1)^2 K,          k=-3,
e(B)=B(B-1)(1-B)L,          k=-2,
f(B)=B^2(B-1)M,              k=-1.
```

These layers lie in the exact original support cone. The `d` layer has E
order `-1` and M order `+1`; `e` has E order `0` and M order `+2`; `f`
has E order `0` and M order `+1`. Thus they do not change the E
principal part or `P|_M=w^2`. In original variables these corrections
are `K x^3 y(B-1)^2`, `-L x(B-1)^2`, and `M x^5 y^3(B-1)`.

Let `p_i` be the coefficient of `t^i` after factoring out `t^-6a`.
Exact Lagrange coefficient extraction gives

```text
v_n = u^n/n [T^(n-1)] (1+p1 T+p2 T^2+...)^(n/6).
```

For `n=4,5,6,7`, substitute the stated layers and pull
`omega_n=v_n dB/B` to `B=w^3+1`. The residues at `w=-1` and `w=0` are
respectively

```text
GI4: (729K-29)/4374,                                      0,
GI5: (46656K-839808L+14027)/5038848,                     0,
GI6: 0,                                                    0,
GI7: -(4897760256K^2+39191040K-612220032L
        +22039921152M+561100475)/528958107648,            0.
```

At each point `w0^3=-1` over `B=0`, use `B` as local parameter and
`w=w0(1-B)^(1/3)`. Its residue is `w0^(2n)` times the displayed
`w=-1` value, so all three residues over `B=0` vanish under the same
equation. These differentials have finite poles only over `B=0` and at
`w=0` (`B=1`). When the displayed residues vanish, the residue at
infinity vanishes too; the rational differential criterion on `P^1_w`
then gives a rational primitive for each `omega_n`.

The equations are triangular. Their exact solution is

```text
K=29/729,
L=15883/839808,
M=-69853933/2754990144.
```

The `k=0` layer does not obstruct GI7. If it is `g(B)`, its sole
contribution to `omega7` is `w^4 g(w^3+1) dw/2`, a polynomial
differential with a polynomial primitive. Taking `g=0` preserves
`P|_M=w^2`; every marked-preserving `g` with `g(1)=0` has the same
residue behavior. Layers `k>0` cannot enter `v4` through `v7`. This is
an exact bounded calculation through GI7, not a degree cutoff for the
remaining inverse coefficients.

These displayed layers pass GI1 through GI7 while preserving the named
E/M data. They do not produce a Keller mate or show that later tests
pass. No all-degree exclusion follows from increasing finite inverse
coefficient tests through this checkpoint.

## Scope and stopping point

The reviewed multichart support control allows arbitrarily high original
degrees while preserving the named local data and any fixed finite jet;
its explicit family is excluded only by a critical point. The exact
calculation through GI7 is a bounded theorem, not a surrogate support
bound. A further pursuit needs a new global support theorem, an
all-layer identity whose residue cannot be tuned by admissible
coefficients, or an explicit mechanism-extraction objective.

## Exact oracle

`independent_oracle.py` independently reverts the truncated formal
series by coefficient matching and computes residues after substituting
`B=w^3+1`, at the three exact roots of `B=0`. It checks the generic
third-residue formula, the corrected positive control and its displayed
primitive, a marked residue-nonzero mutation, a parameterized exact
mutation, and the GI2-failing former control. `gi4_7_oracle.py` uses
exact Lagrange coefficient extraction and rational residue calculations
to verify the four displayed equations, all branches over `B=0`, and
the triangular solution. It computes the three branches using the
exact local parameter `B`, avoiding direct expansion at algebraic
roots. Both scripts use exact arithmetic; no numerical approximation or
degree cutoff supports these results. Run outcomes and the one
interrupted inefficient oracle attempt are recorded in
`oracle-results.txt`.
