# A smooth exact plane curve of genus two with constant units

9 September 2026. Complete author-proof candidate, independent review pending.
Worker evidence; the controller owns integration and promotion. Initial input:
`jc2@5fa66f15082392042fd1236a99c4c0b47df59fef` and
`docs/exact-plane-curve-obstruction.md`. Only this evidence file is written.

The construction below gives a smooth geometrically integral CLOSED affine
plane curve over algebraic numbers, hence over `C`, with genus two,
`O(C)*=C*`, and a POLYNOMIAL primitive of `y dx`. It therefore refutes the
standalone implication from constant units and exact Liouville restriction
to genus zero, if the proof below survives review. It is not a Keller map or
an actual generic fiber of a polynomial on the original source plane.

## 1. Explicit algebraic coefficients

Set

    f(x) = x^6+x^4+(5/8)x^2+3/32,
    R(x) = x^9+(3/2)x^7+(21/16)x^5+(35/64)x^3+(63/512)x,
    c = -189/16384.

Direct polynomial multiplication gives

    3 f'R-2 fR' = 2c = -189/8192.                    (1)

In particular `f` and `R` are squarefree and relatively prime: a multiple
root of either, or a common root, would make the left side of (1) zero.
Let `Cbar` be the smooth projective completion of

    z^2=f(x).

Its genus is two. Its two points at infinity are denoted `I_+` and `I_-`,
with `z/x^3 -> +1` and `-1`, respectively.

Write

    q(t) = t^3+t^2+(5/8)t+3/32,
    s(t) = t^4+(3/2)t^3+(21/16)t^2+(35/64)t+63/512,
    b(t) = (16t^2+10t+7)/42.

Thus `f(x)=q(x^2)` and `R(x)=x s(x^2)`. A second polynomial identity is

    q(t)-21t b(t)^2 = -(64/21)(t-1/4)s(t).            (2)

Let `ξ_1,...,ξ_4` be the four distinct roots of `s`, choose square roots
`r_i^2=ξ_i`, and choose `η^2=21`. Put

    z_i = η r_i b(ξ_i),        z_0^2=3/32.

Every choice of the square-root signs works in the argument. By (2),
`z_i^2=q(ξ_i)=f(r_i)`. None of these numbers is zero, by (1).

Let `A(t)` be the unique polynomial of degree at most four satisfying

    A(0)=z_0^3,       A(ξ_i)=z_i^3   (1<=i<=4),

and set `a(x)=A(x^2)`. This is an explicit specification of algebraic
coefficients. If a formula without interpolation notation is desired, it is

    A(t) = z_0^3 s(t)/s(0)
           + sum_i z_i^3 t s(t)/(ξ_i (t-ξ_i) s'(ξ_i)).       (3)

Each summand in (3) is a polynomial. In particular `a` is even and has
degree at most eight.

Define

    T(x)=a'(x)R(x)-a(x)R'(x),
    U(x)=(T(x)^2-c^2 f(x))/R(x)^2.                    (4)

The expression `U` is a polynomial. Here is a divisibility proof, retaining
the selected sheets. At a root `r` of `R`, let `ζ` mean `z_0` if `r=0`, and
`z_i` if `r=±r_i`. Then `f(r)=ζ^2`, `a(r)=ζ^3`, and (1) gives

    R'(r)=-c/f(r),        T(r)=c ζ.

Differentiating (1) gives, at this root,

    R''(r)=f'(r)R'(r)/(2f(r)),
    T'(r)=-a(r)R''(r)=c f'(r)/(2ζ).

Consequently both `T^2-c^2 f` and its derivative vanish at every simple
root of `R`. This proves the assertion in (4).

The closed affine plane curve in the claim is

    C = { Φ(x,y)=0 } ⊂ A²,
    Φ(x,y)=R(x)^2 y^2-2T(x)y+U(x).                   (5)

The interpolation and (4) are finite exact definitions, with no analytic
parameters, numerical coefficients, or unchosen genericity conditions.

## 2. Closed embedding, smoothness, and its entire deleted set

On (5), the POLYNOMIAL function

    z=(R^2y-T)/c                                     (6)

satisfies `z^2=f`, since

    (R^2y-T)^2-c^2 f = R^2 Φ.

Where `R!=0`, the inverse formula is

    y=(c z+T)/R^2.                                   (7)

Thus this part of (5) is isomorphic to the corresponding open of
`z^2=f(x)`. At a root `r` of `R`, equation (5) is the nonconstant linear
equation `-2T(r)y+U(r)=0`, because `T(r)=cζ!=0`. It has exactly one point,
is smooth there, and (6) identifies that point with `z=-ζ`.

Formula (7) is regular at this retained point. To see the order of
cancellation directly, the rational function

    B_0=(z^3+a(x))/R(x)

is regular at `(r,-ζ)`: its numerator vanishes and `R` has a simple zero,
while `x-r` is a local parameter because `ζ!=0`. Equation (1) gives

    d(z^3/R) = c z/R^2 dx,
    d(a/R) = T/R^2 dx.

Hence `dB_0=(c z+T)dx/R^2`; since `dx` is a local basis at the retained
point, (7) is regular there. At `(r,+ζ)` its numerator equals `2cζ`, so
that other point has a pole and is omitted.

There are no vertical components of (5): `gcd(R,T)=1`. Over `C(x)` its
quadratic equation is irreducible because `f` is not a square; therefore
`Φ` is irreducible. The preceding local identifications prove smoothness
everywhere and prove that (5) is the closed embedding of the affine curve

    Cbar \ S,
    S = {I_+,I_-,M_0,M_i^+,M_i^- : 1<=i<=4},
    M_0=(0,z_0),       M_i^+=(r_i,z_i),
    M_i^-=(-r_i,z_i).                                (8)

All eleven points are distinct. No entire finite `x`-fiber is removed.
The two infinity points remain omitted because `x` has a pole there.

## 3. An ambient polynomial primitive

The rational expression `B_0` above has the following actual polynomial
representative on the CLOSED curve (5):

    B(x,y)=[ fR y+(3/2)f'a-f a' ]/c.                 (9)

Indeed, (1) implies `c+fR'=(3/2)f'R`. Substitution of (6) then gives

    (fz+a)/R
       = [fR y+(c a-fT)/R]/c
       = [fR y+(3/2)f'a-f a']/c.

Since `z^3=fz`, this is `B_0`. The differential computation in Section 2
therefore proves, in the algebraic differential module of (5),

    dB=y dx.                                         (10)

In particular this is not merely a meromorphic or multivalued primitive.

## 4. Arithmetic facts used in the unit proof

All points in (8) are algebraic. The finite certificates in this section
serve only to prove that specified elliptic points are nontorsion. The
infinite assertion about units is proved from them in Section 5.

### 4.1. The quartic splitting field and four independent square classes

Scale `w=8t` and put

    S_4(w)=4096 s(w/8)
          =w^4+12w^3+84w^2+280w+504.

Modulo 5 it is

    (w+2)(w^3+4w+2),

and the cubic has no root in `F_5`. Modulo 13 the quartic has no root:
its values at `w=0,...,12` are

    10,10,4,9,1,6,9,6,4,8,8,5,11.

The factorization modulo 5 forces any factorization over `Q` to have a
factor of degree at least three; absence of a rational root modulo 13
excludes a remaining linear factor. Thus the quartic is irreducible. Its
discriminant is

    (2^6 3^3 7)^2.

Its Galois group is therefore a transitive subgroup of `A_4`; the
unramified factorization of type `1+3` modulo 5 supplies a 3-cycle and
rules out the Klein four group. Its splitting field `K` has group `A_4`.

Let `L=K(η)`, with `η^2=21`. Since `A_4` has no quotient of order two,
`K∩Q(η)=Q`, and `Gal(L/Q)=A_4×C_2`. In particular its unique quadratic
subfield is `Q(√21)`.

The four classes of `ξ_i` in `L*/L*²` are independent. To prove this,
the set of relations among them is an `A_4`-stable subspace of `F_2^4`.
Any nonzero vector in that subspace forces the all-ones vector into the
subspace: sum the conjugates for a vector of weight one or three; add
the complementary conjugate for weight two; weight four is immediate.
But

    product_i ξ_i=63/512=14(3/32)^2

is not a square in `L`, since `√14` is not in its unique quadratic
subfield. This proves independence.

Consequently `L'=L(r_1,...,r_4)` has the full group `(C_2)^4` over `L`,
which changes the four signs independently. The sign character of
`z_i=ηr_i b(ξ_i)` is the `i`th coordinate character. The character of
`z_0` is their product: up to the fixed choice of sign,

    z_0=(4/21)η r_1r_2r_3r_4.                        (11)

These five characters are distinct and nontrivial.

### 4.2. Two elliptic curves and exact reduction counts

Set `a_0=3/32` and consider

    E_+: v^2=u^3+u^2+(5/8)u+3/32,
    E_-: V^2=U^3+(5/8)U^2+(3/32)U+9/1024.

The changes of variables `X=16u,Y=64v` and `X=16U,Y=64V` give the integral
models

    E_+: Y^2=X^3+16X^2+160X+384,
          discriminant -2^18·3·7^2;
    E_-: Y^2=X^3+10X^2+24X+36,
          discriminant -2^8·3^3·7^2.                 (12)

The following are direct finite-field counts. The quartic-root column
always refers to `S_4` in the variable `w=8t`.

| Curve | Prime | Number of points, including infinity | Quartic roots needed |
|---|---:|---:|---|
| `E_+` | 5 | 10 | `3` |
| `E_+` | 19 | 21 | `9` |
| `E_-` | 167 | 186 | `3,15,52,85` |
| `E_-` | 251 | 256 | `53,98,120,219` |
| `E_-` | 379 | 395 | `6,103,115,143` |

At the first two primes the integral `E_+` coordinates over the indicated
root are respectively `(X,Y)=(1,1)` and `(18,7)`. They give simple solutions
of `s(u)=0, v^2=q(u)` after undoing the scaling. Hensel lifting therefore
gives degree-one places at 5 and 19 for each conjugate point field
`Q(ξ_i,z_i)`. These fields really have degree eight: independence from
Section 4.1 makes `q(ξ_i)=21ξ_i b(ξ_i)^2` nonsquare in `Q(ξ_i)`.
The same two rational primes split in `Q(√6)`, the field of `(0,z_0)`.

At the last three primes `S_4` splits completely, and square roots of 21
are respectively `45,71,20`. These are unramified primes of `L=K(√21)`
with degree-one places. All the elliptic reductions are good by (12).

For a torsion point on an elliptic curve with good reduction, the kernel
of reduction is primary for the residue characteristic. Thus a torsion
prime different from that characteristic must divide the finite group
order. The orders `10,21` exclude every torsion prime, including 5 and 19
by using the other reduction. Likewise `186,256,395` have greatest common
divisor one and exclude the three residue characteristics by the other
orders. We obtain

    E_+(Q(ξ_i,z_i))tors=0,
    E_+(Q(z_0))tors=0,
    E_-(L)tors=0.                                    (13)

The finite counts were first located with Sage and were independently
enumerated by the controller in elementary Python. The worker replayed
the following separate elementary enumeration, which gives exactly the
table, the displayed roots, and square roots of 21:

```python
def count(p, a2, a4, a6):
    total = 1  # point at infinity
    for x in range(p):
        v = (x*x*x + a2*x*x + a4*x + a6) % p
        total += 1 if v == 0 else (2 if pow(v, (p-1)//2, p) == 1 else 0)
    return total

def quartic_roots(p):
    return [x for x in range(p)
            if (x**4 + 12*x**3 + 84*x*x + 280*x + 504) % p == 0]

for p in (5, 19):
    print(p, count(p, 16, 160, 384), quartic_roots(p))
for p in (167, 251, 379):
    print(p, count(p, 10, 24, 36), quartic_roots(p),
          [r for r in range(p) if r*r % p == 21])
```

No numeric height estimate or unbounded search is a premise.

### 4.3. Independence of four points on E_-

The points

    Q_i=(a_0/ξ_i, a_0η b(ξ_i)/ξ_i) in E_-(L)

are distinct, because their first coordinates are distinct. Put

    P=(0,a_0),       Q_d=(3/8,3η/32).

All are nonzero points of `E_-(L)`, so (13) makes them nontorsion.
The same is true of `Q_i-Q_j` for `i!=j`.

The function on `E_-`

    h(U,V)=UV-η(U^2/6+5U/224+3/896)

has a pole of order exactly five at the elliptic origin `O`. Its five
distinct zeros are `Q_1,...,Q_4,Q_d`, as follows from (2), or by direct
substitution. The point `Q_d` corresponds to `ξ=1/4`, which is not a
root of `s`. Therefore

    Q_1+Q_2+Q_3+Q_4=-Q_d.                            (14)

The four `Q_i` are linearly independent in `E_-(L)⊗Q`. Indeed the map
from the permutation representation `Q^4` sending the `i`th basis vector
to `Q_i` is equivariant for `Gal(K/Q)=A_4`, with `η` fixed. This
representation is the direct sum of the trivial line and the irreducible
three-dimensional augmentation representation. The map is nonzero on
the trivial line by (14), and nonzero on the augmentation representation
because `Q_i-Q_j` is nontorsion. Its kernel is consequently zero.

The elementary representation fact used here follows, for example, because
`A_4` is doubly transitive on four letters: the rational permutation
representation has endomorphism dimension two, one dimension supplied by
the trivial summand, leaving an irreducible augmentation summand.

Finally the involution of `L/K` sends every `Q_i` to `-Q_i`, while it fixes
`P`. It follows that `Q_1,...,Q_4,P` are linearly independent over `Q`.

## 5. The full unit group is constant

Let a divisor supported on the entire set (8) have trivial divisor class:

    D=n_+ I_+ + n_- I_- + n_0 M_0
       + sum_i (n_i^+ M_i^+ + n_i^- M_i^-),
    deg D=0.                                        (15)

The coefficients are integers. Consider the two morphisms from the smooth
projective genus-two curve to the elliptic curves:

    π_+(x,z)=(x^2,z) in E_+,
    π_-(x,z)=(a_0/x^2,a_0 z/x^3) in E_-.             (16)

They extend over every point of `Cbar`. Under `π_+`, the two infinity
points map to the elliptic origin, the pair `M_i^±` maps to
`A_i=(ξ_i,z_i)`, and `M_0` maps to `A_0=(0,z_0)`. Under `π_-`,

    M_i^+ -> Q_i,        M_i^- -> -Q_i,
    M_0 -> O,           I_+ -> P,       I_- -> -P.

Pushforward of a principal divisor is principal (the divisor of its
function-field norm). Thus (15) gives on `E_+`

    n_0 A_0 + sum_i (n_i^+ + n_i^-) A_i = O.         (17)

The five points in (17) carry the five distinct characters from (11).
Apply the corresponding character projectors for `Gal(L'/L)=(C_2)^4`.
For each term this gives its coefficient times 16 times that point equal
to zero. Every point is nontorsion by (13), so

    n_0=0,       n_i^+ + n_i^-=0 for every i.         (18)

The `E_-` pushforward is

    sum_i (n_i^+ - n_i^-) Q_i + (n_+ - n_-)P=O.

Section 4.3 now gives `n_i^+-n_i^-=0` and `n_+=n_-`. Combined with (18)
and `deg D=0`, this makes EVERY coefficient in (15) zero.

These Galois operations are valid even if the initially chosen principal
function has arbitrary complex coefficients: all the group sums displayed
above are sums of algebraic points. Equality to the elliptic origin over
`C` is the same equality over the algebraic closure of `Q`.

For a unit on the smooth affine curve (5), its divisor on `Cbar` is
supported on exactly the deleted set (8), with degree zero. The result
just proved makes that divisor zero. A rational function without zeros
or poles on the projective curve is constant. Therefore

    O(C)*=C*.                                        (19)

This argument checks all ten potential independent degree-zero boundary
divisor classes. It neither assumes one place at infinity nor substitutes
the absence of a visibly displayed unit for a proof of (19).

## 6. Field scope and the remaining Jacobian problem

All coefficients are algebraic numbers, and the argument proves geometric
constancy of the unit group. Base extension to any field containing these
coefficients preserves the same independence of the eleven constant boundary
points: the elliptic-point equalities used above remain faithful under field
extension. In particular, over `k=C(P)` this constant curve still satisfies
`O(C_k)*=k*`, remains a smooth closed plane curve of genus two, and has the
polynomial primitive (9).

Thus a Galois twist is unnecessary, and neither version of the standalone
curve principle is rescued by requiring geometric constant units. The
construction does not realize this curve as the actual generic fiber of a
polynomial on the original `C²`: that requires a rational total surface with
the specified polynomial map and the compatible primitive throughout its
family. The reverse reduction in the repository is not reproved or used as
a theorem producing such a total surface. No conclusion about a Keller
counterexample follows.

The earlier genus-one exclusion also remains intact: it requires a
nowhere-zero exact differential `dQ`; the present statement only concerns
the exact coordinate form `y dx`.

## Provenance and verification

- The construction, half-sheet cancellation, polynomial primitive, elliptic
  quotient argument, and square-class proof are derived in this worker
  attempt. No historical novelty is asserted.
- The controller independently supplied the elementary elliptic reduction
  certificates and the resulting torsion bounds. The worker's separate
  elementary replay is printed in Section 4.2. The earlier exploratory Sage
  `order()` outputs are not premises of the proof.
- The local repository's earlier exact-curve construction was read and used
  to identify the whole-fiber deletion problem. Its reverse generic-fiber
  reduction and genus-one theorem are kept within their stated scopes.
- A primary mathematical answer by Robert Bryant on
  [MathOverflow, 14 September 2014](https://mathoverflow.net/questions/180815/what-are-the-exact-holomorphic-lagrangians-in-complex-2-space)
  was found as a discovery pointer for derivative coordinates. No embedding
  or unit-group theorem is taken from it, and no proof prose is imported.
  Standard facts used with their adapters above are Riemann–Hurwitz for a
  squarefree sextic double cover, good reduction of elliptic torsion,
  function-field norms of divisors, and elementary Galois/representation
  theory.
- This is a complete author-proof candidate, not an independent audit or
  a formal certificate. No authoritative repository file was changed,
  and no commit or push was made by this worker.
