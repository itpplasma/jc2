# One missing prime: a polynomial trace and Euler countercontrol

21 September 2026. Astra author packet; independent review required.
Mathematical base: `51b82ecfd4c577a14b622ad4ccfa2c08cd68f9e0`.

## 1. Target, result, and separating premise

The assigned OPEN implication is the following. For an actual polynomial
Keller map with exactly one missing height-one prime of residue degree one
and normal index `a`, prove that `Tr(x^a)` and `Tr(y^a)` are regular at its
image. The reviewed CA two-trace endpoint then gives finiteness and all four
inverse identities. This packet does **not** prove that implication.

It falsifies a possible intermediate bridge using the whole polynomial
plane, rather than the localized rational control in CA/02. For every
integer `a>=2`, the same explicit polynomial map has all of the following:

- the whole source `X=A2`, an actual finite smooth normalization `Y`, one
  missing affine line `M`, residue degree one, and normal index `a`;
- the source volume extends to `Y` with divisor `(a-1)M` and has a global
  regular primitive; `Cl(Y)=Z[M]`;
- every retained point above the complete nonproper curve is etale, and the
  numerical Keller Euler identity `mu-1=e=a` holds;
- nevertheless the **total field trace** is `Tr(x^a)=-a/U`.

The source pair is NOT Keller. Its interior critical curve and critical
value curve are both `C*`; their Euler contribution is zero. This is the
exact omitted hypothesis. No actual Keller source, cover of the complement
of its complete nonproper divisor, or JC2 counterexample is claimed.

The underlying surface/map is the already reviewed specialization `m=d+1`
of `research/source-cross-direction-20260909.md`. It is reused and credited.
The new calculations here are its prescribed traces, complete critical
image and Euler invisibility, infinity balance, and the exact target-moment
functional with its first detecting degree. This is a new use of an existing
control, not a new family or a newly excluded Keller class.

## 2. The literal source, finite normalization, and all divisors

Put

    B=C[x,y],  P=y,  Q=x^(a+1)y+x,
    R=C[U,V] -> B,  U |-> P, V |-> Q.

The generic extension `L=C(x,y)` over `K=C(U,V)` has degree `mu=a+1`:
over `C(U)`, `V=U x^(a+1)+x` is a polynomial map of degree `a+1`.
Equivalently its generic polynomial `U T^(a+1)+T-V` is irreducible.

Its full finite normalization is the surface

    Y={U T^(a+1)+T S^a-V S^(a+1)=0}
          inside A2_(U,V) times P1_[T:S].                 (2.1)

The `S!=0` chart is exactly `X=A2_(x,y)`, with `x=T/S` and `y=U`.
The `T!=0` chart is `A2_(u,v)`, with

    u=S/T, v=V, x=u^(-1), y=-u^a+u^(a+1)v.              (2.2)

These charts cover `Y`, prove smoothness and integrality, and identify
`M=Y\X={u=0}` with the entire `A1_v`. The binary form in (2.1) never
vanishes identically in any target fibre because the coefficient of
`T S^a` is one. Projection is therefore projective with finite fibres,
hence finite. Thus `Y` is affine. Its smoothness, finiteness, and common
function field prove that it is the integral normalization of `R` in `L`.
It is finite flat (or use the degree-`a+1` hypersurface sequence on `P1`).

The complete nonproper curve of the restriction to `X` is `C={U=0}`.
Outside `C` the whole finite source lies in `X`. At every point `(0,v0)`
the path `u->0, v=v0` in (2.2) gives `x->infinity` with that target limit.
The missing restriction is `M -> C, v |-> V=v`, so its residue degree is
one. The normal equation is `U=u^a(-1+uv)`, giving index `a`. The retained
fibre over `(0,V)` is the unique point `(x,y)=(V,0)`. Thus the missing
degree is `e=a`, including the index-one retained factor in the total
degree `a+1`.

The Jacobian on the original plane is

    J_(x,y)(P,Q)=-[1+(a+1)x^a y].                         (2.3)

It equals `-1` at EVERY retained point above `C`. Its only source critical
divisor is

    Z={1+(a+1)x^a y=0} ~= C*,
    x |-> (x,-1/((a+1)x^a)).                              (2.4)

Its image is the disjoint curve

    Bcrit={(a+1)^(a+1) U V^a+a^a=0} ~= C*.               (2.5)

Indeed on `Z`, `V=a x/(a+1)`; this also supplies the inverse parameter.
The critical polynomial has a simple zero on `Z`. In the univariate
equation, the critical root is nonzero and the second derivative
`a(a+1)U x^(a-1)` is nonzero. Hence the critical branching is simple at
every point of `Bcrit`; there is no missing finite exceptional point.

The full branch divisor of the finite normalization is `C union Bcrit`.
The restriction of `F` over `A2\C` is NOT an etale cover. In particular its
monodromy may not be presented as an action of `pi1(A2\C)` by silently
discarding `Bcrit`.

## 3. Exact volume and why the Euler ledger does not detect Z

The original volume and a polynomial primitive transform as

    omega=dx wedge dy=-u^(a-1) du wedge dv,
    lambda=-y dx=(u^(a-1)v-u^(a-2)) du,
    d lambda=omega.                                      (3.1)

Both forms are regular on all of `Y` for `a>=2`. The entire divisor of
`omega` is `(a-1)M`, exactly the boundary ramification coefficient.
The class-group localization sequence gives `Cl(Y)=Z[M]`: restricting to
the factorial open `X` proves generation, and a principal relation supported
on `M` would restrict to a unit on `A2`, hence to a constant. This proves
independence. Smoothness gives `Pic(Y)=Cl(Y)` and `[K_Y]=(a-1)[M]`.

This canonical CLASS also agrees with the full ramification class.
The extra divisor `Z` is principal on `Y`: its equation in the second
chart is `-a+(a+1)uv`, a unit on `M`. Thus the actual pullback of target
volume has divisor `(a-1)M+Z`, although its divisor class is `(a-1)[M]`.
One must not replace equality of divisor classes by equality of divisors.

Euler characteristic here means compactly supported topological Euler
characteristic, which agrees with the usual value on these complex
algebraic varieties. We have `chi(C)=1`, `chi(Bcrit)=0`, and

    chi(A2\(C union Bcrit))=0.

Over this last open the original polynomial map is finite etale of degree
`a+1`. Over `C` there is one retained point per target point. Over `Bcrit`
there are `a` distinct source points per target point: one simple double
root and `a-1` simple roots, with this pattern constant everywhere. These
restrictions are locally trivial finite-sheet maps of their strata, so

    chi(X)=(a+1)*0 + 1*1 + a*0 = 1.                     (3.2)

If one records only `C`, the familiar numerical row `mu-1=e=a` still
holds. It does not certify its Keller-cover premise. The extra stratum is
invisible because it has Euler characteristic zero, not because it is absent.

## 4. Full trace, retained factor, and target infinity

The monic generic equation for multiplication by `x` is

    f(T)=T^(a+1)+T/U-V/U.                                (4.1)

Newton identities, or the exact norm identity

    Norm_(L/K)(1-zx)=1+z^a/U-V z^(a+1)/U,                (4.2)

give

    Tr(x^j)=0                    for 1<=j<a,
    Tr(x^a)=-a/U,
    Tr(x^(a+1))=(a+1)V/U,
    Tr(y^a)=(a+1)U^a.                                   (4.3)

Equation (4.2) follows by multiplying (4.1) evaluated at `1/z` by
`z^(a+1)`; comparing `log Norm(1-zx)=-sum_j Tr(x^j)z^j/j` proves (4.3).
This is the total trace of the degree-`a+1` field. Near `C` it includes the
regular retained factor as well as the unique polar degree-`a` factor.
Discarding the retained factor would not justify the exact lower moments.

The legal source shear `x'=x, y'=y+x^N` leaves this finite normalization
and its missing-prime data unchanged. At `M` its second coordinate has
order `-N`. The reviewed strict-dominant-pole theorem gives

    ord_C Tr((y')^a)=-N,
    (U^N Tr((y')^a))|C=a(-1)^N,                          (4.4)

since `U^N (y')^a` has residue `(-1)^N` in the missing factor and zero
in retained factors. Thus the full polynomial control retains the source
shear warning; the boundary data do not bound coordinate trace pole orders.

The product formula produces no contradiction. Restrict (4.3) to a generic
affine target line `U=s, V=bs+c`. On its projective completion,

    div(-a/s)=[infinity]-[0],
    Res_0(-a ds/s)=-a,  Res_infinity(-a ds/s)=a.          (4.5)

Both are the actual infinity contributions. On the target projective plane
the rational function has divisor `L_infinity-Cbar`; their intersection
must still be retained when resolving the associated rational map.
Global rationality and a product formula do not eliminate the finite pole.

## 5. A target-weighted residue detects the exact lost premise

There is a stronger necessary condition for an ACTUAL Keller source which
the control fails. This condition is reused from the existing UNION-CORE
residue packet; the all-index evaluation below is the new calculation.
If `dP wedge dQ=kappa omega`, then for each target
polynomial `G(U,V)` choose a polynomial `H` with `H_U=G/kappa`. The form

    H(P,Q) dQ

is a global regular primitive of `G(P,Q) omega` on the finite normalization.
This uses the SAME pair and the literal constant Jacobian, not merely the
existence of some regular primitive of `omega`.

For the control define `Lambda_a(G)` to be the residue at generic `M` of
a polynomial primitive of `G(P,Q) dx wedge dy` on `X`. This is independent
of the primitive: two such polynomial primitives differ by `dh` for a
polynomial `h`, and a rational exact differential has zero transverse
residue. The top form extends regularly to `Y`, so its primitive's residue
is locally constant along the smooth connected `M`. We compute it in the
specified `(u,v)` chart, holding `v` fixed.

For every `i,j>=0` the exact formula is

    Lambda_a(U^i V^j) =
      (-1)^(i+1) i! j!/(i+j+1)!  if j=a(i+1)-1,
      0                         otherwise.              (5.1)

Proof: a polynomial primitive on `X` is

    alpha=-sum_(l=0)^j binom(j,l)
                x^(a*l+j) y^(i+l+1)/(i+l+1) dx.

Its `du` coefficient on the second chart is

    u^(a(i+1)-j-2) A_(i,j)(uv),
    A_(i,j)(z)=sum_(l=0)^j binom(j,l)(z-1)^(i+l+1)/(i+l+1).

Differentiating the polynomial gives `A'_(i,j)(z)=(z-1)^i z^j`.
Consequently its only possible nonconstant exponents are `j+1,...,i+j+1`,
whereas its constant term is the elementary beta integral

    A_(i,j)(0)=integral_0^(-1) t^i(1+t)^j dt
              =(-1)^(i+1) i! j!/(i+j+1)!.

For a residue the exponent selected from `A` is `j+1-a(i+1)`, always
strictly below `j+1`. It therefore contributes exactly when it is zero,
giving (5.1). This proves all indices and all `a>=2`, not a cutoff test.

In particular ALL target moments of total degree at most `a-2` vanish,
but

    Lambda_a(V^(a-1))=-1/a !=0.                          (5.2)

This precisely rejects the simultaneous Keller-pair premise. The first
detecting degree is unbounded over this family. A finite unproved moment
cutoff cannot replace the all-degree condition. We do not infer that every
finite residue-one normalizer has such a nonzero moment; the repository's
other all-moment controls and their different ramification data remain.

## 6. What survives, and what remains open

The CA Artin/dominant-pole theorem and its conditional two-trace endpoint
are unchanged. Its saturated finite multibranch codifferent tests remain
saturated; none is invoked here. Higher residue degrees and competing polar
factors remain outside the one-prime endpoint, with their old controls.

The falsified bridge is: whole-plane polynomiality plus the one-prime finite
normalization, canonical class, regular exact source volume, retained
regularity above the nonproper curve, scalar Euler row, and a product formula
force the two trace regularities. All those hypotheses hold here; (4.3)
does not. The necessary missing information is the global absence of the
interior critical divisor. The weighted witness (5.2) uses information
discarded by the unweighted volume and Euler tests.

This control has `mu=a+1` and a smooth nonproper line. It does not satisfy
the separate R1 one-cusp equality `mu=2a` or that packet's cusp profile.
It therefore refutes no implication retaining those additional hypotheses.

The ACTUAL Keller implication is still OPEN. A next proof must either use
the global polynomial lifted derivations/full reduced-pullback condition,
or prove a nonzero target-weighted residue under a source-derived hypothesis
that excludes known invisible controls. No such universal producer is
asserted here. This packet supplies a required hostile test for that next
proof, and a precise moment which rejects this particular non-Keller model.
