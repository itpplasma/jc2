# G12: exact whole-fibre matching control for the elliptic R4 tail

24 September 2026. **AUTHOR RESULT / scoped compatible one-fibre datum.**
This does not construct an S12 family or an original-plane Keller source.

## Mode and checkpoint

**FALSIFY / RESULT.** I selected the same-mate differential divisor as the
matching condition: specialize the generic divisor of `dv` through an `E'`
simple fold, retain every other `E` and `E'` critical mark, impose dualizing
residue matching at the node, and retain both polar points at `v=infinity`.
The complete residue maps are kept, not replaced by cycle types.

The condition is compatible on one entire reducible genus-one fibre. The
fold contributes one zero on each node branch; the other finite critical
marks and both poles give exactly the required componentwise dualizing
degrees. The Hodge section also matches at the node. The quotient
`a=eta/dv` fails to glue as a regular function at that node, but the node is
on the omitted `E'` prime, so S12/T02 do not require `a` to extend there.
Thus this is a precise failed stronger condition, not an obstruction to an
actual source. The first remaining gap is lifting the compatible marked
fibre through all other critical values and base infinity with the same
polynomial mate and the original `A^2` open.

## Frozen carrier and forced inputs

Use the S12 carrier exactly as reviewed: an original plane Keller pair
`(u,v)` of field degree 11; complete nonproper support with the actual
disjoint missing primes

```text
E  = A1_w : (u,v)=(w^4,w^6),
E' = A1_z : (u,v)=(U(z),V(z)),  deg U=5, C(U,V)=C(z).
```

The generic fibre is elliptic with two polar sections. The generic divisor
of the *same mate differential* is

```text
div(dv) = 2[p_E] + [p_E'] - 11[P_C] - 2[P_T],
deg(p_E)=4, deg(p_E')=5,
```

for the pole vector `(m_C,m_T)=(10,1)`. Its degree is
`2*4 + 5 - 11 - 2 = 0`. T02 proves that an actual source in this branch
must have a reducible finite fibre, and the only surviving two-component
type is an elliptic component `C` plus a rational tail `T`, meeting once.
The Hodge divisor is `div_Z(eta)=T`; `T` meets the retained plane.

S12/T02 force these properties for a hypothetical source. They do **not**
force this particular fibre to occur at `u=1`, the chosen maps below, the
pole split `(10,1)` on the model, a global surface family, or a regular
extension of `eta/dv` across either missing prime.

## Explicit compatible marked fibre

Take the smooth elliptic curve

```text
C : y^2=x^3-x
P(x) = 3*x^5/256 - 5*x^3/32 + 15*x/16,
v|C = P(x).
```

Then

```text
P'(x) = 15/256 * (x^2-4)^2,
P(2)=1,  P(-2)=-1,
P(-1)=-203/256,  P(0)=0,  P(1)=203/256.
```

The map `P(x):C -> P1_v` has degree 10 and one pole of order 10 at the
elliptic point at infinity. At `x=2,-2`, there are two points over each
value; the four points have ramification index 3. At `y=0`, the three
points over `x=-1,0,1` have index 2. These give `8+3=11` finite
ramification units. The infinity contribution is `10-1=9`, so
`11+9=20=2*10`, as required for a degree-10 map from genus one.

Set `r=203/256`, `V(z)=z`, and

```text
U(z) = 1 + (z-2)^2 * z * (z-r) * (z+r).
```

This is a degree-5 polynomial and `C(U,V)=C(z)`. Its fibre over `u=1` has
one double point `z=2` and three simple points `z=-r,0,r`. The latter are
assigned to the three `y=0` points of `C`, since their `v`-values are
exactly `P(-1),P(0),P(1)`. At `z=2`, `V(z)=2`; choose any point of `C`
over `v=2` and glue it to `s=2` on

```text
T=P1_s,  v|T=s.
```

The value 2 is not a critical value of `P`, so this is an unramified
attaching point on `C`; the tail map has degree 1. The glued reduced curve
`F=C union T` has one transverse node and arithmetic genus
`1+0+1-1=1`. Its two polar points are the point at infinity on `C` and
the point at infinity on `T`, with pole orders 10 and 1 for `v`.

Both *complete* residue maps match the marked points above `u=1`:

* On `E`, `w^4=1` gives `w=1,-1,i,-i`; `w^6` is `1,1,-1,-1`. These are
  exactly the two points of `C` over `x=2` with `P=1` and the two over
  `x=-2` with `P=-1`.
* On `E'`, `U^{-1}(1)` is `2` with multiplicity two and the three simple
  points `-r,0,r`. The simple points match the three `y=0` ramification
  points; the double point is the attaching value `v=2`.

The exact check also shows the four critical points of `U` are simple and
their four critical values are distinct, one equal to 1 and none equal to
0. Thus the other three `E'` fold values are distinct from the tail value
and from the `E` rank-zero value `u=0`. This records all four `E'` folds
and the `E` node in the complete residue maps; it does not yet construct
their other source fibres.

## Same-differential divisor and node matching

Let `n_C,n_T` be the two preimages of the node on the normalization of
`F`. The restrictions of the Hodge section are:

```text
eta|C = alpha=dx/y, a nonzero holomorphic differential on C;
eta|T = 0.
```

As a section of `omega_C(n_C)`, `alpha` vanishes once at `n_C`; on `T`,
`omega_T(n_T)` has degree `-1`, so its section is zero. These are exactly
the central-fibre restrictions a surface Hodge section with divisor `T`
must have. At the node both normalization differentials have residue
zero, so the dualizing residue matching condition is satisfied.

Write `E_1,...,E_4` for the four points over `x=2,-2` and
`R_1,R_2,R_3` for the three points with `y=0`. The divisor of `dv` as a
meromorphic section of the nodal dualizing sheaf is componentwise

```text
C:  2*sum(E_i) + sum(R_j) + n_C - 11*infinity_C,
T:  n_T - 2*infinity_T.
```

On `C`, `dP` has zero orders `2,2,2,2` at the `E_i`, order 1 at each
`R_j`, and pole order 11 at infinity. On `T`, `ds` has its sole pole,
order 2, at infinity. The node terms arise because in the nodal dualizing
generator `dq/q`, with `q=v-2`, one has `dv=dq=q*(dq/q)` on **each**
branch. Thus `dv` has one zero on each branch and residue zero on both;
the node residues match. The divisor degrees are

```text
deg_C = 8+3+1-11 = 1 = deg(omega_C(n_C)),
deg_T = 1-2 = -1 = deg(omega_T(n_T)).
```

The total degree is zero. The 13 zero units consist of 8 from `E`, 3 from
the simple `E'` residues, and 2 from the fold (one per node branch); the
two poles contribute `11+2=13`. This is exactly the generic same-mate
degree-eleven ledger `2*deg(p_E)+deg(p_E')=13=sum(m_i+1)`.

On the putative retained part of the fibre, the quotient required by T02 is

```text
a_C = alpha/dP on C,
a_T = 0 on T.
```

On `C`, `a_C=1/(y*P'(x))` and
`div(a_C)=11*infinity_C - 2*sum(E_i) - sum(R_j)`. Hence it is
regular after deleting the marked residue points and the polar point. It
has finite nonzero limit at `n_C`, because `alpha` and `dP` both vanish
once there as sections of `omega_C(n_C)`. On the tail the quotient is
zero, as required by the T02 tail pattern. This only supplies a
componentwise function on the punctured control curve; it does not
identify that function with a polynomial on an `A^2` source. But
`a_C(n_C) != a_T(n_T)`: it does **not** extend as a regular function to
the full nodal curve. This would be an obstruction if a source theorem
forced that extension. It does not: the node lies on the omitted `E'`
prime, and T02 only gives `a in C[x,y]` on the original open. The mismatch
therefore falsifies that stronger extension premise, not the Keller
source.

The complete residue derivatives also pass the proposed global
same-mate check:

```text
on E:  dv/du = (dv/dw)/(du/dw) = (3/2)*w^2,
on E': dv/du = V'(z)/U'(z) = 1/U'(z).
```

The `E` restriction has a zero of order 2 at `w=0` and a pole of order 2
at `w=infinity`. The `E'` restriction has simple poles at all four simple
roots of `U'` (the tail fold and the three other folds), and a zero of
order 4 at `z=infinity`. The base-infinity valuations of the full
residue embeddings are `ord_infinity(u,v)=(-4,-6)` on `E` and
`(-5,-1)` on `E'`. On the marked fibre, the two `v`-polar sections have
orders `(10,1)`, hence `dv` poles `(11,2)`. These data are mutually
consistent; there is no divisor or residue contradiction here.

## Exact check and scope

`check.py` verifies the displayed `P` and `U`, their marked values,
derivatives and critical values with rational arithmetic. It checks
squarefreeness independently by reducing the integer numerator of the
critical-value polynomial and `U'` modulo 17; in each case the modular gcd
with the derivative is 1. `check-output.txt` records the replay. The
ramification orders, divisor degrees and residue-zero assertions are
computed directly above. No coefficient search, degree cutoff, family
lift, or literature theorem is used.

The exact scope is one complete reducible curve with the two full residue
maps and a degree-eleven `v`-cover of its central components. It is **not**
a proper family over a base neighbourhood: it does not define the nearby
elliptic fibres, propagate the Hodge section across the other three `E'`
critical values and the `E` node, or identify the two polar sections at
base infinity with the two residue-map points there. It also does not
identify this punctured fibre with a fibre of the original `A^2` source
or realize the two actual prime closures as disjoint curves in one surface.
No S12 realization or JC2 conclusion follows.

## Frontier packet

**ESTABLISHED.** The S12/T02 one-fibre differential divisor, Hodge
restriction, dualizing residues, both complete residue maps, all marked
finite branch points, and both central polar orders can be matched exactly.

**FIRST GAP.** Lift these data to a proper surface family over `A1_u` (and
its base-infinity compactification) with the same degree-eleven mate and
with `A^2` as the retained open. A useful next theorem must constrain the
transverse valuation of `a=eta/dv` along the full `E'` prime and match its
specialization at the tail node with the three other `E'` fold values,
the `E` node at `u=0`, and the two polar sections at base infinity. No such
valuation/gluing theorem is supplied by S12 or T02.

**FALSIFIER / CONTROL.** Any argument requiring `a` to extend across the
fold node is refuted by the forced branch values `a_C(n_C) != 0` and
`a_T(n_T)=0` in this compatible fibre datum, while the node is removed
from the original open. A valid source obstruction must add a theorem
that constrains the original polynomial across the omitted prime, not
assume that extension.

**NON-CLAIMS.** No family, original-plane source, global matching
obstruction, elliptic-branch exclusion, or JC2 proof is obtained.

## Provenance

The checkout HEAD when this packet was prepared was
`de4c2a107186eeec260021c83740fa3a409a2290`. Exact read inputs and SHA-256:

| Input | SHA-256 |
|---|---|
| `r4-r5-coverage/proof.md` | `d7e14fd700f3387cf66d9796106a050fecde51fa06594f78e0b1c062d33a698f` |
| `r4-r5-coverage/dependencies.md` | `0c0af46bcac96608865c6d105512f4fc976a09a35228c89c4aad202fc6b3d28f` |
| `r4-r5-coverage/review-luna-low.md` | `35aefc72084b94dfa827e06d5e22fc6b029595fc2744f65764c589d5ac406d51` |
| `r4-r5-coverage/freeze.json` | `392735e1032c04787a55f13c771cead8316bfbd89b5c9851e1b51d21c74decd9` |
| `T01/result.md` | `6d43d4c5a6720c7cf584cc3edea7ccaf1655350d00921f7b174e3989f678b51b` |
| `T01/review-luna-low/review.md` | `39e4ca6416aa2e30a72db3bd16eceb123a24a433045809d52dae1a263b1760b3` |
| `T02/result.md` | `bf8493395a693627db5a00831d1f3ea87a3b1a14c4955b0757b53af430336c8a` |
| `T02/review-luna-low/review.md` | `716b7a78638556b79ee4f2023b0787bf34ea93c087dc54308aa26e1d60175d28` |
| `T02/review-freeze.json` | `13da2fab59fefa4784b4b9a705f85358b6e24a2a824488f2378f5f5a1c57a5fc` |

The source-coverage and T01/T02 review verdicts remain exactly at their
reviewed scopes. This packet is an author result and requires independent
review before any status change.
