# The normalized integrating factor and why exactness is not branch selection

Date: 2026-09-16.
Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: **AUTHOR PROOF; independent review pending.**

This note reformulates the remaining eigenfunction/globalization issue in the
polynomial one-form naturally attached to the target weights.  It also supplies
a negative control: the one-form already has infinitely many rational exact
integrating factors.  Therefore exactness itself cannot select the terminal
branch.  The missing datum is precisely the normalized angular leading
coefficient, equivalently the nonsymmetric branch `Z=z+O(t^-1)`.

## 1. The intrinsic weighted target one-form

Keep

    alpha=mD, beta=nD, S=alpha+beta,
    F=T^alpha h(Z), G=T^beta k(Z),
    C=beta h'k-alpha hk' in A^*.                       (1)

Define

    eta=beta G dF-alpha F dG.                           (2)

Direct substitution into (1) cancels the `dT` terms and gives

    eta=C T^S dZ.                                       (3)

Since `alpha=mD`, `beta=nD`, the same form is intrinsically

    eta=D(nG dF-mF dG),                                 (4)

hence, before the radial chart,

    eta=D(nQ dP-mP dQ).                                 (5)

Thus eta is a polynomial one-form in the original plane.

Let

    zeta=G^m/F^n=psi(Z),   psi=k^m/h^n.                 (6)

Dividing (2) by `FG` gives

    eta/(FG)
      =beta dF/F-alpha dG/G
      =D(n dF/F-m dG/G)
      =-D d log zeta.                                   (7)

Equation (7) is exact as an identity of rational one-forms; its right side is
logarithmic, not generally the differential of a rational function.

## 2. The normalized terminal integrating factor

Put

    mu_*=T^-S.                                          (8)

By (3),

    mu_* eta=C dZ,                                      (9)

so `mu_*` is an exact integrating factor.  Moreover

    FG=T^S h(Z)k(Z),                                    (10)

and therefore

    mu_*=h(Z)k(Z)/(FG).                                 (11)

At the selected terminal branch `Z=z+O(t^-1)`, `T=t(1+O(t^-1))`, one has

    mu_*=t^-S(1+O(t^-1)).                               (12)

The coefficient one in (12), not merely exactness of (9), is the normalized
branch condition.

The target Euler derivation satisfies `V=(T/D)partial_T`, so

    V(mu_*)=-(S/D)mu_*=-(m+n)mu_*.                     (13)

Thus rational descent of `mu_*` is a weight `-(m+n)` rational-eigenfunction
problem.  It is weaker than rationality of `T^-H` in some arithmetic cases but
already sufficient for the same-fibre obstruction below.

## 3. Infinitely many rational exact integrating factors

For any rational function `f(s) in C(s)` set

    mu_f=f(zeta)/(FG).                                  (14)

Then (7) gives

    mu_f eta=-D f(zeta) d zeta/zeta.                   (15)

This one-form is automatically closed because it is a rational one-form in the
single variable `zeta`.  It is rationally exact precisely when
`f(s) ds/s` has a rational primitive.

In particular, for every nonzero integer `q`,

    mu_q=zeta^q/(FG)                                    (16)

is a rational exact integrating factor and

    mu_q eta=-(D/q) d(zeta^q).                         (17)

For `q=0`, `1/(FG)` is a rational integrating factor but (7) is logarithmic.
Thus neither the existence of a rational integrating factor nor rational
exactness of the weighted target form can be the missing JC2 theorem.

This is an important hostile control against replacing the normalized branch
by an arbitrary rational solution of the integrating-factor equation.

## 4. Closed invariant field and the normalized angular obstruction

Assume the reviewed R12-05 invariant-field input at its exact scope,

    L^V=C(zeta),                                        (18)

for the original function field `L=C(x,y)` after the stipulated generic target
translation.  If `mu in L^*` satisfies

    V(mu)=-(m+n)mu,                                     (19)

then

    V(mu P Q)=0,                                        (20)

because `V(PQ)=(m+n)PQ`.  Hence (18) gives

    mu=f(zeta)/(PQ)                                     (21)

for some `f in C(zeta)^*`.  Therefore (14) is not merely a convenient family:
it is the complete family of rational eigenfunctions of that weight.

Suppose now that such a rational eigenfunction has the normalized terminal
leading coefficient of `mu_*`, namely

    mu=t^-S(1+O(t^-1)).                                 (22)

Since

    PQ=t^S h(z)k(z)+lower,
    zeta=psi(z)+O(t^-1),                                (23)

comparison of the leading row in (21) forces

    f(psi(z))=h(z)k(z).                                 (24)

But (24) is impossible.  The contact Wronskian gives a mixed fibre over

    Lambda=psi(infinity):                               (25)

`z=infinity` is ramified and at least one finite point `beta` also lies above
`Lambda`.  The polynomial `h k` is finite at every finite `beta` but has a pole
at infinity.  If `hk=f(psi)`, both points in the same fibre must have the same
pole behaviour under the pullback of the rational function `f` at `Lambda`:
if `f` has a pole there, `f(psi)` has a pole at the finite beta; if it does not,
it has no pole at infinity.  Both contradict `hk`.  Thus no rational `f`
satisfies (24).

**Theorem 18 (normalized integrating-factor obstruction).** Under the reviewed
closed-invariant-field and mixed-fibre inputs, there is no rational
weight-`-(m+n)` eigenfunction in `L` whose terminal leading coefficient is one.
Equivalently, the exact normalized factor `mu_*=T^-S` cannot belong to `L`.

This is a reformulation/consumer of the reviewed Sol obstruction, not a new
proof that a hypothetical complete marked terminal system forces `mu_*` into
`L`.

## 5. Exact relation to the source-class globalization target

Notes 008-010 show

    Yhat=T^-H,
    mu_*=T^-S,
    Yhat^D0=R0(Z)^H0/r^H0.                             (26)

Theorem 18 identifies another sufficient globalization target:

> complete marked terminal system => `T^-S in C(x,y)`.

This target is sometimes weaker than `T^-H in C(x,y)` and avoids selecting a
Kummer root, but it still requires the nonsymmetric angular factor `h(Z)k(Z)`
in (11).  Symmetric traces and norms of the angular extension do not provide
that factor by note 010.

Likewise, exactness of the polynomial one-form does not provide it, because
(16)-(17) exhibit infinitely many rational exact factors with the wrong angular
leading coefficient.  The only remaining plausible producer in this lane must
therefore use the complete original-image/end-point/deck data to select the
normalized angular branch or an equivalent stable-lattice/different witness.

Universal H9/H10 remain OPEN at precisely that producer.
