# Boundary-image closure and the complete generic cancellation calculation

19 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Base read: `itpplasma/jc2@f5dede1d1d209df8b2fc57a91ef68bd005b573e5`.
This note continues the supplied boundary-cancellation draft and the
conditional endpoint review 154. It proves the missing boundary-image
adapter, solves the generic divisorial cancellation equations, and excludes
an explicitly specified polynomial-source class. It also gives an all-order
localized Jacobian-one control with an actual retained/missing endpoint over
a node. **It does not prove unrestricted JC2.**

No new independent-review status is claimed. The companion exact checker is
an author replay, not a replacement for the proofs or for Luna review.

## 0. Inputs and distinct objects

Use `X=A^2`, `T=A^2` and the actual factorization

    X --j--> Y --pi--> T,

where `Y` is the integral finite normalization of `T` in `C(X)`, `j` is a
dense open immersion, and `pi` is finite. This is the established
normalization setup, not a resolution on which some curves are contracted.
Write `Delta=Y\X`, and let `D` be the ACTUAL nonproper locus of `F=pi*j`.

The endpoint corollary uses the finite-multibranch conclusion of SG04 and
the retained-sheet inclusion of cross-domain packet 05, at their recorded
reviewed scopes. References:

- `research/r30-general-polar-rules/frontier-survivor-gluing-20260919/04-finite-cycle-and-stabilizer-rigidity.md`;
- `research/r30-general-polar-rules/frontier-cross-domain-20260919/05-multibranch-retained-sheet-and-inertia.md`;
- `research/r30-general-polar-rules/frontier-survivor-gluing-20260919/154-y2-retained-missing-endpoint-review/154-y2-retained-missing-endpoint-review.md`.

The cancellation theorems below do not use SG04, M1, ETR, a genus bound, or
any assertion of trace regularity. They are proved directly.

`N` always means field degree. `e` means the divisorial ramification index.
`m` means a source-coordinate pole order. They are not interchangeable.

## 1. Boundary-image theorem: the missing input in review 154

**Theorem 1.** In the above finite-normalization factorization,

    D = pi(Delta).                                           (1)

Every irreducible curve component `D_i` of `D` is therefore the finite,
surjective image of a prime divisor `E` contained in `Delta`.

**Proof.** The image `pi(Delta)` is closed because `pi` is finite. On
`W=T\pi(Delta)` the open immersion has no missing points, so
`F^{-1}(W)=Y_W` and `F` is finite over `W`.

Conversely suppose `F` is proper over an open set `W` meeting
`pi(Delta)`. Then `j_W:X_W -> Y_W` is proper: `X_W` is proper over `W`
and `Y_W` is separated over `W`. Explicitly factor `j_W` as its closed
graph in `X_W x_W Y_W`, followed by the proper projection to `Y_W`.
Thus its image is closed. It is also open and dense in the integral
`Y_W`, hence equals `Y_W`. This contradicts the missing point over `W`.
The finite and proper loci agree here since `F` is quasi-finite.
This proves (1).

There are finitely many irreducible components of `Delta`. Their images
are closed; an irreducible curve component `D_i` of their union must be the
image of one of them. A finite surjective morphism preserves dimension,
so that component is a curve, hence a prime divisor on the surface `Y`.
No purity-of-boundary assertion is needed. QED.

**Source audit.** The graph/properness fact and dimension statement were
checked in the primary Stacks Project text, not merely a search summary:

- Tag 01W6: an S-morphism from an S-proper scheme to an S-separated scheme
  is proper. https://stacks.math.columbia.edu/tag/01W6
- Tag 01WN: finite iff affine and proper.
  https://stacks.math.columbia.edu/tag/01WN
- Tag 02LS: proper and quasi-finite implies finite.
  https://stacks.math.columbia.edu/tag/02LS
- Tag 0ECG: integral surjective morphisms preserve dimension.
  https://stacks.math.columbia.edu/tag/0ECG

**Endpoint corollary.** Under the SG04 and retained-sheet inputs, choose a
finite multibranch point `p` of `D`, and any component `D_i` through it.
Theorem 1 supplies `E -> D_i`. Finite surjectivity supplies `q in E` over
`p`. The retained-sheet theorem puts `q` in `C_ret`. Thus

    q in E intersect C_ret,   q notin X,   pi(q)=p.            (2)

This supplies exactly review 154's missing boundary-image premise. It does
not upgrade the old review itself or re-review its other inputs.

In particular, for some irreducible retained curve `C_i` in `C_ret`, the
punctured retained curve `C_i^o=C_i intersect X` has an end outside `X`
above a finite multibranch target value. The *punctured* curve `C_i^o`
cannot itself be finite over its target component `D_i`: if
`C_i^o -> D_i` were finite, it would be proper, while `C_i -> D_i` is
finite and hence separated. The inclusion `C_i^o -> C_i` would then be
proper, with image both open dense and closed in the integral curve `C_i`,
forcing `C_i^o=C_i`, contrary to the displayed boundary point in (2).

The identity-map/abstract-nodal-curve control in review 154 is respected:
for the identity, `Delta` and the ACTUAL `D` are empty. One may not substitute
an arbitrary auxiliary nodal curve for the actual nonproper locus.

Neither (1) nor (2) supplies a smooth transverse chart at `q`. Passing to a
resolution can separate the strict transforms by exceptional curves.

## 2. Exact cancellation identity, with arbitrary source valuations

Work first at a GENERIC smooth point of the strict transform of a missing
prime `E` dominating a target curve `D_i`. Choose target coordinates `(s,t)`
near a smooth point of `D_i`, with `D_i=(s=0)`. On a smooth source model,

    s=u^e alpha(u,v),   t=tau(v)+u beta(u,v),
    E=(u=0),           alpha|E != 0, tau' not identically 0.

The target coordinate change contributes a unit: `dP wedge dQ` need not
literally equal `ds wedge dt`, but their divisorial orders agree. Therefore

    ord_E(dP wedge dQ)=e-1.                                 (3)

A point over a node/cusp, a zero of `tau'`, or a singular point of the
normalizer must not be silently treated as this generic chart.

Write `x=u^a f`, `y=u^b g` with arbitrary integers `a,b` and units at the
generic point of `E`. Direct differentiation gives

    dx wedge dy = u^(a+b-1) C(u,v) du wedge dv,
    C = a f g_v - b f_v g + u(f_u g_v-f_v g_u).              (4)

The Keller identity and (3) imply precisely

    ord_u C=e-a-b >= 0.                                    (5)

Let `f=sum f_i(v)u^i`, `g=sum g_j(v)u^j`. For every `n>=0`,

    C_n = sum_(i+j=n) ((a+i) f_i g'_j-(b+j) f'_i g_j).      (6)

Thus `C_0,...,C_(r-1)=0`, `C_r!=0`, where `r=e-a-b`.
These are the complete order constraints, not just the leading row.
Matching the full target form additionally fixes the nonzero leading
coefficient and higher coefficients; it is not an independent contradiction.

For `a=-m,b=-k` with both coordinates polar, `r=e+m+k`, and

    k g_0 f'_0 - m f_0 g'_0=0,
    f_0^k/g_0^m in C*.                                    (7)

Terminology correction to the earlier chat: (7) is a binomial relation
between initial forms, but it DOES show that the valuation is not the
monomial weight valuation in the fixed coordinates `(x,y)`. The binomial
`x^k-c y^m` has value strictly greater than `-mk`. This does not preclude
monomialization in other local or polynomial coordinates.

## 3. All-order normal form, not an indefinite cancellation search

At least one source coordinate has a pole at the generic point of a
missing prime. Otherwise the inclusion of `C[x,y]` into its valuation
ring would extend the generic source point into `X`; separatedness of
`Y` would identify this center with the missing generic point. Relabel
coordinates (and orientation if needed), writing `ord_E x=-m`, `m>=1`.

**Theorem 2 (generic analytic/formal normal form).** After choosing a local
m-th root of the unit in `x=u^-m f`, there are local analytic/formal
coordinates `(z,w)` on a nonempty open part of `E` with

    x=z^-m,
    y=phi(z)+z^(m+e) w,
    phi(z)=sum_(r=b)^(m+e-1) c_r z^r,   c_r in C,           (8)
    dx wedge dy=-m z^(e-1) dz wedge dw.

This is a local parameter change, NOT a polynomial source automorphism.
It need not extend across all special points of `E`. Its local roots also
need not glue globally without monodromy.

**Proof.** Put `z=u f^(-1/m)` on a small chart where the root exists.
Then `x=z^-m`, and retain an independent coordinate `v`. Write the
convergent/formal Laurent expansion `y=sum y_r(v)z^r`. Because

    dx wedge dy=-m z^(-m-1) y_v dz wedge dv,

(3) is equivalent to `ord_z y_v=m+e`. All `y_r` with `r<m+e` are
therefore constant in `v`; call their finite Laurent sum `phi`. Write
`y=phi+z^(m+e)H(z,v)`. The derivative `H_v|E` is nonzero generically,
so `w=H(z,v)` is a valid local coordinate after deleting its zero locus.
This proves the exact expression (8), at all orders. QED.

**Theorem 3 (the additional exactness condition).** For an actual
polynomial Keller source the coefficient in (8) obeys

    c_m=0.                                                 (9)

**Proof.** The closed polynomial one-form `Q dP+x dy` has a polynomial
primitive on `A^2`. Pull it back to a small transversal `w=w0` to `E`.
Its primitive is meromorphic there, hence its derivative has zero residue.
`P,Q` are regular at this finite target end, so `Q dP` has no pole there.
In (8), `Res_z(x dy)=m c_m`; the `z^(m+e)w` term contributes no residue
since `e>=1`. Characteristic zero gives (9). QED.

The second primitive is not an independent extra equation:
`Theta_1+Theta_2=PQ+xy+constant`.

**Exact sufficiency for the LOCAL identities.** For ANY `m,e>=1` and ANY
finite Laurent polynomial `phi` with exponents `<m+e` and `c_m=0`, set

    P0=-(m/e)z^e,   Q0=w.

Then (8) gives `dP0 wedge dQ0=dx wedge dy`, and

    Theta1=z^e w+sum_(r!=m) [r c_r/(r-m)] z^(r-m),
    Theta2=P0 Q0+xy-Theta1                                (10)

are meromorphic primitives of the two closed one-forms. All cancellation
rows hold, to arbitrary order; all those exact-form loop periods vanish.
This is a formal/analytic control, not an actual polynomial source.
For `m>1`, do not identify `C(z,w)` with `C(x,y)` without a field adapter.

Thus higher cancellation alone cannot supply the hoped-for contradiction.
The complete generic local problem reduces to a finite Laurent jet with
one forbidden coefficient, not an endless sequence of new independent
obstructions. Neither (8) nor (9) claims that the jet is globally realizable.

## 4. A genuine polynomial-source exclusion

**Theorem 4 (polynomial-shear-rectifiable class).** In (8), suppose

    phi(z)=H(z^-m) for some H in C[X].                     (11)

Then no polynomial Keller pair can be regular at the finite target end.

**Proof.** The actual source change `y0=y-H(x)` is a polynomial
Jacobian-one automorphism, and (8) becomes

    x=z^-m,   y0=z^(m+e)w.

For a polynomial in `x,y0`, monomials have values
`-m i+(m+e)j`. At a fixed value, distinct monomials have distinct powers
`w^j`, so their leading coefficients cannot cancel identically along `E`.
Regularity of `P,Q` along `E` therefore excludes every nonconstant
`x^i` monomial having `j=0`. Consequently, as GLOBAL polynomials,

    P=P_const+y0 A(x,y0),   Q=Q_const+y0 B(x,y0).

Their Jacobian is divisible by `y0`, contradicting the constant 1. QED.

**Corollary.** No unramified missing prime (`e=1`) can have pole order
`m=1` for a global polynomial source coordinate. Indeed, (8) then allows
only exponents `r<2`; (9) kills `r=1`, and all remaining exponents are
nonpositive integer powers of `z`, hence form a polynomial in `x=z^-1`.
Apply Theorem 4.

More generally every surviving jet in this analysis must have an
ESSENTIAL exponent `r` with

    c_r!=0,  r<m+e,  r!=m,  r notin {0,-m,-2m,...}.         (12)

For `m=1`, at least one of `c_2,...,c_e` must be nonzero. For other `m`,
nonintegral Puiseux powers relative to `x` can also obstruct the legal
shear. No bound on these data in terms of field degree alone is proved.
These are scoped deductions, with no claim of historical novelty.

## 5. All-order global localized control WITH the actual endpoint

This strengthens the simple formal model: it has a finite normalizer,
an actual nonproper nodal value, both source coordinates polar, an escaping
retained curve, and both primitive identities. Its source is NOT `A^2`.

Choose integers `e,k>=1` and `c!=0`. On `Y_*=A^2_(u,v)` put

    p(u)=u^e(u-1),   H(u)=(e+1)u-e,
    pi_*=(p(u),v),
    X_*=Y_* minus {u H(u) (v-u+1)=0},
    x=1/u,          y=c u^-k-u^2 p'(u)v.                  (13)

The map `pi_*` is finite of field degree `N=e+1`; its normalizer is `Y_*`.
On `X_*`, `(x,y)` are birational coordinates and

    dx wedge dy=p'(u) du wedge dv=dP wedge dQ.

More explicitly, with `h(x)=e+1-e x`,

    P=(1-x)/x^(e+1),
    Q=x^(e+2)(c x^k-y)/h(x),   J_(x,y)(P,Q)=1.           (14)

The ring is a localization of `C[x,y]` obtained by inverting `x`, `h(x)`,
and `x^(e+3)(c x^k-y)+(x-1)h(x)`. In particular it has nonconstant units,
and the target functions in (14) are not both polynomials on the full plane.

The actual nonproper image contains

    D1: U=0,
    D2: U=V(V+1)^e,

and the vertical line `U=p(e/(e+1))`, which misses `(0,0)`.
`D1,D2` meet transversely at `p_*=(0,0)`.
The missing component `E_*=(u=0)` contains `q_*=(0,0)` above `p_*`.
The preimage of `D2` has a missing component `v=u-1` and a retained germ
through `q_*`, defined by

    K(u,v)=[p(u)-v(v+1)^e]/(u-v-1)=0.                   (15)

This is a polynomial; `K(0,0)=0`, `K_v(0,0)=1`. Its branch through
`q_*` is smooth and transverse to `E_*`, and its punctured germ belongs
to `X_*`. It is an actual retained component over `D2`, not an arbitrarily
chosen curve. Along it `v=-u^e+O(u^(e+1))`; its endpoint ramification
index is `e`, even though the map on the retained open source is etale.

Along `E_*`, `ord x=-1`, `ord y=-k`, and the bracket of (4) is exactly

    C=u^(e+k+1)H(u).                                    (16)

Every required cancellation occurs. Finally the globally regular
functions on `X_*`

    Theta1=[kc/(k+1)]u^(-k-1)-u p'(u)v,
    Theta2=p(u)v+[c/(k+1)]u^(-k-1)                      (17)

satisfy the two exact primitive identities. In fact
`Theta1=xy-[c/(k+1)]x^(k+1)` is polynomial even in these two birational
coordinates. All exact-form periods vanish. The residue of `x dy` at the
retained endpoint also vanishes: `Q dP` is regular there and (17) is
meromorphic on the normalized branch.

This family proves that the cancellation tower plus these endpoint and
exactness conditions is COMPATIBLE. It does not satisfy every SG global
condition: it is a localized source, its actual nonproper set has line
components, and it is not a polynomial-plane Keller pair. It cannot be
used to refute JC2 or a theorem retaining those stronger assumptions.

## 6. What has closed, and the precise remaining gap

- Review 154's boundary-image premise now has a complete author proof
  (Theorem 1), with an endpoint corollary using its recorded inputs.
- The generic cancellation calculation is complete: (8), (9), (10).
- The polynomial-shear-rectifiable class and `e=m=1` are excluded by a
  genuinely polynomial-source argument (Theorem 4).
- The all-order local-to-global shortcut is refuted by (13)--(17).

The remaining task is NOT to recheck the first cancellation row or search
for a logarithmic term already ruled out by (9). It is to restrict the
essential jets (12) using the ACTUAL global polynomial ring and the
common-source boundary/retained record, including special-point and
chart-gluing data. This note supplies no theorem forcing (11) for every
Keller source and no theorem eliminating all essential jets.

Use the existing endpoint worker for fresh review of Theorems 1--4 and
(13)--(17). Preserve review154 rather than relabel it retroactively. The
normal form is generic; review of its possible extension to the forced
special endpoint must retain singularities, vanishing leading units,
residual ramification, and exceptional chains.

## 7. Execution and integration scope

Run `python3 check_boundary_cancellation.py` from this directory. It checks
(4), (6), normal-form volumes and primitive identities, the corrected
`P_c,Q_c` Jacobian sign, and a finite grid of (13)--(17). Parameter-uniform
claims are established by the proofs, not by this finite grid.

The mathematical author ran the standalone exact checker in the conversation
container. This is not a fresh Luna review. The repository-wide gate, its
transitive frozen evidence and the entire proof-map build were NOT run in a
full checkout by this author. Candidate nodes in `graph-additions.yaml` are
an integration handoff, not automatic entries in the canonical proof graph.
