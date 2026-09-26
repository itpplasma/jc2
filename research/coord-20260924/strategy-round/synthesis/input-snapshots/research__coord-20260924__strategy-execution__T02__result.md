# R4 `mu=11,r=5`, elliptic branch: the tail is the remaining gap

24 September 2026. Discovery/repair packet; no status or theorem promotion.

## MODE / RESULT

**DISCOVER/REPAIR — partial structural result.** On the unchanged S12
carrier, adjunction and relative duality exclude every reducible genus-one
fibre whose Hodge section is nonvanishing on all components. The only
surviving reduced two-component type is a genus-one component with a
rational tail attached at one transverse point. Its relative Hodge section
vanishes once on the tail, and that tail meets the retained original plane.
The complete E/E' local branch counts and a two-pole degree-eleven
component model pass Riemann--Hurwitz for this type. I do not construct the
global Keller source or exclude this tail.

## Claim and pinned scope

The carrier is the actual original-plane pair `(u,v)` of field degree 11,
with complete support exactly `E(3,2), E'(2,1)`, generic elliptic fibre,
and the two polar sections supplied by S12. The unchanged maps are

```text
E = A1_w:       (u,v)=(w^4,w^6),
E' = A1_z:      (u,v)=(U(z),V(z)),  deg U=5.
```

The generic finite omissions have degrees four and five over `C(u)`, with
ramification indices three and two. If their closed points are `p_E,p_E'`
and the pole orders are `m_1,m_2`, then `m_1+m_2=11` and the same mate has

```text
div(dv) = 2[p_E] + [p_E'] - (m_1+1)[P_1] - (m_2+1)[P_2].
```

This is the reviewed S12 contract, not a new carrier. Its five frozen
packet-file hashes and all 18 dependency hashes still match after the
checkout advanced to `de4c2a107186eeec260021c83740fa3a409a2290`; the cited
Luna Low review passes only the stated source-coverage reduction.
The S12 verdict remains `INDEPENDENT-PASS-WITH-SCOPE` for the source
coverage reduction only. It already proves that all-integral fibres are
impossible, so at least one finite fibre is reducible. The current result
does not use a generic Picard or Mordell--Weil rank inference, Kodaira
tables, or a contraction of the source.

## Reduced fibres allowed by the local germs

S12 makes `Z` smooth and `f:Z -> A1_u` proper and flat, with reduced,
connected arithmetic-genus-one fibres and at most two components. Every
component meets the fibre at infinity in one of the two smooth polar
sections. It also meets the retained plane: otherwise its finite part
would be a vertical missing prime, outside the complete `{E,E'}` list.
On the retained plane `(u,v)` is etale, and the two infinity sections are
smooth over `u`; hence finite-fibre singularities can occur only at E or
E'.

At E, the rank-zero point over `u=0` is the local node from the reviewed
rank-zero cusp germ. At E' the S12 fold chart is
`v=q, u=h(q)+s^2`. If `U'(z_0)` has order `r`, the fibre at
`c=U(z_0)` has local equation analytically equivalent to
`s^2+q^(r+1)=0`, an `A_r` singularity with delta invariant
`floor((r+1)/2)`. Thus simple critical points give nodes, double critical
points give cusps, and higher multiplicities must be checked against the
arithmetic-genus budget.

For a reducible fibre `F=C_1+C_2`, put `p_i=p_a(C_i)` and
`m=C_1.C_2`. The normalization exact sequence gives

```text
p_a(F)=p_1+p_2+m-1=1,       so p_1+p_2+m=2.
```

Since `m>=1`, there are exactly two possibilities:

| Component genera and intersection | Local fibre type | `deg(omega_(Z/A1)|C_i)` |
|---|---|---|
| `(p_1,p_2,m)=(1,0,1)` | genus-one component plus a smooth rational tail; one transverse attaching node | `(1,-1)` |
| `(p_1,p_2,m)=(0,0,2)` | two rational components meeting at two nodes, or tangent with intersection multiplicity two | `(0,0)` |

The second row is the two-component genus-one cycle/tacnode type. Its
singular support is either two A1 nodes or one A3 tacnode. The A3 case can
come from an E' critical root of multiplicity three. A multiplicity-four
E' root gives delta two on one branch and cannot fit a reduced
arithmetic-genus-one fibre. A multiplicity-two root gives an A2 cusp; it
can occur on an integral fibre or internally on the genus-one component of
a tail fibre, but it cannot itself be the two-component attaching point.
For a tail fibre the attaching point must be the E node or a simple E'
fold; its genus-one component can have at most one additional delta-one
singularity, supplied by another local critical germ over the same `u`.

## Hodge divisor: relative duality checked against adjunction

Every fibre is connected and has arithmetic genus one. Relative duality
gives `h^0(omega_F)=h^1(O_F)=1` and `h^1(omega_F)=h^0(O_F)=1`.
Because `Z` is smooth and the fibres are Cartier, they are Gorenstein;
cohomology and base change therefore make `M=f_*omega_(Z/A1)` a line
bundle. Since the base is `A1`, choose a generator and let `eta` be its
evaluation in the relative dualizing sheaf. On an integral fibre, the
nonzero dualizing section generates: `O_F -> omega_F` has a finite-length
cokernel, and relative duality gives the same Euler characteristic on
both sides, so the cokernel is zero.

For a reducible fibre, adjunction gives
`deg(omega_(Z/A1)|C_i)=2p_i-2+m`. In the rational-tail case these degrees
are `1` on the genus-one component and `-1` on the tail `T`. The section
`eta|T` must be zero, while its restriction to the other component is
nonzero. Its zero there has length one, at the attaching point. Hence
`div_Z(eta)` contains `T` with coefficient exactly one. In the
rational-rational case both degrees are zero. For two nodes, residue
matching of the two differentials on each `P1` forces a nonzero global
dualizing section to be nonzero on both components. For a tangency, the
local dualizing generator of
`C[[x,y]]/(y(y-x^2))` restricts to nonzero forms on both normalized
branches (with poles of order two); again there is no Hodge zero.

Thus on this carrier the only possible zero divisor is

```text
H = div_Z(eta) = sum of the rational-tail components, each with coefficient 1.
```

This is the independent adjunction/duality check: relative duality supplies
the one-dimensional Hodge section; adjunction determines exactly where
evaluation fails. It recovers the rational-tail control without assuming
global generation.

Write `i:X=A2 -> Z` for the specified original open. Every tail has
`T intersect X` nonempty, by the complete-prime argument above, so
`H|X` is nonzero. On `X`, `dv` is a frame of `Omega^1_(X/A1)` because
`(u,v)` is Keller-etale. Therefore

```text
eta|X = a dv,  a in C[x,y],
du wedge eta = kappa*a dx wedge dy,
div_X(a)=H|X.
```

The tail zeros make `a` nonconstant. Here `T^2=-1`, since `F.T=0` and
`C.T=1`. If `pi` contracts T, adjunction gives
`omega_(Z/A1)=pi^*omega_(Z'/A1) tensor O(T)`; the pullback of a regular
relative form downstairs has zero divisor T when viewed upstairs. The
contraction therefore does not remove the zero from the unchanged-source
calculation, because `T intersect X` is part of the original plane. This
is exactly why the one-polar all-integral argument does not extend: it
needs `a` to be a unit before it can identify the same mate's `dv` with a
constant multiple of `eta`.

By contrast, if every special fibre is integral or of the
rational-rational type, `eta` has no zero on `X`. Then `a` is a nowhere-zero
polynomial, hence a nonzero constant. The Keller equation would make `dv`
a constant multiple of the regular Hodge generator on the complete
generic elliptic fibre, contradicting its two poles. So the tail is the
only remaining fibre type, not merely one possible reducible type.

## Exact componentwise survivor (not a source construction)

The actual local data do not contradict a tail at a simple E' fold. Here is
one coherent one-fibre marked-cover model showing the componentwise
ramification counts fit the same degree eleven and both residue degrees.

Fix any nonzero `c` and take the elliptic curve and map

```text
C: y^2=x^3-x,       v=P(x),   P'(x)=lambda*(x-a)^2*(x-b)^2.
```

Choose generic `a,b` away from `{-1,0,1}`. After an affine rescaling of
P, arrange `P(a),P(b)` to be the two values `w^6` for `w^4=c`; put
`z_i=P(e_i)` for `e_i in {-1,0,1}`. These three values are distinct and,
generically, avoid the two E-cusp branch values. Choose `v_0` away from
all five values and define

```text
U(z)=c+lambda'*(z-v_0)^2*product_i(z-z_i),
E': (u,v)=(U(z),z),
```

with generic nonzero `lambda'`. E' is a complete A1 normalization with
`deg(u)=5`; over `c` it has one double point `v_0` and three simple points
`z_i`. The double point is a simple critical point of U, and generic
choices make the other critical points simple as well. Let the central
fibre be `C union T`, with

```text
T: P1_t,             v=t.
```

`C -> P1_v` has degree ten and one pole of order ten at its elliptic point
at infinity. Its four
points over `x=a,b` have ramification index three; the two points above
each x-value have the same v-value, matching the two pairs from
`(u,v)=(w^4,w^6)` on E. Its three points with `y=0` have ramification
index two. `T -> P1_v` has degree one and one simple pole, with no finite
ramification. Glue T to C at an unramified point over a value `v_0` away
from these critical values. The central curve is reduced, connected,
arithmetic genus one, and has exactly the required rational tail.

On this same fibre, the double E' point `v_0` is the attaching node, and
its other three points `z_i` are assigned to the three `y=0`
ramification points on C. E' is a graph, so its image branches are
immersed everywhere. Locally at the double point, `q=v=z` gives the S12
fold `u=h(q)+s^2, v=q`. Mark all four E points on C and all three
ordinary E' points on C; the two colliding E' sheets meet at the node,
one branch on each component.

The pole vector is `(10,1)`. Generic-fibre bookkeeping for this same
vector is exact:

```text
zeros of dv:  4*(3-1) + 5*(2-1) = 13,
poles of dv:  (10+1) + (1+1) = 13,
Riemann--Hurwitz: 13 + (10-1) + (1-1) = 22 = 2*11.
```

On the central fibre, C contributes eleven ordinary finite ramification
units (eight from E, three from the ordinary E' points) and pole
ramification nine, so `11+9=20=2*10`. T contributes zero, as a degree-one
map must. The simple E' fold accounts for the two missing units: in the
local nodal chart the relative dualizing generator is `dq/q`, while
`dv=dq=q*(dq/q)`, giving one zero on each branch. Thus the two generic
simple E' zeros specialize at the node. The same generic differential
divisor has degree zero:

```text
2[p_E]+[p_E'] - 2[P_1] - 11[P_10],   degree 8+5-2-11=0.
```

The Hodge divisor of this fibre is `T`, coefficient one. Its retained
part is `P1 minus {node,infinity}`, isomorphic to `C*`, and is nonempty.
The model therefore passes the exact local branch, pole, genus, and Hodge
checks that defeated the naive global-generation step.

**Limit of this model:** it is a finite marked cover of one special fibre,
not a proper surface family with the same generic mate, and it does not
make the retained open isomorphic to `A2`. It is not a JC2 source or an
S12 realization. In particular, its degree-zero generic divisor is only
a degree check; no principal-divisor or family-lifting claim is made.

## FIRST GAP / surviving suffix / next distinct action

**First gap.** The remaining theorem must rule out, or construct on the
unchanged original plane, a tail fibre
`F=C_1 union T` with `p_a(C_1)=1`, `T=P1`, `C_1.T=1`, one polar section
on each component, and
`div_Z(eta)=T`. It must use the *same* generic mate and both complete
horizontal maps `(w^4,w^6)` and `(U(z),V(z))`. The first simple-fold
parameter to track is `c=U(z_0)`, `U'(z_0)=0`, `U''(z_0)!=0`, together
with which pole section and which of the four/three ordinary omission
points lie on T. The degree-eleven data alone permit the exact
componentwise passport above.

**Surviving conditional suffix.** If no such rational-tail fibre occurs,
then the relative Hodge section is nowhere zero on the retained plane;
the unchanged Keller equation forces the two-pole contradiction. Hence
any actual elliptic-branch source must have at least one such tail.

**Non-claims.** No actual tail is constructed; no full source or generic
mate is constructed; no exclusion of the elliptic branch, rational S12
branch, broader R4, or JC2 follows. The exact r=4 closure and its reviews
are untouched.

**Next action.** Audit whether the actual degree-five `U` and the mate's
relative divisor can lift the displayed tail component cover over a base
neighbourhood while retaining the original `A2` open. A valid exclusion
must address the vertical Hodge zero on `T intersect X`; contracting T and
then ignoring that zero does not close the bridge.
