# Newton-face sector operator, the unique common-power resonance, and the real transgression target

Date: 2026-09-16. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.

This note follows the predictions frozen in `05-newton-face-predictions.md`.
It proves a genuine all-degree coefficient-ring theorem, but it does **not**
claim H10_ALL_STRATA. Its purpose is to identify exactly where a full-column
adjoint can and cannot be continued from the H6 Newton face, and to prevent an
invalid application of the R12 stable-order theorem to the bounded raw U1
module.

## 1. Primitive H6 face and sector notation

Let `A` be a commutative Q-algebra. Fix coprime positive integers

    rho>h>=1,

and put

    z=x^h*y^rho.

Give `x,y` weight `rho,-h`, so `z` has weight zero. Consider one homogeneous
Newton-face polynomial

    F0=x^r*y^s*p(z),

where

    W0=rho*r-h*s>0,
    p in A[z], deg p=d>=1,

and the leading coefficient `u=lc(p)` is a unit of `A`. A monomial sector of
an input polynomial has the form

    G_(i,j,f)=x^i*y^j*f(z),

with `i,j>=0`, `f in A[z]`, and sector weight

    v=rho*i-h*j.

No root factorization of `p` is used.

## 2. Exact sector operator

### Theorem R12-NF1

For every `f in A[z]`,

    J(F0,G_(i,j,f))
      =x^(r+i-1)*y^(s+j-1)*L_(i,j)(f),                 (1)

where

    L_(i,j)(f)
      =W0*z*p*f' +(r*j-s*i)*p*f-v*z*p'*f.              (2)

This identity holds over every commutative Q-algebra and commutes with every
base change preserving the stated leading unit.

**Proof.** Since

    z_x=h*z/x,       z_y=rho*z/y,

one has

    (F0)_x=x^(r-1)y^s (r*p+h*z*p'),
    (F0)_y=x^r y^(s-1)(s*p+rho*z*p'),

and analogously

    G_x=x^(i-1)y^j(i*f+h*z*f'),
    G_y=x^i y^(j-1)(j*f+rho*z*f').

Expanding `(F0)_x G_y-(F0)_y G_x`, the `z^2 p'f'` terms cancel. The
coefficient of `z p f'` is `rho*r-h*s=W0`; the coefficient of `p f` is
`r*j-s*i`; and the coefficient of `z p' f` is `h*j-rho*i=-v`. This is
(1)-(2). QED.

This is the exact mixed-monomial analogue of the weight-`(1,-1)` operator
used in `03-positive-weight-global-adjoint.md`.

## 3. Leading pivot equals the top-ray determinant

Write the top monomial exponent of `F0` as

    Rtop=r+h*d,
    Stop=s+rho*d.                                       (3)

For `k>=0`, the coefficient of `z^(k+d)` in `L_(i,j)(z^k)` is

    u*sigma_k,
    sigma_k=W0*k+(r*j-s*i)-v*d.                         (4)

### Theorem R12-NF2 (unique Newton resonance)

One has the exact determinant formula

    sigma_k
      =Rtop*(j+rho*k)-Stop*(i+h*k).                     (5)

Consequently:

1. `sigma_k=0` exactly when the exponent
   `(i+h*k,j+rho*k)` lies on the rational ray through `(Rtop,Stop)`;
2. because `sigma_(k+1)-sigma_k=W0>0`, at most one nonnegative integer
   `k` can resonate in a fixed sector;
3. every nonresonant leading pivot is a unit of `A`, because it is the
   named unit `u` times a nonzero integer.

**Proof.** Substitute (3) and `v=rho*i-h*j` into the right side of (5):

    (r+h*d)(j+rho*k)-(s+rho*d)(i+h*k)
      =(r*j-s*i)-d(rho*i-h*j)+k(rho*r-h*s),

which is (4). The remaining assertions are immediate. QED.

Thus the principal operator has no unexplained generic/special rank locus.
Its only possible leading-pivot resonance is the geometrically forced
common-power direction. This remains true at collisions and nilpotent
coefficient specializations.

## 4. Split division off the resonant ray

### Theorem R12-NF3

Assume `sigma_k!=0` for every `k>=0` in the chosen sector. Then every
`H in A[z]` admits a unique decomposition

    H=L_(i,j)(f)+r0,
    deg r0<d,                                           (6)

with `f,r0 in A[z]`. Hence `L_(i,j)` is a split injection and its cokernel
is the free `A`-module represented by

    1,z,...,z^(d-1).                                    (7)

The construction commutes with arbitrary base change.

**Proof.** If `f` has degree `k` and nonzero leading coefficient, (4) and the
hypothesis show that `L(f)` has degree exactly `k+d`, with leading
coefficient multiplied by the unit `u*sigma_k`. Starting from the highest
term of `H`, whenever its degree `N` is at least `d`, subtract the unique
multiple of `L(z^(N-d))` that kills that term. Degree strictly decreases, so
the process terminates with a remainder of degree `<d`. The same leading
term argument proves uniqueness and injectivity. Only `u^-1` and inverses of
nonzero integers are used, so the formulas survive every base change. QED.

If the unique `sigma_k=0` exists, this theorem deliberately does not divide
through it. The resonant sector must be retained and coupled to the actual
common-power/source marks. The theorem therefore does not hide the C[P]
composition ambiguity found independently by the CMW kernel analysis.

## 5. Sector representatives are covariant, not independent modes

For every `ell>=0`,

    L_(i,j)(z^ell*f)
       =z^ell*L_(i+h*ell,j+rho*ell)(f).                 (8)

**Proof.** The weight `v` is unchanged by `(i,j)->(i+h ell,j+rho ell)`,
while `r*j-s*i` increases by `ell*W0`. Expanding the derivative of
`z^ell f` gives exactly the same extra term. QED.

Thus absorbing powers of the invariant `z` does not create new resonances;
it merely changes the representative of the same sector.

## 6. Why the raw U1 module is not the stable order

R12-01 proves an integral stable-order theorem: a finite full-rank
`C(P)[Q]`-order in `C(x,y)` which is stable under `partial_Q` would force the
normalization to be unramified. That theorem is potentially terminal, but the
bounded raw U1 coefficient module from notes 01-02 of this branch is not such
an order.

### Proposition R12-NF4 (type obstruction)

Let `E_n` be the raw source rectangle for the second coordinate `Q`, with the
prescribed nonzero corner coefficient at `(nU,nV)`, `U,V>0`. Then `E_n` is
not closed under multiplication by `Q`; in particular it is not a
`C(P)[Q]`-submodule or order in the function field.

**Proof.** The coefficient of the corner monomial
`x^(knU)y^(knV)` in `Q^k` is the `k`-th power of the prescribed nonzero
corner coefficient. It cannot cancel, since obtaining both maximal exponents
in a product forces every factor to use the corner monomial. For `k>=2`,
`Q^k` therefore lies outside the rectangle
`[0,nU]x[0,nV]`. If `E_n` were a `C(P)[Q]`-module containing `1`, it would
contain every `Q^k`, contradiction. QED.

The same argument works over the literal coefficient ring when the corner
coefficient is a named unit. Therefore the stable-order route still needs a
**new order producer**. Calling the finite raw coefficient vector a lattice
does not supply the missing algebra closure.

## 7. The surviving problem is a filtered transgression

Write the actual first coordinate as a finite Newton expansion

    F=F0+F_<,

where `F_<` consists of lower face weights, and filter the finite raw domain
and complete target by the same weight. The matrix of `J(F,-)` is finite and
block triangular with principal blocks given by (2). The source occupies its
literal weight-zero row.

Suppose its class survives the principal block but is killed by the complete
matrix. Elementary filtered elimination then has a first stage at which an
off-diagonal lower-face block kills the surviving source remainder. That
first nonzero off-diagonal class is the **source transgression**. A first-page
covector which ignores it is exactly the invalid unsaturated-Rees shortcut
already controlled in R10-04.

This is not merely terminology: Theorems R12-NF2--NF3 solve every
nonresonant principal block by unit pivots. Therefore the entire first-page
ambiguity is finite: the degree-`<d` remainder coordinates plus the single
possible common-power resonance in each relevant sector. Every later source
cancellation must pass through these literal finite coordinates.

R12-15 independently derives, at AUTHOR-PROOF scope, a terminal-contact
coefficient which is a natural candidate for precisely such a transgression.
For

    c=(m+n)E-1,
    Hbar=h/(h0*z^(mE)),
    Kbar=k/(k0*z^(nE)),

its theorem gives

    m*D*h0*k0*c*A_c(n/m;Hbar)=-C,                       (9)

with `C=-H*kappa` in the radial source convention. Thus the first
non-common fractional-power coefficient is a literal unit multiple of
`kappa`, valid even over nonreduced rings. Equation (9) is not imported here
as a reviewed theorem and, by itself, is compatible with the contact source.

The exact remaining H10 calculation is now sharper:

> Transport the finite remainder/resonance coordinates of R12-NF3 through
> the complete radial graph and inverse-source marks, identify the first
> source transgression in the homogeneous forcing algebra of R12-SYM, and
> prove that the opposite-endpoint/whole-source marks annihilate a power of
> it. If the transported transgression is (9), this produces the missing
> `Delta^a*kappa^b*h0^D in J_h` certificate and the all-strata norm gluing of
> note 02 finishes H10.

If the marks do not annihilate it, that surviving marked coordinate is an
explicit countercontrol; one must compute the next filtered differential
rather than claim a false adjoint.

## 8. Computation record

`check_newton_face.py` was written only after the predictions in note 05 were
committed. With SymPy 1.14.0 and exact arithmetic it reports

    1958 PASS, 0 FAIL.

It independently expands source-plane Jacobians, tests (4)-(5), the covariance
(8), nonresonant split division, and the bounded-rectangle order control.
The universal statements above are proved algebraically; the finite checks
are regression evidence only.

## Status

**FOLLOW THROUGH. H10_ALL_STRATA remains OPEN at the transported source
transgression/mark-annihilation step.** The Newton principal operator and the
all-strata certificate transport are no longer gaps.
