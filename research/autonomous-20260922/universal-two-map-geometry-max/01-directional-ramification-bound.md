# A ramification bound in every target coordinate

22 September 2026. **AUTHOR-PROOF; independent review required.**
Task-start source revision: `4bf6992e6c5577dfd34301ce336bffeda775a045`.
This note changes no authoritative state and makes no novelty claim for the
classical geometric inputs.

The result applies to every original plane Keller map and every polynomial
target coordinate, including exceptional linear directions. It strengthens
the reviewed generic-direction discriminant screen in precisely that respect.
It is not an unrestricted inverse theorem: the first surviving directional
case is a rational generic fibre with two polar ends.

## 1. Statement and original carriers

Let

    F=(P,Q): X=A2_(x,y) -> A2

have nonzero constant Jacobian, and let `mu=[C(x,y):C(P,Q)]`. Retain the
actual finite normalization factorization

    X subset Y --pi--> A2.

Let `(U,V)` be any polynomial coordinate system on the TARGET plane. Write
`u=U(P,Q)`, `v=V(P,Q)` for the actual source polynomials. They are again a
Keller pair, and the field degree is still `mu`.

For each ramified prime `E_i` of `pi`, write `e_i` for its normal ramification
index, `C_i=pi(E_i)` for its reduced image curve, and `f_i` for its residue
degree over `C_i`. Several `E_i` may have the same image. Define

    d_U(C_i) = deg(C_i^nu -> A1_U),
    R_U = sum_i (e_i-1) f_i d_U(C_i).                    (1)

All maps in (1) are induced by the actual finite map. The degrees are not
total degrees of the image curves. Section 2 proves that the maps to `A1_U`
are finite and nonconstant for every choice of the target coordinate.
Unramified missing primes have coefficient zero in (1); they are still
retained in the complete nonproper set used below.

**Theorem.** If `F` is not invertible, then

    R_U >= mu                                           (2)

for every polynomial target coordinate `U`.

More precisely, let `g_U` be the genus of the smooth projective completion
of a generic fibre of `u`, and let `k_U` count its branches along which
`v` has a pole. Then

    R_U = mu + 2 g_U + k_U - 2.                         (3)

The exceptional value `R_U=mu-1` forces `g_U=0`, `k_U=1`, and invertibility.
If equality holds in (2) for a noninvertible map, then necessarily

    g_U=0, k_U=2.                                      (4)

There is no claim here that (4) cannot occur.

No smoothness of `Y`, single missing prime, residue-degree-one hypothesis,
finite singularity classification, Nori positivity, marked cap, or
irreducible-fibre target reduction is assumed.

## 2. Complete nonproper support and fixed polar ends

Let `C` be the COMPLETE reduced nonproper set of `F` in the coordinates
`(U,V)`. Use the classical actual-source facts that every component has a
polynomial normalization and that a Keller nonproper set has no component
isomorphic to `A1`. Both statements are recalled in Chau,
arXiv:0804.3172v3, Section 2, Theorem 3 and its preceding paragraph. The
primary statement and proof of the polar-end consequence, Theorem 4, were
read; no assertion from the erroneous earlier versions is used.

For any irreducible component `C_j`, the restriction of `U` is nonconstant.
Otherwise `C_j` would be the whole line `U=c`, which is isomorphic to `A1`
and is excluded by the stated theorem. Choose a polynomial normalization
`t -> (a_j(t),b_j(t))`. The polynomial `a_j` is nonconstant, so
`C[t]` is finite over `C[a_j]`. The intermediate coordinate ring
`C[a_j,b_j]` is therefore finite over `C[a_j]` as well. Hence

    U:C_j -> A1

is finite, including when `C_j` is singular. Properness holds on the actual
curve, not only on its normalization.

Fix any `c_0 in C` and choose a small disk `D` about it. Since there are
finitely many components and their projections to `U` are proper, there is
`A>0` such that

    C intersect (D x {|V|>A}) is empty.                 (5)

The actual restriction of `F` over the complement of `C` is a finite etale
cover of degree `mu`. Thus its restriction over the product in (5) is a
finite analytic cover of a disk times an annulus. A disk is simply connected;
the connected components of this cover, equivalently the orbits of its one
annular monodromy permutation, do not vary with the parameter in `D`.
They give exactly the `v`-polar ends of the fibres `u=c`. Every such end
eventually lies over `|V|>A`, and an end with finite `v` limit does not.

Consequently `k_U` is the number of polar ends of EVERY fibre `u=c`, not just
the generic fibre. This argument uses all of `C`, all retained sheets, and
the finite cover; no boundary graph alone provides it. It is the explicit
proof of Chau's Theorem 4 at the present source notation.

## 3. Directional Riemann--Hurwitz

For a general value `c`, the curve

    B_c = pi^(-1)({U=c})

is a smooth affine curve, finite of degree `mu` over `A1_V`.
Here are the relevant genericity requirements. Avoid the finitely many
images of singular points of the normal surface `Y`; the singular points of
the branch and missing curves; exceptional points of their finite maps;
and critical values of their projections to `U`. No ramification prime or
unramified missing prime is contained in a `U`-fibre, by Section 2.
At a generic branch point, transverse base change of the tame local map
gives the usual smooth curve ramification of index `e_i`.

The open curve `B_c intersect X` is the generic fibre of the polynomial
submersion `u`; it is geometrically integral. This is the same reviewed
constant-field adapter used in the generic-direction discriminant proof.
For clarity, it does not require all special fibres to be irreducible:
if the relative algebraic closure of `C(u)` in `C(x,y)` were nontrivial,
its affine normalization over `C[u]` would give a curve dominated by an
affine source line. Its normalization is `A1` (a rational affine curve with
two or more punctures has a nonconstant unit, whose pullback to `A1` is
impossible). Thus `u=h(w)` with `w in C[x,y]` and `deg h>1`. A root of `h'`
has a preimage under the nonconstant polynomial `w`, contradicting that
`du` never vanishes. This proves the needed generic integrality.

Since `B_c intersect X` is dense in every component of `B_c`, the curve
`B_c` is connected and irreducible. Its total finite ramification over `V`
is exactly (1): a general `U`-fibre meets the normalization of `C_i` in
`d_U(C_i)` distinct points and has `f_i` points of `E_i` above each. No
other finite ramification occurs, because `F` is etale on all of `X` and
the exceptional finite points were avoided.

Let `bar B_c` be its smooth projective completion. Finiteness over `A1_V`
means that the points of `bar B_c-B_c` are exactly the poles of `V`.
Their number is `k_U>=1`, and the total ramification above `V=infinity`
is `mu-k_U`. The ordinary Riemann--Hurwitz formula gives

    2g_U-2 = -2mu + R_U + (mu-k_U),

which is (3). Deleting the finitely many missing-normalizer points from
`B_c` to recover the original source fibre changes neither the genus nor
these polar ends: their `V` values are finite.

## 4. The equality obstruction uses the plane source

If `R_U<=mu-1`, equation (3), `g_U>=0`, and `k_U>=1` force

    R_U=mu-1, g_U=0, k_U=1.                            (6)

By Section 2 every fibre `u=c` has exactly one `v`-polar end. Every
irreducible component of a fibre must have at least one such end. Indeed,
`du` is nowhere zero, so each fibre is smooth and reduced; the Keller
condition makes `v` nonconstant on each of its components. A nonconstant
regular function on an affine curve has a pole on its smooth projective
completion. Therefore every fibre of `u` is irreducible.

Apply Neumann--Norbury, *Nontrivial rational polynomials in two variables
have reducible fibres*, arXiv:math/9805093v1, Theorem 2. Its exact hypotheses
are now proved on the ORIGINAL plane: `u` has rational generic fibre and
every fibre is irreducible. The theorem says that `u` is a polynomial
coordinate. The two-page primary paper, including its proof, was read.

Choose its source coordinate mate `w`, so `C[x,y]=C[u,w]` and
`J_(x,y)(u,w)=d in C*`. In these coordinates write `v=H(u,w)`. The Keller
equality gives

    d H_w = J_(x,y)(u,v) in C*,

so `H(u,w)=a w+b(u)` with `a in C*`. Hence `(u,v)` is an automorphism,
and composing with the inverse of the original target automorphism `(U,V)`
makes `F` an automorphism. This proves (2).

The plane-specific step is the theorem about rational polynomial fibrations
of the original `A2`. Smoothness or finite freeness of `Y` plays no role in
it. In dimension three the corresponding fibres are surfaces, so neither
this curve Riemann--Hurwitz argument nor this rational-plane-polynomial
theorem applies. The actual three-variable control in
`docs/control-normalization.md` is therefore not excluded by this proof.

A direct nonplane calibration is

    Y=A2_(s,t), X={t!=0}, pi(s,t)=(s,t^m), m>=2.

The map is etale on the whole retained `X=A1 x G_m`. For `U=s`, it has
`mu=m`, `R_U=m-1`, rational fibres, one `V`-polar end, and irreducible
retained fibres. It is not invertible. The missing hypothesis is exactly
that the retained source is `A2`, as required in the Neumann--Norbury step.

## 5. Application, comparison, and the first gap

In the reviewed negative-Nori-margin target/local control,

    p(t)=t^4+t^3,
    q(t)=t^6+(3/2)t^5+(3/8)t^4-(1/16)t^3,
    mu=5, one missing prime, e=2, f=1.

Any actual source with this complete finite-normalizer data would satisfy

    R_U=(e-1)f deg p=4<5=mu.

It is therefore impossible. The negative Nori margin `-2` remains a correct
target/local/scalar control; it never asserted a connected global finite
cover or a plane source. This deduction supplies no positive-margin theorem.

This particular control is also already excluded at connected-cover scope
by the independently reviewed one-value tangency bound in the earlier
projection-rigidity packet: `p'=t^2(4t+3)`, so `t=-3/4` is a smooth simple
projection critical point and `mu<=4-1+1=4`. Thus the application alone is
not a new exclusion. The added statement here is (2), uniformly for every
target coordinate, with arbitrary ramification, residue degrees, number of
missing primes, and singular normalizer.

For the smooth-point assertion, a direct rational-polynomial check gives

    p''(-3/4)=9/4, q'(-3/4)=27/128,
    gcd(p(t)-p(-3/4),q(t)-q(-3/4))=t+3/4               (monic).

Thus this image has only one normalization preimage and is immersive; it
is not one of the nodes. These equalities were replayed with a separate
`fractions.Fraction` polynomial-remainder calculation from the displayed
`p,q`, rather than from the older pair-scheme resultant.

The reviewed generic-direction result instead proves

    deg Delta_pi >= mu+1

using TWO rational components. It does not say that every exceptional
direction has positive genus. Here the degree in one fixed projection is
used, and all special fibres are shown irreducible only in case (6).
No arbitrary target change is assumed to preserve rationality.

The first remaining directional case is `R_U=mu`, which gives precisely
`g_U=0,k_U=2`. Two polar ends permit a reducible special fibre. Neither
Neumann--Norbury nor the two-rational-component theorem applies without a
further producer. Higher `R_U` also permits positive genus. There is no
source-uniform bound here forcing `R_U<=mu-1`; unrestricted JC2 stays open.

### Source provenance

Primary inputs read at the stated versions:

- Chau, arXiv:0804.3172v3, Sections 2--4: polynomial nonproper components,
  exclusion of affine-line components, and the proof of constant polar ends;
  the main theorem requires TWO rational components.
  <https://arxiv.org/pdf/0804.3172v3>
- Neumann--Norbury, arXiv:math/9805093v1, both pages, especially Theorem 2.
  <https://arxiv.org/pdf/math/9805093v1>

Repository inputs read, with SHA-256 at author freeze:

    actual-source interface 201:
      1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
    actual-source interface review 202:
      ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
    06-projection-rigidity-and-discriminant-budget.md:
      c6fb6cd4c8062e3664cd89318ee24913b8bae5985015b329229b6ff9060f7631
    projection-rigidity review 136:
      41a4ed9db70234eafa64d61f0fd157c9c75f2e24a68956407f14ee03ef4ebbf8
    nori-source-continuation/proof.md:
      c6b3c459779e6b57b4976b3c4b1be4936a57a10603b82fdf1a424446b8618009
    nori-source-continuation/review-luna-20260922/review.md:
      cc7f48587ac07e8542d1b10299de2d61abca1079da8b6d284c8e6843393cf943

No decisive computation is needed for the theorem, no new checker is
claimed, and this author's reconstruction is not an independent review.
