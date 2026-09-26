# Joint period and arbitrary-jet controls on an actual smooth W16 source

22 September 2026. AUTHOR-PROOF; independent reconstruction required.
Base at the pre-write read: `c09b0bb9736cc539cae319fd15c13e73a51c3f89`.
Only this new research directory is owned by this packet. No live status is
promoted. The unrestricted problem and the exact W16 integrality theorem
remain open.

This is an exact family of **non-Keller controls**, not a counterexample to
the exact W16 theorem. It refutes replacing the exact global Jacobian by
all polynomial period conditions and any fixed number of transverse jets,
even jointly and on the actual source geometry. A finite target
postcomposition adds nondividing composite degrees and a common-power face.
It does not add the exact nonlinear Laurent-unit congruence.

The period discriminator was suggested by the controller. The joint family
below comes from the polynomial composition identity in Section 4. All
calculations are over characteristic zero. The finite arithmetic replay in
`check_exact.py` supports the formulas; the all-parameter proof is below.

## 1. Precise result

For every integer `r>=1`, there are algebraically independent polynomials
`P_r,Q_r in S=C[s,t]` and the actual finite normalization

    R_r=C[P_r,Q_r] subset S,  Y_r=Spec(normalization of R_r in C(s,t))

with the following properties.

1. The same smooth affine surface `V=X union M`, with `X=Spec(S)` and
   `M=A1`, is an open subscheme of `Y_r`. Thus it is a literal selected
   one-prime partial normalization, not an abstract replacement.
2. The fixed chart on `V` is

       s=u^(-1), t=u^3 c-u^2, q=1, n=3, beta(w)=w.

   Both pullbacks are polynomial. The boundary map is finite of degree one
   onto a smooth line, and its generic normal index is `e=2`. Hence
   `n=q+e`, independently of `r`.
3. If `A_r,B_r` are the chart pullbacks, then, coefficientwise in the
   polynomial parameter `c`,

       J_(c,u)(A_r,B_r)/u = 1 modulo u^r.

   The Jacobian is not identically `u`. Its failure occurs on curves in
   the retained source.
4. Define the global source period functional by

       ell(H)=Res_(u=0) theta^*(-(integral_0^t H(s,z) dz) ds)|_(c=0).

   Then `ell(P_r^i Q_r^j)=0` for every `i,j>=0`.
5. The chart variable `u` is not integral over the literal
   `C[A_r,B_r]`.

One may in addition require the ordinary source degrees to be `(2D,3D)`
with composite `D`, and after the legitimate generic linear source
normalization obtain the pure leading coefficients and a common-power
face of the reviewed degree packet. That strengthening preserves all
preceding statements, the selected surface, and its finite normalizer.

The statements about jets and periods hold **simultaneously in one family**.
There is no claim that any member has the exact global Keller identity,
or the exact Jacobian congruence modulo the common face. Those remain
essential differences from the universal integrality problem's hypotheses.

## 2. The fixed source surface and its two charts

Write

    g=s^3 t+s, h=st, j=s^2 t, k=j+1.

Use the affine surface

    V=Spec C[t,h,j,g]/(h^2-tj, tg-h(j+1), hg-j(j+1)).       (2.1)

The opens `j+1!=0` and `j!=0` cover `V`. On the first, the inverse source
coordinate is `s=g/(j+1)` and the ring is
`C[s,t,(1+s^2t)^(-1)]`. On the second, put `u=h/j`; then

    j=ug-1, h=u(ug-1), t=u^2(ug-1),                       (2.2)

and the ring is `C[u,g,(ug-1)^(-1)]`. These formulas verify directly that
`V` is smooth, integral, and affine, with function field `C(s,t)`.

The source plane embeds openly by the four displayed source polynomials.
Its reduced complement is precisely

    M={t=h=0,j=-1},                                      (2.3)

with parameter `g`. On the second open the source part is `u!=0` and
`s=1/u`. The source points not on that open have `j=0`, hence `j+1!=0`,
and are already in the first source chart. Thus no additional boundary
is hidden in (2.3).

The chart `U=V minus {g=h=j=0}` is an affine plane. It has coordinates
`c=g,u`, and (2.2) becomes

    g=c, k=cu, h=u(cu-1), t=u^2(cu-1).                    (2.4)

For an explicit inverse on this open, use `u=h/j` on `j!=0` and
`u=(j+1)/g` on `g!=0`; the two expressions agree by (2.1). The excluded
set is the retained source line `s=0`, not a boundary component.

Equations (2.4) give the stated source transition, and

    ds wedge dt = u dc wedge du.                         (2.5)

This is the same surface and chart used in the reviewed sharp `(8,12)`
control, with no dependence on its old target functions.

## 3. The joint family and its exact global Jacobian

Let `m>=1`, and use one-variable polynomials

    v(k)=k^2(k-1), p(k)=v'(k)=k(3k-2), a=-4/27,
    f_m(z)=z(1-(z/a)^m),
    S_m(k)=(3k+1)/4 * sum_(j=0)^(m-1) (v(k)/a)^j,
    q_m(k)=(k-1)S_m(k).                                 (3.1)

The identity

    v(k)-a=(3k-2)^2(3k+1)/27

gives the polynomial factorization

    p(k)^2 q_m(k)=f_m(v(k)).                             (3.2)

In particular, the rational-looking quotient on the right by `p^2`
really is the polynomial `q_m`; no critical value has been deleted.
Set, on the original plane and on `V`,

    P=g(3k-2)=s p(k), Q=t S_m(k)=s^(-2) q_m(k).          (3.3)

The last expressions are identities in the source fraction field; the
first expressions prove global polynomiality. The chart expressions are

    A=c(3cu-2), B=u^2 q_m(cu).                           (3.4)

At the three relevant values,

    S_m(0)=1/4, S_m(1)=1, S_m(2/3)=3m/4,
    q_m(0)=-1/4, q_m(1)=0, q_m(2/3)=-m/4.               (3.5)

The change `(s,t)->(s,k)` has determinant `s^2`. Differentiating (3.3)
therefore gives an identity of source polynomials,

    J_(s,t)(P,Q)=p q_m'+2p' q_m=f_m'(v(k))
               =1-(m+1)(v(k)/a)^m.                     (3.6)

For the middle equality, differentiate (3.2): its left derivative is
`p(2p'q_m+p q_m')`, whereas its right derivative is `f_m'(v)p`.
Cancellation of the nonzero polynomial `p` is an identity in `C[k]`,
not a localization in the source or target.

By (2.5),

    J_(c,u)(A,B)=u[1-(m+1)(v(cu)/a)^m].                 (3.7)

Since `v(cu)=c^2u^2(cu-1)`, the bracket is `1 modulo u^(2m)` as a
polynomial in `c,u`. It is nonconstant for every `m>=1`.

The boundary is `(A(c,0),B(c,0))=(-2c,0)`, an isomorphism onto the
target line `D={Q=0}`. Equation (3.4), with `q_m(0)=-1/4`, shows that
`ord_M(Q)=2`. Thus the normal index is exactly `e=2`, including at the
generic point, and the coefficient of the normalized Jacobian is the
constant one on the **entire** boundary. The source critical curves of
(3.6) do not meet `M`, because `k=0` there and (3.6) equals one.

## 4. All target polynomial moments vanish

At fixed `s`, put `k=s^2t+1`. The path in the definition of `ell` runs
from `k=1` to `k=0`, because at `c=0` the chart has `t=-s^(-2)`.
For the polynomials (3.3), the source primitive is

    integral_0^t P(s,z)^i Q(s,z)^j dz
      =s^(i-2j-2) integral_1^0 p(k)^i q_m(k)^j dk.       (4.1)

This calculation may be made in the source Laurent ring: its left side
is nevertheless the genuine polynomial primitive in `C[s,t]`. Substituting
`s=u^(-1)` and `ds=-u^(-2)du` into its negative gives

    ell(P^i Q^j)=0                  if i-2j!=1,
    ell(P^(2j+1)Q^j)
       =integral_1^0 p(k)[p(k)^2q_m(k)]^j dk
       =integral_1^0 v'(k) f_m(v(k))^j dk=0.             (4.2)

The last equality uses a polynomial antiderivative of `f_m(z)^j` and
the exact endpoint identity `v(0)=v(1)=0`. These are algebraic endpoint
evaluations over `Q`, not numerical or positivity arguments. Equations
(4.1)--(4.2) prove the claim for every nonnegative pair `i,j` and every `m`.

For comparison, the same functional has `ell(g)=-1/2`. Thus it is not the
zero functional on the source ring, and its vanishing on the target
subalgebra is genuine additional information.

Here is why the moments are a necessary Keller condition. If an actual
Keller pair satisfies `dP wedge dQ=kappa ds wedge dt`, then for
`H=P^iQ^j` the polynomial target form

    P^(i+1) Q^j dQ / (kappa(i+1))

and the source form `-(integral_0^t H(s,z)dz)ds` have the same exterior
derivative. Their difference is a closed polynomial one-form on `A2`,
hence the differential of a polynomial. The target form pulls back
regularly to the chart, and a differential of a rational function has
zero residue. Therefore `ell(H)=0`. The joint controls satisfy this
necessary condition but do not satisfy the Keller premise.

The residue does not depend on the chosen transverse arc through `M`.
Indeed for `H` regular on `V` the rational one-form `alpha` used to define
`ell` has regular differential `H u dc wedge du`. If its chart coefficients
are `alpha=F dc+G du`, this gives
`partial_c Res_u(G)=Res_u(partial_u F)=0`. More explicitly, integrate the
finitely many negative-power terms of `G` other than its `u^(-1)` term.
Subtracting the differential of that Laurent polynomial leaves a polar
part `lambda du/u`, with `lambda` constant in `c`; regularity of `d alpha`
then excludes any other negative-power `dc` term. Along an arbitrary
transverse formal arc, the exact part has zero residue, the regular part
has zero residue, and `du/u` has residue one. This proves invariance under
both transverse arc changes and local parameter changes.

## 5. The actual finite normalizer: no surrogate surface

Let `R=C[P,Q]` for (3.3) and let `A_R` be its integral closure in
`L=C(s,t)`. Equation (3.6) is nonzero, so `P,Q` are algebraically
independent. Equation (3.2) becomes

    f_m(v(k))=P^2Q.                                      (5.1)

It has constant nonzero leading coefficient as a polynomial in `k` of
degree `3(m+1)`. Thus `k` is integral over `R`. Since `O(V)` is normal
and contains `R`, it contains `A_R`; there is an actual morphism
`V -> Spec(A_R)` extending the source fraction-field identity.

We prove directly that this morphism is open, without inferring that the
whole map `V->Spec(R)` is finite. Put `b=3k-2` and `S=S_m(k)`.
The following three principal opens cover `V`:

    D(bS), D(QS), D(Pb).                                 (5.2)

Indeed if `S=0`, (3.5) excludes `k=0,1,2/3`. The relation
`gh=k(k-1)` then forces `g!=0`, while `b!=0`, so `P=gb!=0`.
If `b=0`, then `k=2/3`, `S!=0`, and
`t g^2=k^2(k-1)!=0`; hence `Q=tS!=0`. All remaining points lie
in `D(bS)`.

On `D(bS)`,

    g=P/b, t=Q/S, h^2=t(k-1).

Thus its coordinate ring is integral over `R[k]_(bS)`. On `D(QS)`,
`t=Q/S` is a unit, and

    g^2=k^2(k-1)/t, h^2=t(k-1)

are monic equations; this coordinate ring is integral over `R[k]_(QS)`.
On `D(Pb)`, `g=P/b` is a unit and

    h=k(k-1)/g, t=k^2(k-1)/g^2,

so the coordinate ring is already generated over `R[k]_(Pb)` by these
displayed expressions. Each of these local rings is normal and has
fraction field `L`. It is consequently the corresponding localization
of `A_R`: integrality over the base gives one inclusion, and normality
gives the reverse inclusion for every integral element of `L`.
The localizations identify (5.2) with open subschemes of `Spec(A_R)`.
They agree on overlaps in `L`. This proves the claimed open immersion.

As a separate fibre check, fixing `k` away from `0,1` gives `Gm_g`, with

    P=bg, Q=k^2q_m(k)/g^2.

For `b!=0`, `P` is nonconstant; for `b=0`, (3.5) makes `Q` nonconstant.
At `k=0` the two lines are `M` with `P=-2g` and the line `g=0`
with `Q=-h^2/4`; at `k=1` the two source axes have respectively
`P=s` and `Q=t`. This also proves finite fibres, consistently with the
open-normalization calculation. Extra missing primes in `Spec(A_R)`
are allowed. The selected partial open is exactly `V=X union M`.

Finally `u` cannot be integral over `C[A,B]`. The latter lies in the
image of the normal source ring `C[s,t]`, and `u=1/s` belongs to its
fraction field. Such integrality would place `1/s` in `C[s,t]`.
This is impossible. The argument uses the literal target ring.

## 6. Finite postcomposition: composite gcd and a common face

For an integer `l>=1`, put

    H=P Q^l,  P_new=P+H^2, Q_new=Q+H^3.                 (6.1)

This is a finite polynomial map of targets. Indeed `H` satisfies

    H-(P_new-H^2)(Q_new-H^3)^l=0,                       (6.2)

whose degree in `H` is `2+3l` with leading coefficient `(-1)^l`.
After the constant normalization this is monic; then
`P=P_new-H^2` and `Q=Q_new-H^3` are integral as well. The integral
closure in `L` is unchanged, by transitivity of integrality in both
directions. In particular the same selected `V` is still the actual
partial normalizer.

The target Jacobian of (6.1) is

    1+2P Q^(2l)+3l P^3 Q^(3l-1).                        (6.3)

It is one along `Q=0`, so the boundary remains `(-2c,0)` with normal
index two. Since `Q` has `u` order two, (6.3) is `1 modulo u^(4l)`.
Combining with (3.7) gives

    J_(c,u)(P_new o theta,Q_new o theta)/u
       =1 modulo u^min(2m,4l).                          (6.4)

Every new target polynomial is an old target polynomial, so all moments
still vanish. The source Jacobian is still nonconstant: it is the
product of the nonconstant nonzero polynomial (3.6) and the polynomial
(6.3), and neither can become a unit by multiplication in `C[s,t]`.

The source degrees and leading monomials before (6.1) are

    deg P=7,       P_top=3s^5t^2,
    deg Q=9m-5,    Q_top=constant*s^(6m-4)t^(3m-1).

Hence, with

    D=7+l(9m-5), M0=2+l(3m-1),

the degrees after (6.1) are `(2D,3D)` and the common top root is a
nonzero multiple of

    s^[5+l(6m-4)] t^M0.                                 (6.5)

Choosing `l` a positive multiple of `14` makes `D` composite. For any
requested jet order `r`, choose `2m>=r` and `4l>=r`; there is no bound
on the resulting degrees. These choices also make the gcd of the
initial chart degrees composite, if that extra condition is desired.

For the reviewed degree-normalized source presentation use the linear
coordinates `x=s+t,y=t`. Its determinant is one. The same smooth
surface has the chart

    x=u_new^(-1), y=u_new^3 c_new-u_new^2.                (6.6)

The justification is the same-carrier calculation in the reviewed
sharp `(8,12)` control: `x` has pole order one, and

    x^3t+x=g+3jt+3ht^2+t^4+t

is regular on `V` with boundary value `g`. Equivalently, substituting
(6.6) into `g,h,j,t` in (2.1) gives polynomial functions. Thus
`q=1,n=3,beta=w` remain on the original surface. The source degrees
become full fibre degrees; constant target rescalings make the leading
chart coefficients `u_new^(6D),u_new^(9D)`. Such rescalings merely
replace the constant one in (6.4) by a nonzero constant.

Here `k` is still divisible by `u_new`, so all the specified jets remain
valid. Period vanishing is invariant under this determinant-one source
change: polynomial primitives of the same two-form differ by a closed,
hence exact, polynomial one-form. The residue is also independent of
the transverse arc by Section 4. For completeness the arc `c_new=0`
is, in the old chart,

    u=u_new/(1+u_new^3), c=-2u_new^2-3u_new^5-u_new^8.

It is transverse to the same boundary, so the two period definitions agree.

For weight `wt(u_new)=1,wt(z)=-1`, the Laurent common face has

    eta=1, g_degree=D, a_degree=2, b_degree=3,
    H_face=z^M0(z-u_new^(-1))^(D-M0)                     (6.7)

after monic normalization. It satisfies

    4M0-D=1+l(3m+1)>0.                                  (6.8)

Thus the face vanishes on the boundary, as explicitly permitted by
the reviewed face theorem, while the boundary is noncontracted and
has degrees one and minus infinity. This supplies common-power faces,
pure leading coefficients, the stated boundary bounds, and unbounded
composite degree gcds within the simultaneous control.

No exact nonlinear Jacobian congruence modulo `H_face` follows from this
construction. The full nonconstant source Jacobian prevents the example
from satisfying that necessary identity in the universal integrality problem.

## 7. An exact rational Keller model and its retained pole

The same composition construction yields a short all-degree obstruction
within its precise ansatz. Fix `v,p,a` from (3.1). For a polynomial `f`
with `f(0)=0`, consider

    P=s p(k), Q_f=s^(-2) f(v(k))/p(k)^2.                 (7.1)

The determinant identity gives `J_(s,t)(P,Q_f)=f'(v(k))` wherever the
rational expressions are defined. The exact condition for `Q_f` to be a
source polynomial is

    Q_f in C[s,t]  if and only if  f(a)=0.                (7.2)

For sufficiency, the two conditions `f(0)=f(a)=0` make `f(z)` divisible
by `z(z-a)`. The factorization of `v-a` in Section 3 then shows that
`f(v)/p^2` is a polynomial divisible by `k-1`, so division by `s^2`
in (7.1) is exactly multiplication by `t` times a polynomial in `k`.
For necessity, on the retained curve `3k-2=0` one has `s!=0` and
`v=a`. The denominator `p^2` has a zero of order two there. If `f(a)!=0`
the numerator is a unit at its generic point, so `Q_f` has a genuine
pole. This argument uses the literal retained source, not only its
boundary chart.

A constant nonzero Jacobian would force `f'(v(k))=kappa`, hence
`f(z)=kappa z`, using `f(0)=0`. But then `f(a)=kappa a!=0` and (7.2)
fails. Thus there is no polynomial Keller pair anywhere in the ansatz
(7.1), with no degree bound on `f`.

For `f(z)=z`, the resulting exact rational pair is especially simple:

    P=s k(3k-2), Q_rat=t/(3k-2)^2,
    J_(s,t)(P,Q_rat)=1.                                 (7.3)

Its pole curve lies in `X` and is disjoint from `M`, where `k=0`.
On the boundary chart,

    Q_rat=u^2(cu-1)/(3cu-2)^2,

which is regular on a neighborhood of the whole boundary. The polynomial
family in Section 3 uses `f_m(z)=z+O(z^(m+1))` to reproduce increasingly
many jets of this exact rational model. Imposing `f_m(a)=0` removes
the retained pole and creates the nonconstant determinant (3.6).

This proves a global polynomiality obstruction in an explicit all-degree
class. It does not show that an arbitrary admitted chart has the form
(7.1). That missing reduction is precisely the scope boundary for using
this obstruction in a universal theorem.

## 8. Consequence for mechanism selection

The joint family refutes each of the following weakened implications,
including their conjunction on the source class above:

    smooth actual one-prime source + finite boundary + n=q+e
    + every polynomial target period vanishes
    + the normalized Jacobian equals a constant to any fixed finite jet
    + common-power leading face and its source bounds
       => u integral over the literal target ring.       [FALSE]

The quantifier is: **for every fixed finite jet order there is a control**.
There is no one control agreeing to all orders; equality of polynomial
Jacobians to all orders would itself be the exact identity.
The degrees grow with the requested jet order. A proved degree-dependent
cutoff is therefore not refuted, nor is finite verification with a known
polynomial degree bound.

A surviving proof must use information absent from this family. Two
concrete possibilities remain:

* The exact global nonlinear identity
  `J(A_plus,B_plus)=q*kappa*u^(-q-1) modulo H_face^(min(a,b)-1)`,
  together with the full Laurent support and subsequent correction
  equations. The controls do not satisfy this identity. A useful
  universalizing lemma would turn these exact coupled equations into a
  parameter-independent monic eliminant or a lawful target degree descent.
* The complete global ramification divisor and polynomiality on the actual source: the
  Keller determinant has no retained critical curve. The controls have
  explicit critical curves cut out by (3.6), invisible to every fixed
  boundary jet and to all target periods. Section 7 proves one precise
  mechanism: canceling a retained pole forces a new critical component.
  A useful geometric theorem would construct an analogous global pole
  or critical-value obstruction for an arbitrary selected smooth
  extension. A finite boundary neighborhood or only its conductor at
  the boundary cannot supply that information.

These are surviving mechanisms, not proved implications. The control
proves that increasing jet order or adding more polynomial moments cannot
replace either missing global argument. It says nothing against an
argument that uses the exact pointwise Jacobian throughout.

## 9. Review boundary and evidence

The all-parameter claims to reconstruct independently are: the surface
charts; (3.2), (3.6), and the all-moment antiderivative; the localization
proof into the literal finite normalizer; normal index and residue degree;
the finite target map and unchanged normalization; uniform jet order;
and the same-source degree-normalized face. The scoped nonintegrality
certificate is the normality of `C[s,t]` and its retained reciprocal.
The rational model and exact polynomiality criterion (7.2) are an
additional all-degree claim, scoped to the displayed composition ansatz.

The decisive dependencies are the explicitly reconstructed surface and
normalization calculations here, plus the same generic source-chart
identification already audited in
`research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md`,
Section 5.4 (SHA-256
`a299f68525a4040b600017768e811ad942c99e9161bc4b374ecf77b94cf5426d`).
Its scoped Luna review was read at SHA-256
`57e92fecc1c7bd5befe424cd92933c05cfa4109594daa2b5d2da1bb89dd151a7`.
No part of AR46 is used as a mathematical premise of this control.

The checker has bounded cases and deliberate mutations. It does not
certify the universal quantifier, actual normalizer, or independent audit;
those are proof obligations explicitly addressed above. No authoritative
status change or Git write is part of this worker packet.

Observed replay on 22 September 2026:

    /Users/ert/code/infra/.venv/bin/python check_exact.py
    PASS-EXACT-BOUNDED-REPLAY; SymPy 1.14.0; 131 checks; exit 0.

The replay uses `m=1..4` for source and chart Jacobians, `m=1..3` with
`i=0..5,j=0..2` for moments computed from the original source primitive,
and `l=1..3` for the finite target map. It includes the nonzero period
mutation, a positive monomial-J chart, a rejected zero-J chart, and the
exact rational pole. The prose headings check also passed.
