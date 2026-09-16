# Zero source as an exact formal Hamiltonian orbit

Date: 2026-09-16.
Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: **AUTHOR PROOF; independent review pending.**

The source-class recursion has a geometric normal form.  Every same-contact
formal pair is obtained from the homogeneous contact pair by one unique formal
coordinate change.  Constant source says that this coordinate change preserves
the weighted area form; the polynomial-descent flux theorem of note 006 says
that it is **exact**.  Consequently it factors, order by order, into formal
Hamiltonian flows.  This is an all-order theorem over literal Q-algebras,
including nilpotents.  It does not claim that the Hamiltonian transformation
is globally trivial under the H6/U1 marks.

## 1. Unique formal straightening by the contact pair

Let `A` be a commutative Q-algebra and fix

    F0=t^alpha*h(z),
    G0=t^beta*k(z),
    S=alpha+beta,
    C=beta*h'*k-alpha*h*k' in A^*.                    (1)

Consider an arbitrary formal same-contact pair

    F=t^alpha*(h+sum_(r>=1) f_r(z)t^-r),
    G=t^beta *(k+sum_(r>=1) g_r(z)t^-r),               (2)

with polynomial angular coefficients.  Seek

    Z=z+sum_(r>=1) a_r(z)t^-r,
    T=t*(1+sum_(r>=1) b_r(z)t^-r).                    (3)

All calculations are in the `t^-1`-adic completion of `A[z,t,t^-1]`.

**Theorem 12 (formal contact straightening).** There exists a unique `(Z,T)`
of the form (3) such that

    F=F0(Z,T),   G=G0(Z,T).                            (4)

Every coefficient `a_r,b_r` is a polynomial in `z`, obtained from finitely
many preceding rows using only `C^-1` and rational integers.  The construction
commutes with arbitrary base change of `A`.

**Proof.** Suppose the coordinate change is known through order `r-1`.  The
coefficient at the next order contributed by the new unknowns is

    delta f_r=h'*a_r+alpha*h*b_r,
    delta g_r=k'*a_r+beta*k*b_r.                      (5)

All other contributions are already known polynomials from lower coordinate
rows.  The matrix in (5) has determinant

    beta*h'*k-alpha*h*k'=C,                            (6)

so it is invertible over `A[z]` with the explicit adjugate divided by the
prescribed unit `C`.  Thus there is one and only one polynomial pair
`a_r,b_r`.  Induction constructs (3) to all orders.  Each finite coefficient
uses finitely many algebraic operations and the fixed unit, hence base change
commutes with the construction. QED.

This is the coordinate-change counterpart of the row variables `U,V` in the
source-class notes: at the first unmatched order one has exactly
`a_r=U_r,b_r=V_r`.

## 2. Constant source is precisely weighted symplecticity

The homogeneous contact pair has

    dF0 wedge dG0=C*t^(S-1) dz wedge dt.               (7)

By the chain rule, (4) gives

    J_(z,t)(F,G)
      =C*T^(S-1)*J_(z,t)(Z,T).                         (8)

Therefore

**Theorem 13 (source/symplectic equivalence).** The complete source identity

    J(F,G)=C*t^(S-1)                                   (9)

holds if and only if

    T^(S-1) dZ wedge dT=t^(S-1) dz wedge dt.           (10)

Thus the entire nonlinear zero-source condition is exactly preservation of the
weighted area form

    Omega=C*t^(S-1) dz wedge dt.                       (11)

No finite prefix or linearization appears in this equivalence.

At the first nonzero coordinate row `r`, write

    Z=z+a(z)t^-r+O(t^(-r-1)),
    T=t+b(z)t^(1-r)+O(t^(-r)).                         (12)

Expanding (10) at that order gives

    a'+(S-r)b=0.                                       (13)

This is exactly the split source row obtained algebraically in notes 001 and
005.

## 3. Every non-flux first row is Hamiltonian

Let

    X_r=t^-r*a(z)*partial_z+t^(1-r)*b(z)*partial_t.    (14)

Its contraction with (11) is

    i_(X_r)Omega
      =C*[a*t^(S-r-1)dt-b*t^(S-r)dz].                 (15)

Condition (13) is exactly `d(i_X Omega)=0`.

If `r!=S`, then `b=-a'/(S-r)` and

    i_(X_r)Omega
       = d( C*a(z)*t^(S-r)/(S-r) ).                   (16)

Hence the first row is Hamiltonian with Laurent-polynomial Hamiltonian

    H_r=C*a(z)*t^(S-r)/(S-r).                         (17)

If `r=S`, (13) says only `a'=0`, so `a=c in A`.  Write a polynomial primitive
`B(z)=integral_0^z b`.  Then

    i_(X_S)Omega=C*c*dt/t-d(C*B(z)).                   (18)

The sole non-Hamiltonian class is therefore the scalar `C*c` multiplying
`dt/t`.  This is valid over a nonreduced Q-algebra: polynomial differentiation
has kernel exactly `A`, and every polynomial in `z` has a polynomial primitive.

The scalar in (18) is the infinitesimal form of the exact nonlinear residue
`Res_t(F*dG)` from note 006.  In particular the local row-S z-shear is a real
source-free mode before polynomial descent is imposed; it is not a rank
artifact.

## 4. Complete polynomial descent makes the symplectomorphism exact

Now assume (2) is the actual radial pullback of an original polynomial Keller
pair through the routed polynomial centre.  Theorem 11 of note 006 proves

    Res_t(F*dG)=0.                                     (19)

For the contact pair `Res_t(F0*dG0)=0`.  Since both `F*dG` and `F0*dG0` are
primitives of the same weighted symplectic form after (10), their difference
is a closed relative Laurent-polynomial one-form.  Its only possible relative
cohomology class on `A[z,t,t^-1]` is its `dt/t` coefficient: every other closed
monomial is integrated termwise, with positive integers invertible in `A`.
Equation (19) therefore says that the formal coordinate change has zero flux.
Equivalently, whenever its first nonzero row occurs at `r=S`, the constant
`c` in (18) vanishes.

The preceding sentence can also be read purely coefficientwise from note 006:
`M_S=C U_S+E_S=0` fixes the same constant by a unit graph equation.  Thus no
formal de Rham assertion is being used to discard nilpotents or marks.

## 5. Recursive Hamiltonian factorization

**Theorem 14 (exact formal Hamiltonian orbit).** Under the complete source and
polynomial-descent hypotheses, the unique coordinate change (3) factors
`t^-1`-adically as an ordered infinite product of formal time-one Hamiltonian
flows of homogeneous Laurent-polynomial Hamiltonians.  At every finite radial
order only finitely many factors contribute, so the factorization is an
identity of formal coefficient functors over `A`.

**Proof.** If the coordinate change is the identity there is nothing to show.
Otherwise let `r` be its first nonzero order.  By sections 2-4 the homogeneous
vector field (14) is Hamiltonian: use (17) if `r!=S`; at `r=S` the flux
condition removes `c` and `-C*B(z)` is a Hamiltonian for the remaining t-shear.
The formal time-one flow of this homogeneous Hamiltonian has identity linear
part and first nonzero coordinate row exactly `(a,b)` at order `r`; all other
terms occur at strictly higher `t^-1` order.  Compose the given coordinate
change with the inverse flow.  The order `r` row disappears and no lower row
is introduced.  Repeat.  The first nonzero order strictly increases, so the
ordered product converges in the `t^-1`-adic topology and its finite jets are
obtained after finitely many steps.  All denominators are nonzero integers,
`S-r` when it is used, and the prescribed unit `C`; the `r=S` case never
divides by zero. QED.

The factorization is not asserted unique as an ordered list after one permits
regrouping/Baker-Campbell-Hausdorff identities.  The straightening map itself
is unique by Theorem 12.

## 6. Exact reformulation of the remaining H9 source-class problem

For a fixed terminal contact and complete defect, `SourceClass=0` is now
geometrically equivalent to saying that the canonical formal pair is in the
weighted-symplectic orbit of `(F0,G0)`.  After the original polynomial-descent
mark is imposed, it lies in the **exact Hamiltonian** orbit.

Thus the surviving marked intersection can be stated without an ambiguous
source quotient:

> Can a nontrivial exact formal Hamiltonian transformation tangent to the
> identity send the terminal contact pair to a finite Laurent pair satisfying
> the complete original polynomial-image, pair-tail, endpoint, deck/root and
> H6/U1 marks?

Notes 002 and 005-006 already answer important pieces:

* pure low-angular families below the high-centre escape line fail an explicit
  unit inverse-image mark;
* nonresonant capped source coordinates are eliminated exactly;
* the logarithmic row-S flux mode is eliminated exactly;
* the remaining response resonances and high escape modes are honest
  Hamiltonian modes, not missing source equations.

The question is still nontrivial.  For example

    Z=z+c*t^-r, T=t                                   (20)

is an exact weighted symplectic Laurent automorphism for every `r!=S`, and it
produces finite same-source pairs `F0(Z,T),G0(Z,T)`.  Such shears are hostile
controls until original polynomial descent is imposed.  Therefore Theorem 14
is a structural reduction, not a declaration that every Hamiltonian factor
must vanish.

A terminal proof must now show that the **complete marked Hamiltonian orbit**
has empty intersection with the positive-contact source fibre after `kappa`
saturation, or produce the equivalent nilpotent/Fitting certificate of note
003.  No claim that this last intersection is empty is made here.
