# Symmetric traces do not select the normalized terminal branch

Date: 2026-09-16.
Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: **AUTHOR PROOF; independent review pending.**

The formal straightening/eigenfunction bridge of note 008 suggests a tempting
shortcut: take a trace or norm of the algebraic eigenfunction to obtain a
rational eigenfunction.  This note shows exactly what that operation retains
and what it loses.  It removes the radial Kummer ambiguity after one power but
cannot select the normalized angular branch.  An actual (2,3) contact has
several identically vanishing low power traces, so nonvanishing of a trace may
not be assumed.

## 1. Minimal power which removes the radial Kummer ambiguity

Retain

    psi(Z)=zeta,
    r=T^D R0(Z),
    Yhat=T^-H.                                          (1)

Write the positive rational number `H/D` in lowest terms

    H/D=H0/D0,
    gcd(H0,D0)=1.                                       (2)

Then `H*D0=H0*D`, and therefore

    Yhat^D0=T^(-H D0)
            =(T^D)^(-H0)
            =R0(Z)^H0/r^H0.                            (3)

Thus after the `D0`th power the radial D-th-root ambiguity has disappeared.
Equation (3) lies in the compositum of the target field with the angular
extension `C(Z)/C(zeta)`; no further radial root is present.

## 2. Exact traces and norms

Let `Kang=C(Z)` over `K0=C(zeta)`, and let `N=[Kang:K0]` at the generic
separable contact.  Since `r` belongs to the target field, for every `q>=1`

    Tr(Yhat^(q D0))
      =r^(-q H0) Tr_(Kang/K0)(R0^(q H0)),               (4)

and similarly

    Norm(Yhat^D0)
      =r^(-N H0) Norm_(Kang/K0)(R0)^H0.                 (5)

Every coefficient on the right of (4)-(5) is symmetric in the angular
conjugates and therefore belongs to `C(zeta)`.  The same is true of every
elementary symmetric function of the conjugates of `Yhat^D0`.

**Theorem 17 (symmetric descent is not branch descent).** Traces, norms and
power sums of `Yhat^D0` determine at most its monic angular minimal polynomial
over the target field.  They select the normalized branch exactly when that
branch is already rational over the target angular field (or when some
additional nonsymmetric datum identifies one root).  No symmetric expression
alone distinguishes the branch characterized by `Z=z+O(t^-1)`.

Proof. The symmetric functions are invariant under every automorphism of the
separable closure permuting the roots of the angular minimal polynomial.
If two angular conjugates are distinct, every symmetric expression takes the
same value after exchanging them.  Hence no function of those expressions can
choose one conjugate unless the orbit has size one or external nonsymmetric
data are supplied. QED.

This is a group-theoretic statement, not a claim that the contact extension is
Galois.  The permutation action of embeddings on the roots already suffices.

## 3. Actual (2,3) contact: low traces vanish

Use the exact contact

    h=Z^2+1,
    k=Z^3+3Z/2,
    psi=k^2/h^3,
    R0=k/h.                                             (6)

Let `s` denote the target angular parameter.  The angular algebra is

    A_s=C(s)[Z]/(k(Z)^2-s h(Z)^3),                      (7)

which has generic degree six.  Since `h` and the defining polynomial are
coprime, `R0` is a well-defined unit in this algebra.  Direct Euclidean
inversion gives

    h^-1 mod (k^2-s h^3)
      =-4s Z^4-8s Z^2-4s+4Z^4+8Z^2+1.                 (8)

Let `M` be multiplication by `R0` in the basis `1,Z,...,Z^5`.  Exact companion
reduction gives

    Tr(M)=Tr(M^2)=Tr(M^3)=0,                            (9)

    Tr(M^4)=-3 s^2/(s-1),                              (10)

    det(M)=s^3/(4(s-1)).                               (11)

Hence the algebraic element is generically nonzero and invertible while its
first three power traces vanish identically.  A proposed globalization proof
cannot assert that the trace of the normalized branch, or even the first few
power traces, carries its leading coefficient.

The vanishing is not a nilpotent/reduced-set phenomenon: (9)-(11) are
identities over the rational function field `C(s)`.

## 4. Consequence for the current endgame

Note 008 identifies `Yhat=T^-H`; note 009 removes the irrelevant constant
angular gauge.  Equations (3)-(5) now show that taking norms/traces can remove
the radial Kummer layer but leaves exactly the nontrivial angular branch
selection.  This matches R12-04's exact power-descent criterion.

Therefore the remaining useful data must be **nonsymmetric** across the
angular fibre.  In the current programme the only legitimate candidates are
the transported original-image equations, both endpoint marks, source-deck
labels, or an equivalent stable-lattice/different certificate.  A trace/norm
argument which does not visibly use such data cannot close globalization.

This note is a negative control and a precise reduction, not H9/H10 closure.
