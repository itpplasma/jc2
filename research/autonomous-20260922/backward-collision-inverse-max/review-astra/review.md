# Independent Astra audit of the planar collision control

22 September 2026. Reviewer: independent Astra Max, `a1_exact_integrality_max`.
Mode: `REVIEW`. Verdict: **PASS WITH SCOPE**. No authoritative status is
changed by this report.

## Frozen inputs

The reviewed author base is
`4bf6992e6c5577dfd34301ce336bffeda775a045`. The ordered concatenation of
the `git diff --no-index /dev/null` patches for `proof.md`, then
`exact_oracle.py`, was independently rehashed as

    6b1c8b120036e04ee99bfea281ad2899c62b134c704a611bb0b697baddf5602a

The author file hashes are unchanged:

| File | SHA-256 |
|---|---|
| `proof.md` | `0c89f694968f0dc3fed4b551c4c5d2c67fa69f05429cd2d80362e23b2f4095b9` |
| `exact_oracle.py` | `92bed9fd463ec0ec57be96f8f6f6925a4d04d47d0f4b6d61cc9350188a07376f` |

The shared checkout advanced during review to
`f43084fb6918dff2ad4623461d145d5da48d1c9d`; the author files remained
unchanged. This review keeps the original frozen base and patch.

I read the complete proof-audit skill and author packet, the scoped
one-line consumer and its review, and the complete two-page primary
[Gwozdziewicz paper](https://arxiv.org/pdf/alg-geom/9305008), Theorem 1.1.
The mandated three-dimensional control and its
[primary source, Section 3.4](https://arxiv.org/html/2608.00222v1), were
also checked. The algebraic construction below needs no theorem about
polynomial Keller quotients.

## Closed graph and full equivalence relation

The change `X=u+Y^2` is a polynomial automorphism. In these coordinates
the proposed graph is defined by

    uv=1,  d(u)(Y'+u^2Y)=n(u).

The zeros of `d` are exactly `0,1,-1`, while `n` takes values `1,2,2`
there. Hence there are polynomials `a,b` with `ad+bn=1`. In the graph
ring this becomes

    d [a+b(Y'+u^2Y)] = 1.

Thus all specified denominators really are units in that ring. Eliminating
`v,Y'` identifies the full quotient with
`C[u,Y,u^-1,(u^2-1)^-1]`. This proves closedness in the entire source
product, primeness, irreducibility, smoothness, and the absence of extra
components. Both projections are open immersions onto the stated `U`.

Reciprocity of `h` makes the second projection the involution `tau`.
Its only possible fixed parameters would be `u=1,-1`, which have been
excluded by the graph equations themselves. The displayed difference-row
identity is valid and separates this closed graph from the diagonal.

Consequently `R=Delta disjoint-union D` is a closed reduced equivalence
relation on the whole plane, with etale projections. Its composition
maps are algebraic on the four open-and-closed components of
`R x_(A2) R`. More precisely, the `D,D` composition is the identity
section over `U`, inside the full diagonal; it does not surject onto the
diagonal outside `U`. This is the intended composition assertion and
does not require a repair to the theorem. The classes have sizes two
on `U` and one outside. The projections are quasi-finite, not finite.

The determinant is exactly one in `(u,Y)` coordinates and hence in the
original coordinates. Direct pullback of `-Y du` gives the stated `dG`;
`G` is regular on `U`, and also satisfies `G(1/u)=-G(u)`. The primitive
comparison with `X dY` is correct. This establishes a regular primitive
on the relation, not the stronger polynomial-source coboundary condition.

## Independent reconstruction of all-line incidence

To avoid reproducing the author's elimination, use invariant coordinates

    r=u+u^-1,
    z=u^2(Y-h(u))/(u^2-1),
    D0=r^2-4,  H0=(r^2-3)^2,  h=H0/D0.

Both `r,z` are fixed by `tau`. Conversely

    u^2-ru+1=0,  Y=h+(1-u^-2)z,

identify the graph ring with the quadratic etale algebra over
`C[r,z,D0^-1]`. Its derivative `2u-r=u-u^-1` is a unit, and the
nontrivial automorphism exchanges the two roots. Therefore this latter
ring is the actual invariant ring and describes `D/<swap>`.

Divide the secant coefficients by the unit `u-u^-1`. With

    S=2h-D0 z,  T=h^2-h D0 z-D0 z^2,

the resulting projective triple is

    [r z : -1-r z S : h+(2-r^2)z+r z T].              (A)

This is obtained directly from the two original source points. It has
no base point: `r z=0` makes its second entry `-1`.

For horizontal lines, `r=0` gives

    [0:-1:-9/4+2z].

Thus every `Y=k` occurs. Its entire fibre is finite: the horizontal
condition is `r z=0`; the `r=0` branch has one prescribed `z`, and the
`z=0` branch satisfies the monic quartic `H0-k D0=0`.

For a nonhorizontal line `X+bY+c=0`, (A) has `r z!=0`. Its two
coefficient equalities are equivalent, after multiplication by units,
to

    E1 = r D0^2 z^2-r(b D0+2H0)z-D0 = 0,
    E2 = r D0^3 z^2+r(c D0^2+H0^2+b H0 D0)
                         +(r^2-2)D0^2 = 0.

Set

    U0=b D0+2H0,
    K0=r(c D0^2+H0^2+b H0 D0)+(r^2-1)D0^2,
    F=D0 K0^2+r U0^2 K0-r D0^2 U0^2.

Then `E2-D0 E1=r D0 U0 z+K0`, and the determinant of their quadratic
Sylvester matrix is exactly

    Res_z(E1,E2)=r^2 D0^3 F.                         (B)

Here `F` is monic of degree 20 in `r` for every `b,c`: its first
summand has degree 20 and leading coefficient one, while the others
have smaller degree. Direct evaluation gives

    F(0)=-1024,  F(2)=F(-2)=16.                      (C)

Over `C`, `F` therefore has a root with `r D0!=0`. At any such root,
(B) yields a common finite root `z` of `E1,E2`, because their quadratic
leading coefficients are nonzero. The constant term of `E1` shows
`z!=0`. Thus (A) gives a genuine unordered collision on the prescribed
line, with every denominator allowed. Conversely all nonhorizontal
collisions have `r` among the finitely many roots of `F`, and at most
two `z` values per root. This proves surjectivity and quasi-finiteness
uniformly, including `b=0`, `c=0`, and every other specialization.

The oracle separately builds a Sylvester matrix from the two actual
original-point line incidences and confirms

    R_author(u;b,c)=u^20 F(u+u^-1;b,c).

It consequently verifies the author's monic degree 40, the values
`1,16,16` at `u=0,1,-1`, and the additional values `-1024` at `u=+i,-i`.
The latter parameters produce only horizontal secants. No exceptional
line direction has been deleted in either derivation.

## Mutations and executable evidence

The independent oracle imports no author code. Its decisive universal
calculation is (B), using the quotient coordinates and explicit
Sylvester determinants rather than the author's remainder in `Y`.
It uses rational arithmetic and verifies 37 identities or exact
polynomial properties. Its two negative mutations are:

1. Replace the source shear `X=u+Y^2` by `X=u`. The same free closed
   symplectic relation then misses every vertical line. Indeed its
   two vertical-incidence equations imply `u^2=1`; the oracle supplies
   the unit certificate
   `[(1-ku)-u(u-k)]/(1-u^2)=1`.
2. Remove the pole term `1/(u-u^-1)^2` from `h`. On the old `U`, the
   involution stays free but its graph is no longer closed in the full
   product: its closure contains the diagonal point obtained from
   `(u,Y)=(1,2)`. The original graph equations reject that point by
   `n(1)=2`. Equivalently, using the enlarged regular domain admits
   that fixed point. This is the precise interpretation of the author's
   pole-removal mutation.

Both the author replay and independent oracle exited zero:

    /Users/ert/code/infra/.venv/bin/python research/autonomous-20260922/backward-collision-inverse-max/exact_oracle.py
    AUTHOR EXACT CHECKS PASSED; no independent review or JC2 closure claimed.

    /Users/ert/code/infra/.venv/bin/python research/autonomous-20260922/backward-collision-inverse-max/review-astra/independent_oracle.py
    INDEPENDENT-COLLISION-AUDIT-PASS; SymPy 1.14.0; 37 exact checks; quotient degree 20; ordered degree 40

Independent oracle SHA-256:

    fb4b7affd33d948c21b50c36360e8a434ff7900af890d695e70d4bae5bbf6375

## Scope decision

The actual-source preamble is correct: the diagonal of an etale separated
map is open and closed in its affine fibre product. Its complement is
therefore closed affine and smooth, with etale projections. A line
restriction is finite onto its curve image and immersive. Factoring
through the normalized image `A1` forces degree one, because a higher
degree polynomial factor has a critical point. Its remaining collisions
lie over finitely many singular points. Thus the actual secant map is
quasi-finite. None of this implies that it misses a line.

Gwozdziewicz Theorem 1.1 has exactly the required plane, characteristic-zero,
constant-Jacobian and actual-line hypotheses. The three-dimensional
counterexample prevents treating this as a dimension-independent inverse
consumer; its three-dimensional collision locus cannot dominate the
four-dimensional space of affine lines. The present two-dimensional
control nevertheless dominates its full two-dimensional line space.

    VERDICT: PASS WITH SCOPE.
    REVIEWED SCOPE: closed irreducible smooth graph; free symplectic
      involution and regular primitive; whole-plane closed transitive
      finite-class etale equivalence relation; surjective quasi-finite
      ordered and unordered secant maps; exact eliminants and mutations.
    FIRST BAD BRIDGE: none in the stated control.
    REPLACEMENT ARGUMENT: none required; (A)-(C) independently reconstruct
      the all-line theorem.
    CONDITIONAL SUFFIX THAT SURVIVES: an actual polynomial Keller map
      injective on one source affine line is an automorphism.
    UNNECESSARY DEPENDENCIES: normalization smoothness, class groups,
      scalar trace regularity, and the three-dimensional example are not
      premises of this control's algebraic construction.
    NON-CLAIMS: no global polynomial Keller quotient, no identification
      of the whole-plane invariant ring with a two-generator polynomial
      target, no polynomial-source coboundary for the primitive, and no
      inverse identities or JC2 counterexample.
    REOPENING CONDITION: use a source property absent from this relation,
      such as its realization as the full equalizer of a polynomial
      Keller pair or the stronger polynomial coboundary condition.

The exact first missing map is from this abstract closed etale relation
to the fibre-product relation of two global source polynomials with
nonzero constant Jacobian. Neither transitivity nor finite classes
constructs that map. The review refutes only their proposed use, with
the listed intrinsic geometry, to force a collision-free affine line.
