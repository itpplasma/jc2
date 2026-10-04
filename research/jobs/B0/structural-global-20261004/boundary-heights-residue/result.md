# Boundary heights, conductor residues, and the actual secant action

2026-10-04. AUTHOR DERIVATIONS; independent mathematical review NOT RUN.
Read base: `414e32f6d020d08594e2be64618d6c9ee7148840`.
Consumer: `B0_NEW_GLOBAL_INPUT`. The unrestricted JC2 target remains OPEN.
This packet is not a second acceptance registry and accepts no terminal gate.

## 0. Result and scope

The requested height calculation can be made without a section or a degree-one
boundary point. Its corrected intersection matrix is positive semidefinite, but
its rank is precisely the existing boundary/Picard rank. Neither a uniform
height budget nor an additional rank exclusion follows from that calculation.
We therefore execute the requested residue fallback rather than extend a
Shioda--Tate-only calculation indefinitely.

The residue fallback has a concrete outcome: a polynomial-plane, quasi-finite
control with unramified nodal normalization, smooth reduced conductor, the full
hypersurface Jacobian ideal equal to the conductor, collisions on every fibre
of the chosen source coordinate, and an exact anti-invariant residue. Its
complete infinity divisor balances. Its source Jacobian is exactly one on the
conductor but has a critical divisor elsewhere. Thus these conductor properties,
even together, are not a new exclusion of gluing.

There is a further precise distinction: an arbitrary exact secant primitive
exists on this control, but the primitive determined by the SAME polynomial
pair through `P dQ` fails the Keller secant law. Section 5 computes that failure
rather than replacing the actual action by an abstract exact differential.

These are scoped calculations and a countercontrol, not a proof that all
height methods fail, not a Keller counterexample, and not a proof of JC2.
No novelty is claimed for Shioda's pairing, dualizing-sheaf descent, adjunction,
or the existing exact-chord method.

## 1. The actual boundary height matrix

### 1.1 Objects and degree normalization

Use `docs/generic-fiber-mordell-weil.md`: `k=C(P)`, `C` the smooth proper
generic fibre, and `J=Jac(C)`. Write the closed boundary points of the affine
source fibre as `Z_0,...,Z_(m-1)`, with `m=N+n_inf` and `d_a=deg_k Z_a`.
Here `n_inf` counts the CLOSED Q-pole points, not geometric points and not all
points missing from the original affine fibre. The missing finite-Q points
are the `N` points `E_j`, of degrees `f_j delta_i`.

Choose a Q-pole point `Z_0` of degree `b>0`. Do not assume `b=1`. On a smooth
rational projective model `pi:W->P1` retaining the original affine plane, let
`B` be its horizontal closure, and set

    D_a = b*closure(Z_a) - d_a*B,
    xi_a = [b*Z_a-d_a*Z_0] in J(k),                 (1.1)

for `a!=0`. These are integral degree-zero divisors. They span `J(k) tensor Q`:
for any rational degree-zero combination `sum c_a Z_a`, its expression in
these generators is `sum_(a!=0) (c_a/b)(b Z_a-d_a Z_0)`.
No claim of an integral basis or a rational point on C is needed.

### 1.2 Every vertical correction, including infinity

Let `F` denote a fibre class. At each reducible fibre v, including v=infinity,
omit one irreducible component and let `A_v` be the intersection matrix of
the remaining components `Gamma_(v,r)`. It is negative definite. Retain fibre
multiplicities; they are needed when recovering orthogonality to the omitted
component. Define column vectors

    z_(v,a) = (D_a . Gamma_(v,r))_r,
    Phi_v(D_a) = -sum_r (A_v^(-1) z_(v,a))_r Gamma_(v,r).

Since `D_a.F=0`, the corrected divisor is orthogonal to every component,
including the omitted one. There are only finitely many nonzero corrections.
Irreducible fibres need no independent vertical block. Further blowups needed
to compute intersections are allowed, but their exceptional components must
also be corrected.

Use the geometric bilinear height convention given by negative corrected
intersection (a fixed conventional factor relates this to conventions that
name the associated quadratic function the canonical height). Then

    H_ab = - D_a.D_b
           + sum_v z_(v,a)^T A_v^(-1) z_(v,b).     (1.2)

Proof. With `Dhat_a=D_a+sum Phi_v(D_a)`, the two cross terms contribute
`-2 z_a^T A_v^(-1) z_b` and the vertical-vertical term contributes
`+z_a^T A_v^(-1) z_b` to `Dhat_a.Dhat_b`. Negating gives (1.2).
Different fibres have zero mutual intersection. QED.

**The sign matters:** the displayed PLUS multiplies a negative-definite
inverse. Fibre corrections subtract positive-semidefinite energy from the
naive matrix `-D_a.D_b`; they are not extra positive contributions.

### 1.3 Positivity, kernel, and independence of representatives

Subtract a rational multiple of F from each Dhat to make it orthogonal also
to B. This does not change its intersections with another Dhat. The subspace
spanned by B and vertical divisors is nondegenerate with one positive direction:
`span(B,F)` has determinant `-b^2<0`, and the remaining fibre blocks are
negative definite after eliminating their B-intersections by multiples of F.
The Hodge index theorem makes its orthogonal complement negative definite.
Consequently H is positive semidefinite.

Its rational kernel is exactly the torsion relation space of the xi_a.
Indeed, a vector of height zero has corrected class zero in `NS(W) tensor Q`.
For a rational smooth projective surface, `Pic(W) tensor Q=NS(W) tensor Q`,
so restriction to the generic fibre is torsion. Conversely, a torsion class
on C is represented on W, after subtracting a rational principal divisor,
by a vertical divisor, and its corrected projection is zero.

Adding a vertical divisor to a representative, changing the omitted component,
or blowing up the regular model therefore gives the same pairing. In the last
case one can compare with total transforms: the strict-transform discrepancy
is vertical and disappears under correction. This is the intersection
construction of the geometric Mordell--Weil pairing, not a new positivity
axiom for a combinatorial graph.

There is no constant-trace ambiguity here. The repository's localization
sequence makes `J(k)` finitely generated, using `Br(C(P))=0`. The image of the
complex points of a nonzero constant trace would be a nonzero divisible group,
which cannot be a subgroup of this finitely generated group. In characteristic
zero the trace map has finite kernel on a nonzero trace, so the trace is zero.

### 1.4 What positivity does and does not prove

The degree-zero boundary divisor space has dimension `m-1`. Its kernel in
`J(k) tensor Q` is generated by divisors of units of the original affine
fibre, of rank `nu_P`. Hence (1.2) has exactly

    rank H = N+n_inf-nu_P-1.                       (1.3)

After the repository's irreducible-fibre target reduction, `nu_P=0`, and the
matrix on (1.1) is positive definite. In particular the nonzero missing-boundary
classes already have positive height. This is not a new bound on their number.
All genus/infinity data must be recomputed after that target reduction; the
old genus-one cap is not the reduced setup's current obstruction.

For a fixed model, clearing denominators in H gives some integer q for which
every integral combination of strictly positive height has height at least
`1/q`. This q depends on the actual intersection data. The calculation supplies
neither a source-independent lower bound nor an upper bound on the sum of the
heights. We do not infer that such bounds are impossible by other methods.

Even a new inequality `rank J(k)<=B_0` would imply only

    N <= B_0-n_inf+nu_P+1.                         (1.4)

To conclude N=0 one needs a sufficiently strong numerical bound, or another
argument excluding the remaining positive N. Merely removing an explicit
additive N from a rank bound does not establish that final implication.

### 1.5 Inserting the actual Q-ramification divisor

On the generic curve, the repository's ramification calculation gives

    div_C(dQ) = sum_j (e_j-1) E_j
                 - sum_(b at Q-infinity) (e_b+1) b.             (1.5)

There are no other zeros on the affine source because the full Keller
identity trivializes the relative differential module by dQ. The degree of
(1.5) is `2g-2`. Let

    theta = [b*K_C-(2g-2)*Z_0] in J(k).

Taking the same linear combination of (1.1) yields

    theta = sum_j (e_j-1) xi_j - sum_b (e_b+1) xi_b.              (1.6)

Pairing (1.6) with every xi is legitimate, but yields only its image under
H. It does not assert that individual cross terms are nonnegative, and the
height of theta has not been bounded independently here. A positive-definite
matrix is perfectly compatible with a prescribed nonzero canonical vector.
This is the precise stopping point of the height calculation, not N=0.

## 2. Why the conductor residue is automatically anti-invariant

Let `S=C[t,s]`, let `B=C[t,P,Q]` be a hypersurface, and assume S is its finite
birational normalization. Let `H(T,U,V)` be an irreducible defining equation.
Write `j=P_t Q_s-P_s Q_t`, assumed not identically zero in this section.
The two rings B and S are Gorenstein. Finite duality identifies

    Hom_B(S,omega_B) = omega_S,
    Hom_B(S,B) = (B:S).

Take the hypersurface dualizing generator
`eta=dP wedge dQ/H_T = j*(dt wedge ds)/H_T` in the common function field.
Since `omega_S=S*(dt wedge ds)`, the conductor is principal, say `delta*S`,
and equality of these rank-one S-lattices gives

    H_T(t,P,Q) = c*delta*j,  c in C*.               (2.1)

The factor is constant because the only units of S are constants. This also
explains exactly where the Keller identity is used in `delta~H_T`.
In general it is false to erase the factor j.

Suppose additionally that the conductor is reduced and the codimension-one
singularities are ordinary double identifications, as in the source-coordinate
nodalization packet. Up to a nonzero constant, eta pulls back to

    omega = dt wedge ds / delta.

Let D be the reduced conductor curve in the source, and let tau be the branch
exchange on its normalization. On the dense double locus, the dualizing form
on a node has opposite residues on its two branches. In local transverse
coordinates the model is `uv=0`: the two forms are `du/u wedge dw` and
`-dv/v wedge dw`. Their residues are `dw` and `-dw`. Thus, as rational
differentials on the normalized conductor,

    tau^* alpha = -alpha,
    alpha = Res_D(omega).                          (2.2)

The branch exchange extends to the proper normalized components and the
rational identity extends with it. This does NOT mean alpha is holomorphic
at every exceptional finite point of D. Singularities of D and multiple
identifications can contribute poles after normalization.

At smooth points, with the convention `omega=(d delta/delta) wedge alpha`,

    alpha = ds/delta_t = -dt/delta_s                (2.3)

where the respective denominator is nonzero. Anti-invariance is ordinary
dualizing descent. Its existence alone is not an additional Keller constraint.

## 3. Complete residue divisor, including infinity

Let m be the total degree of the squarefree polynomial delta, let Dbar be its
projective closure in `P2_[T:S:Z]`, and let `n:Dtilde->Dbar` be normalization.
Write `c_D` for the effective conductor divisor of THIS projective curve
normalization. It is different from the surface conductor polynomial delta.
For reducible Dbar it includes intersections with the other components, as
well as self-singularities, at finite points and at infinity.

There is an equality of actual rational differential divisors

    div_(Dtilde)(alpha) = (m-3)*n^* L_inf - c_D.    (3.1)

Proof. The rational ambient form `dt wedge ds/delta` has divisor
`-Dbar+(m-3)L_inf` on P2. Adjunction makes its residue a rational section
of the invertible dualizing sheaf of the plane curve. Finite normalization
duality gives `omega_Dtilde=n^*omega_Dbar(-c_D)`. This proves (3.1) with
the specified residue, not just equality of divisor classes. QED.

For a component of degree m_i and normalized genus g_i this gives
`2g_i-2=(m-3)m_i-deg(c_D|_i)`. It is adjunction, not a positive surplus.
Neither finite poles nor the infinity contribution may be discarded.

## 4. An explicit polynomial-plane control surviving the residue test

### 4.1 The map and the exact normalization

Set

    P=t+s^2,
    delta=s^2*P-1=s^4+t*s^2-1,
    Q=s*delta/2.                                   (4.1)

The actual map F=(P,Q) is quasi-finite: for a target point `(a,b)`, its source
points satisfy `a*s^3-s-2b=0`, followed by `t=a-s^2`. This is never the zero
polynomial, and has degree three generically. In particular this is not an
abstract relation placed on an unrelated surface.

Put `u=s^2`, `T0=C[t,u]`. Since `P=t+u` and `delta=u(t+u)-1` belong to T0,

    S=T0 direct-sum s*T0,
    B=C[t,P,Q]=T0 direct-sum s*delta*T0.            (4.2)

S is finite over B, and their fraction fields agree because `s=2Q/delta`.
Thus S is the normalization. An element `a+s*b` belongs to B exactly when
delta divides b in T0; multiplying it by s belongs to B exactly when delta
divides a. Testing multiplication by 1 and s suffices since they generate S
as a B-module. Therefore

    (B:S)=delta*S.                                 (4.3)

D is smooth and isomorphic to C*: its equation forces s nonzero and gives

    t=s^(-2)-s^2.                                  (4.4)

In particular the conductor is irreducible and reduced. The normalization
map is unramified everywhere, since P_s=2s and

    -2 Q_s+s(5s^3+3ts)=1.

These derivatives generate the unit ideal and kill the relative differential
module over B.

### 4.2 Actual double identifications on every t-fibre

Equality of t and P forces `s'=s` or `s'=-s`. Off the diagonal, s is nonzero,
and equality of Q is exactly delta=0. Thus the full off-diagonal equalizer
is the graph of `tau(t,s)=(t,-s)` on D. There are no affine fixed points and
no triple fibres. Over D, `u=s^2` is a unit. Etale-locally choose its square
root; the two branches are `V=+sqrt(u)*delta/2` and
`V=-sqrt(u)*delta/2`. Because `delta=uU-1`, its derivative in U in coordinates
(u,U) is the nonzero u. The branches are transverse. Every nonnormal point
is an ordinary double point times a smooth parameter.

For every `t=c`, the quartic `s^4+c*s^2-1` has a nonzero complex root, which
provides the collision s and -s. This proves coverage of EVERY fibre of the
chosen source coordinate t. It does not assert coverage of all affine lines
in all directions.

### 4.3 Even the full hypersurface Jacobian ideal is the conductor

An irreducible relation is

    H(T,U,V)=V^2-(U-T)*((U-T)U-1)^2/4.             (4.5)

It is irreducible since u is not a square in C(t,u). It vanishes on (t,P,Q)
and defines the dimension-two domain B. Direct differentiation gives

    j=(3s^2*P-1)/2 = 1+(3/2)delta,
    H_T(t,P,Q)=delta*j/2,
    H_U(t,P,Q)=-delta*Q_s/2,
    H_V(t,P,Q)=s*delta.                            (4.6)

Let `a=-5-15tu-9t^2`, `b=3+9tu+9t^2`, both in T0. Then
`a*j+b*Q_s=1`, so `delta=2a H_T-2b H_U` in B. Together with
`s delta=H_V`, and (4.2), this proves

    (H_T,H_U,H_V)B=(B:S)=delta*S.                  (4.7)

Nevertheless H_T alone has the EXTRA factor j. On D, j=1. The actual
critical divisor `j=0`, equivalently `delta=-2/3`, is nonempty and disjoint
from D. Hence F is NOT Keller. This is the exact failed hypothesis, not a
counterexample to JC2. The identity (4.7) does not remove that critical divisor.

### 4.4 Exact anti-invariant residue and all infinity corrections

By (2.3) and delta_t=s^2, the residue is

    alpha=ds/s^2=d(-1/s),  tau^*alpha=-alpha.       (4.8)

It has no affine zeros or poles on D=C*. The projective normalization is P1
with parameter s=w/z and map

    [w:z] -> [T:S:Z]=[z^4-w^4 : w^3*z : w^2*z^2]. (4.9)

The coordinates have no common zero. They satisfy
`S^4+T*S^2*Z-Z^4=0`, and recover the affine parametrization (4.4).
Both omitted points s=0 and s=infinity map to `[1:0:0]`, and

    n^* L_inf = 2[0]+2[infinity].                 (4.10)

In local coordinates `X=S/T`, `Z=Z/T`, the branch at 0 has parametrization
`X=s^3/(1-s^4)`, `Z=s^2/(1-s^4)`. It is an ordinary (2,3) cusp, whose
self-conductor exponent is 2. At infinity, r=1/s gives
`X=-r/(1-r^4)`, `Z=-r^2/(1-r^4)`, a smooth branch. Their tangent lines are
distinct, so their intersection multiplicity is 2. The conductor exponent
on each normalized branch adds its intersections with the other branch.
Consequently

    c_D=4[0]+2[infinity].                         (4.11)

Now m=4, so the COMPLETE formula (3.1) is

    (4-3)(2[0]+2[infinity])-(4[0]+2[infinity])
       = -2[0] = div(ds/s^2).                     (4.12)

At infinity `ds/s^2=-dr`, with neither zero nor pole. Nothing is hidden in an
uncomputed boundary term. The residue, involution, and complete divisor all
coexist with nontrivial reduced double gluing.

## 5. Do not replace the actual secant action by any exact primitive

There is even an anti-invariant unit `ell=2s` on the control, with

    ell*dt = d(4/s-(4/3)s^3).                      (5.1)

Thus adding the existence of an exact secant primitive to the weakened
residue hypotheses still does not exclude this control. However the actual
polynomial pair determines more than existence of such a primitive.

For arbitrary polynomial P,Q, choose polynomial antiderivatives in s

    A_s=P*Q_s,  K_s=j=P_t Q_s-P_s Q_t.

For an ordered same-t, same-image pair `(s_1,s_2)`, define

    a=A(t,s_2)-A(t,s_1).

The following identity holds as a differential on the actual pair curve:

    da = (K(t,s_2)-K(t,s_1))*dt.                  (5.2)

Proof. Differentiation in s shows
`A_t-P Q_t=K+h(t)`. Therefore
`dA=P dQ+(K+h(t))dt` on the full source. Subtract at the two paired points.
Their P-values agree, their Q-values and Q-differentials agree on the pair
scheme, and h(t) cancels. This proves (5.2) even at critical points of the
map of the pair curve to the t-line; division by dt was not used. QED.

For a Keller pair, j=kappa and one can take K=kappa*s. Hence

    da=kappa*(s_2-s_1)*dt.                         (5.3)

The expression a is fixed by the same P,Q up to changes cancelling between
the two endpoints. It cannot be replaced by an unrelated primitive merely
because that primitive has the differential displayed in (5.3).

For control (4.1), orient the pair as `s_1=-s`, `s_2=s`. Substituting (4.4)
into the polynomial antiderivative calculation gives

    a = 4*s^3*(3*s^4+7)/105,
    K(t,s)-K(t,-s) = -(2/5)*s^5.                  (5.4)

Thus its failure of the kappa=1 law is the explicit NONZERO differential

    da-2s*dt = -(2/5)*s*(s^4+5)*dt.              (5.5)

Its arbitrary primitive (5.1) is exact, and j is exactly one at BOTH endpoints,
but the actual action samples the Jacobian along the polynomial secant and
remembers values away from those endpoints. This is the concrete map-coupled
information lost by the residue-only object.

This distinguishes this control. It does not prove that every nonempty
collision curve contradicts (5.3); exact-chord identities already belong to
the repository's lemma library. No new action-based exclusion is asserted.

## 6. Proof consequences and stop conditions

- The height formula and its positivity are constructed, with the correct
  degree normalization and every vertical correction. A new numerical upper
  budget remains unproved. Positivity alone reproduces (1.3).
- Pure residue anti-invariance and its complete divisor are duality/adjunction
  identities. The explicit control refutes their use as an exclusion under
  the weakened hypotheses actually listed in section 4.
- The control ALSO satisfies the full hypersurface Jacobian-ideal/conductor
  equality, but does NOT satisfy `H_T~delta`: its extra factor is the retained
  source Jacobian. It is not admissible as a counterexample to a theorem that
  uses the full Keller identity or an additional actual-boundary constraint.
- A genuine further attempt must retain the actual height/ramification coupling
  or the actual P dQ action and all its infinity data. Merely finding any exact
  primitive, recomputing (2.1), or stating that the conductor must be a unit
  does not meet the reopening condition. No fresh sector ladder is authorized.

The exact mathematical gap is still a NEW restriction on actual Keller data
strong enough to force N=0 (or a direct inverse). We have not proved that
restriction. Neither these tests nor an independent review of their identities
would constitute such a restriction.

## 7. Provenance and reproducibility

Repository inputs at the read base:

- `docs/generic-fiber-mordell-weil.md`, sections 1--6: boundary generators,
  unit relations, exact rank and ramification identities; author proof status
  is preserved, not silently upgraded here.
- `docs/irreducible-fiber-genus.md`: the target-coordinate/irreducible-fibre
  reduction and the already known low-genus exclusions.
- `research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/source-coordinate-nodalization-20260927/result.md`:
  actual finite nodal normalization and squarefree conductor; author status.
- `research/jobs/B0/failure-synthesis-20261003/result.md` and
  `docs/research-reset-20261004.md`: controls must have separate hypothesis
  tables; a same-map comparison is distinct from a surface identity.

Primary literature checked:

- T. Shioda, *Mordell--Weil lattices for higher genus fibration over a curve*,
  in *New Trends in Algebraic Geometry* (1999), DOI
  `10.1017/CBO9780511721540.015`. Publisher abstract/summary inspected for the
  intersection-height/NS framework, not a complete reconstruction of the
  chapter. Sections 1.1--1.3 above supply the needed rational-divisor argument.
- J. Kollar, *Duality and Normalization, Variations on a Theme of Serre and
  Reid*, arXiv:1811.00042v2, https://arxiv.org/pdf/1811.00042 . Read the
  finite-duality/conductor sections and Proposition 57 / construction 58;
  printed pp.16--17 inspected as images. These supply the standard residue
  and trace framework; the local sign and the explicit control are calculated
  above. No unquoted global JC2 consequence is attributed to that paper.

Run `python3 verify.py --output verification.json` in this directory.
The checks use exact rational arithmetic in SymPy. The lattice is a synthetic
linear-algebra control, NOT a claimed Keller surface. Projective branch
parametrizations and identities are checked; the general Hodge index and
finite-duality inputs remain mathematical arguments, not machine proofs.
Independent mathematical review and full repository CI have NOT run.
