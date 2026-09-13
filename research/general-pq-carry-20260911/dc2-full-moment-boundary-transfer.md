# Full-moment support on the actual JC2 boundary

13 September 2026. **PROVED FROM THE REVIEWED JC2 AND DC2 INPUTS AT THE
STATED TRANSFER SCOPE; unrestricted JC2 remains OPEN.**

This note imports no assertion from a formal or auxiliary root cover.  Its
DC2 input is the reviewed full-moment theorem at
`itpplasma/dc2@982f7b2537c2f74a0a0ba3b9c33d35c1bf9a36cf`; its JC2 input is
the actual escaping-divisor theorem in
`zero-endpoint-source-consequences.md`.  The result identifies the support
of the full-moment class on a hypothetical residual counterexample and
repairs an ill-typed proposed comparison with the finite-Magnus detector.

## 1. Frozen packet

```text
TERMINAL CLAIM: original unrestricted JC2.
ESTABLISHED: a globally minimal hypothetical counterexample supplies an
             actual horizontal boundary divisor E in the finite
             normalization of C[P,Q] in C(x,y), with finite nonconstant
             Q-value; the reviewed DC2 full-moment map detects all such
             finite-valued missing places.
FIRST GAP: turn this mandatory boundary class into transverse regularity or
           a genuine Keller degree reduction.
FALSIFIER: the affine Kummer divisor Y=0 and the horizontal divisor E are
           distinct divisors, on distinct normal models.
FORBIDDEN: identify E with Y=0; infer vanishing from existence of Theta;
           infer a universal theorem from a finite Laurent calculation.
CHECK: normalized generic fibre, residue support, coefficient field, and
       the centres of both valuations.
```

The global information retained here is the original inclusion

    C[P,Q] subset C[x,y] subset C(x,y),

the actual finite normalization, every missing horizontal place, and its
finite target-value curve.  A generic fraction field keeps none of the
missing-place marking, while a finite jet or the Kummer cover sees a
different divisor.

## 2. The attached divisor gives a mandatory full-moment component

Put `k=C(s)` and let `Cbar/k` be the normalization of the projective generic
fibre `P=s`.  Let `D_0` be the finite-valued missing places of its affine
source fibre.  For `a in D_0`, write `q_a=Q(a)` in its residue field.  If
`Gamma_a` is the irreducible target curve obtained by taking the closure of
the conjugates of `(s,q_a)`, let `g_a(P,z)` be its reduced irreducible
equation.

The actual escaping divisor `E` constructed in
`zero-endpoint-source-consequences.md`, section 3, restricts at the generic
point of the `P`-line to a place `a_E in D_0`.  Indeed its valuation is a
valuation of the original field `C(x,y)`, its centre is outside
`Spec C[x,y]`, and

    res_E(P)=s,                 res_E(Q)=q_0(s),

with `q_0(s)` algebraic and nonconstant over `C(s)`.  Thus its target image
is precisely one of the curves `Gamma_a`.

For a source polynomial `h`, the reviewed DC2 construction is

    G_h(P,z)=sum_(a in D_0) Res_a(h dQ/(z-Q)).            (1)

It defines a `B`-bimodule map

    Theta:A/B -> B_g/B,                                 (2)

where `g` is the reduced union of the curves `Gamma_a`.  The localization of
`Theta` at the generic point of every distinct `Gamma_a` is nonzero.

To see the last assertion, extend `k` algebraically so that the relevant
places and value branches split.  The reviewed finite residue-window theorem
says that the vectors

    (Res_a(h dQ))_(a in D_0),   deg h <= deg(P)-2,

span the complete coordinate space.  For one fixed value branch `q`, choose
one monomial `h` in the stated window for which the sum of these residues
over all places with `Q(a)=q` is nonzero.  (If every original monomial had
zero grouped sum, every scalar combination would too, contradicting the
surjectivity of the residue matrix onto the coordinate vector supported on
one of those places.)  In (1), expansion at `z=q` then has nonzero coefficient of
`(z-q)^(-1)`.  Hence (1) is not regular at the generic point of that branch.
The assertion descends over `C(P)` by Galois invariance.  Conversely, the
coefficient-ownership theorem puts every `G_h` in `C[P,z,g^(-1)]`, so no
other codimension-one support occurs.  Therefore the reduced target support
of `Theta` is exactly the union of the finite boundary-value curves.

In particular, on every globally minimal hypothetical JC2 counterexample,

    Gamma_(a_E) subset Supp(Theta),   and   Theta != 0.   (3)

This is a mandatory marked defect, not a contradiction.

## 3. Why the finite-Magnus divisor is not this divisor

The finite-Magnus packet adjoins `Y` with `Y^p=P`.  Its pole detector is
computed at a generic divisor

    F: Y=0

of the smooth auxiliary cover of the **affine** source.  The centre of `F`
on the original source is a component of `P=0`.  By contrast, `E` is a
divisor outside the affine source and dominates the whole `P`-line.  Its
generic point has transcendental residue `P=s`; it is not centred on
`P=0`.  Moreover `E` is a valuation of `C(x,y)`, whereas `F` is a valuation
of the ramified extension `C(x,y)(Y)`.

Consequently an equality

    attached divisor E = finite-Magnus divisor F

is not merely unproved; it is ill-typed and false at the level of centres.
The exact diagonal identity for `D_P^K(V)` at `F` therefore cannot directly
identify the principal part of `Theta` along `E`.

There is a stronger module obstruction.  Let

    Stilde=C[x,y,Y]/(Y^p-P),
    tau_F=[D_P^K(V)] in Stilde[Y^(-1)]/Stilde,

where `V=P*U_box=sum_(r=-p)^q a_r Y^(r+p)` is the integralized packet.
Equation (19) of `finite-magnus-transverse-packet.md` gives

    P^K tau_F=0.                                         (4)

On the other side put `S=C[P,Q]`,
`B=S<D_P,D_Q>` and `B_g=S[g^(-1)]<D_P,D_Q>`, with left PBW
coefficients.  Every irreducible factor of `g` dominates the `P`-line, so it
is coprime to every nonzero `f(P)`.  If `f(P)u` lies in `B` for
`u in B_g`, PBW coefficient comparison and this coprimality put every
coefficient of `u` back in `S`.  Hence

    B_g/B has no nonzero C[P]-torsion.                    (5)

Every `C[P]`-linear, in particular every compatible `B`-linear, map from the
Magnus principal-part module to the full-moment target kills `tau_F`.
Therefore the desired bridge cannot be a direct module map between the two
existing principal-part modules.  It would have to change fibres, for example
through a marked specialization or nearby-cycle construction.

## 4. What the source primitive does and does not kill

There is also an exact obstruction to using the displayed source identity as
the missing nonzero class by itself.  On a smooth generic fibre the dual
frame gives

    df = D_P(f)dP+D_Q(f)dQ.

For the global polynomial `K=Psi-PQ`, the source identity and
`D_Q(x)=-P_y/kappa` therefore give

    D_Q K=-y P_y,        (-y P_y)dQ=kappa*y dx on P=s. (S1)

Thus the polynomial coefficient singled out by the source primitive is
already `D_Q`-exact.  Its class in

    V=C[x,y]/D_Q(C[x,y])

is zero, and its partial residue `rho(-yP_y)` is zero.  This does **not** say
that its full-moment image under `Theta` is zero: the covariance identity is

    G_(D_Q K)=partial_z G_K.                              (S2)

and `partial_z G_K` need not be polynomial.  In particular `Theta` does not
factor through `V`.  Proving `Theta(-yP_y)=0` would require the additional
global statement that every finite-boundary residue of
`dK/(z-Q)` vanishes.  The source identity therefore supplies one
distinguished partial-residue relation, not a generator or annihilator of the
full marked boundary quotient.

## 5. Exact active-cubic boundary formulas

Now impose the full globally minimal active-gap-two hypotheses

    g=alpha=1, beta=3, p>=2, q>p, p does not divide q,

and write the actual source root as

    R=x*C(y)-c*y+d0,       C(y)=y^3+u*y+v,       c!=0.

The source-model theorem gives a unique escaping divisor and, on its split
branches,

    x=t^2,  y=a/t+Y0(s)+O(t),  a^2=c,
    r_E=res_E(R)=2*c*Y0+d0,
    s=K0(r_E),  q_E=L0(r_E),  deg K0=p,
    C(K0,L0)=C(r_E).                                    (C1)

The last field equality uses the proved residue degree and unique-divisor
statement; it is not inferred by specializing `C(R,P,Q)=C(x,y)`.

In the equivalent chart `w=1/y`, the exact Jacobian and implicit expansion
give

    Q=L0(r_0)-kappa*w^2/(2*K0'(r_0))+O(w^3),
    K0(r_0)=s.                                          (C2)

Consequently

    G_(y^2)(s,z)
      =-kappa*Tr_(C(r)/C(s)) 1/(K0'(r)*(z-L0(r))).      (C3)

It is nonzero although its `z^(-1)` coefficient is zero, and at the matching
branch its evaluation at `z=Q` starts with `2*w^(-2)`.  More generally the
marked residue matrix for `R^j*y^2`, `0<=j<p`, is

    M_(i,j)=-kappa*r_i^j/K0'(r_i),                      (C4)

a Vandermonde matrix times an invertible diagonal matrix.  Thus this explicit
source window resolves the split marked first layer.  Formula (C3), including
its field and sign, received an independent scoped audit.

There is also an exact packet-linked marked witness.  Put

    calV(T)=sum_(r=-p)^q a_r*T^(r+p),
    h_*=-kappa^(-1)*D_P^(K-1)(y^2*calV'(R)).            (C5)

This is an original source polynomial.  Gauss--Manin covariance and (C1) give
at each geometric branch

    Res_E(h_* dQ)=d^K/ds^K calV(r_E) !=0.               (C6)

If the right side vanished, repeated integration in the algebraic function
field would give `calV(r_E)=H(s)` with `H in C[s]`, `deg H<K`.  Since
`s=K0(r_E)` and `deg K0=p`, this would force the polynomial identity
`calV(T)=H(K0(T))`, hence `p | deg(calV)=p+q`, contrary to `p` not dividing
`q`.

This nonvanishing is componentwise marked.  The **unmarked `z^(-1)`
coefficient** has conjugate sum

    d^K/ds^K Tr_(C(r)/C(s))(calV(r))=0.                 (C7)

because the trace has `s`-degree at most
`floor((p+q)/p)=K-1`.  Thus (C6) does not manufacture a nonzero descended
unmarked residue coefficient.  It does **not** make the full `z`-dependent
moment vanish.  The established field equality
`C(K0,L0)=C(r)` makes the generic values `L0(r_i)` on the distinct roots
`K0(r_i)=s` distinct; hence the nonzero residues in (C6) sit at distinct
`z`-poles and give a nonzero descended `G_(h_*)`.  For example, in the
`p=4,q=6` model,

    sum_i (15/(8*r_i^2*(z-r_i))) = 15*z/(2*(z^4-s)),  r_i^4=s,

while its `z^(-1)` coefficient is zero.  The correction is therefore that
the packet witness supplies a nonzero full-moment coefficient; this remains
a mandatory marked defect, not a contradiction or a direct bridge to
transverse regularity.

## 6. A reviewed opposite-boundary trace in the triple-root case

For the original `y`-projection, Lagrange trace gives, without passing to the
Kummer cover,

    Tr_(C(x,y)/C(P,y))(R^(p-1)*y^2*dQ)
      =kappa*C(y)^(p-1)*y^2/[x^p]P * dy.               (T1)

In the triple-root stratum `C=y^3`.  The horizontal scalar equation forces
`([x^p]P)'/[x^p]P=3p/y`; monicity therefore gives `[x^p]P=y^(3p)`.
Equation (T1) becomes

    Tr_(C(x,y)/C(P,y))(R^(p-1)*y^2*dQ)=kappa*dy/y.     (T2)

This identity and its residue allocation received an independent scoped
audit.  Its residue is `-kappa` over `y=infinity`, the total trace of the
unique escaping divisor, and `+kappa` over `y=0`.  Original affine points
over `y=0` contribute zero because the source functions are polynomial.
Therefore a compensating missing place with `x=infinity,y=0` is forced.
At any residue-contributing place `B` above this boundary, choose a local
parameter `t` and write

    R=t^r U(t), y=t^b V(t), b>0,
    Q=q_0+t^l W(t), l!=0,

where U,V,W are power-series units and l is the leading nonconstant Q
order. Then the differential is `t^(e-1) Z(t) dt`, where
`e=(p-1)r+2b+l` and `Z(0)=l U(0)^(p-1)V(0)^2 W(0)!=0`.
Its residue is `[t^(-e)]Z(t)`. Thus the correct necessary restriction is

    (p-1)*r+2*b+l<=0.                                (T3)

The exact equation includes a unit-expansion index j>=0:
`(p-1)r+2b+l+j=0`. The former equality without j discarded subleading
contributions and is retracted. The literal-source control in
`cubic-source-period-and-target-moments.md`, section 6, has nonzero residue
with e=-1. This correction does not alter (T1), (T2), or the forced missing
place.

Thus `r>=0` forces `l<=-2*b`, so `Q` is polar at `B`. Conversely, if `Q` is
finite (`l>0`), then `R` is polar: writing `r=-h`, one has
`0<l<=(p-1)*h-2*b`, and the relation `x=(R+c*y-d0)/y^3` makes `x` polar of
order `h+3*b>3*b`. The polar-`R`, finite-`Q` branch therefore survives;
the trace does not prove that `Q` is polar. This is a local valuation
restriction, not a classification of all opposite-boundary places.

It may still be a pole of `Q`; no finite-valued-boundary contradiction
follows.

The descent ring and this valuation branch alone do not force a degree drop.
For any `q>p`, the explicit control

    P0=r^p,  Q0=x-r^q,  x=w^2*(c+r*w)

lies in `A`, has `r`-degrees `p,q`, and has a branch of `Q0=0` with
`v(r)=-3`, `v(w)=-(q-1)`, `v(y)=q-1`, and `v(x)=-3q`; `Q0` is finite there.
Its Jacobian is

    J_(r,w)(P0,Q0)=p*r^(p-1)*(2*c*w+3*r*w^2),

so it deliberately fails the Keller equation. This is a reusable hostile
control against any argument using only `A`-membership, source bidegrees and
finite-`Q` branch data; determinant-sensitive input remains essential.

The exact continuation is now to classify those opposite-boundary places
using the complete original polynomial descent conditions and either obtain
a proper rational right factor (feeding the existing smaller-Keller-pair
consumer) or a direct degree reduction.  This is genuinely global rank-two
curve data and has no unchanged A3 replay.

## 7. Repaired bridge target

Any bridge between (3) and the finite-Magnus detector must be a
**specialization theorem**, not a divisor-identification theorem.  A usable
statement must construct, from the original two-parameter polynomial family,
a common normal model over the `P`-line and prove that the marked horizontal
principal part along `E` specializes at `P=0` to the nontrivial Kummer
character measured by `D_P^K(V)` along `F`.  It must also prove compatibility
with the source identity

    d(Psi-sQ)=kappa*y dx  on P=s,

and with descent from `C(x,y)(Y)` to `C(x,y)`.

The narrow terminal alternatives are then:

1. additional original polynomial coefficient relations extending (S1) kill
   the specialized marked character, forcing
   `D_P^K(V)` to be regular and hence `V in C[P]`; or
2. a nonzero specialization changes the actual boundary/contact data in a
   way that constructs a strictly smaller polynomial Keller pair.

Without this common-model and specialization compatibility, the two
detectors merely witness different boundaries.  Generic residue duality,
finite commutator jets, and fraction-field identities cannot supply the
missing map.

## 8. Exact advance and remaining boundary

The transfer closes one part of the cross-repository dictionary: the actual
escaping JC2 divisor determines a component of the full-moment support, and
every full-moment support component is an actual finite boundary-value curve.
It also rules out the direct `E=F` comparison and replaces it by the exact
nearby-specialization/descent obligation above.

At active-cubic scope it additionally provides the explicit marked formulas
(C3)--(C7) and the triple-root opposite-boundary identity (T2).  The former
show why the unmarked `z^(-1)` moment cancels while the full packet-linked
moment remains nonzero; the latter opens a different actual-source residue
classification at `x=infinity,y=0`.

No vanishing of `Theta`, transverse regularity, polynomial inverse, or degree
reduction is proved here.  The squarefree and triple-root cubic models and
the general `g*Delta>2` sector remain live.
