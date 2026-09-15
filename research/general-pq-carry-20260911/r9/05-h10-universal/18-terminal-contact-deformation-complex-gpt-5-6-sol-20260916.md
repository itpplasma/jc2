# R9-05: exact homogeneous deformation complex of a terminal radial contact

16 September 2026. GPT-5.6 Sol. **AUTHOR PROOF, conditional only on the terminal radial contact equations.** Universal H10 is not concluded here.

Branch: `worker/r9-05-h10-universal-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. Terminal pair and row notation

Retain the terminal H9 input of note 17:

    F0=h(v)*tau^(mD),
    G0=k(v)*tau^(nD),
    n*h'*k-m*h*k'=C != 0.                                (1)

Put

    T=(m+n)D.                                              (2)

Then

    J(F0,G0)=D*C*tau^(T-1).                               (3)

Consider a homogeneous perturbation at radial drop `r>=1`,

    delta F=f(v)*tau^(mD-r),
    delta G=g(v)*tau^(nD-r).                              (4)

The coefficient of `tau^(T-r-1)` in the first variation of the Jacobian is

    L_r(f,g)
      = nD*k*f'-(mD-r)*k'*f
        +(nD-r)*h'*g-mD*h*g'.                             (5)

Thus a source-free homogeneous lower row is exactly `L_r(f,g)=0`.

No bounded-degree hypothesis is required for the algebra below beyond `f,g in C[v]`.

## 2. Closed one-form representation

Define

    alpha_r
      = tau^(T-r)*(f*k'-g*h') dv
        +D*tau^(T-r-1)*(n*f*k-m*g*h) d tau.               (6)

A direct differentiation gives

    d alpha_r = -L_r(f,g)*tau^(T-r-1) dv wedge d tau.     (7)

Hence

    L_r(f,g)=0 iff alpha_r is closed.                     (8)

This is an identity in `C[v,tau,tau^-1]`; no analytic topology or convergence is used.

## 3. Every nonresonant kernel row is exact

Assume

    r != T.                                                (9)

A closed form of the bidegree in (6) has the unique Laurent-polynomial primitive

    H_r=tau^(T-r)*q(v),                                    (10)

where

    q=D*(n*f*k-m*g*h)/(T-r).                              (11)

Indeed the `d tau` coefficient fixes (11), and closedness then gives

    q'=f*k'-g*h'.                                         (12)

Conversely (11)--(12) imply (8).

Solving the constant-determinant two-by-two system

    k'*f-h'*g=q',
    n*k*f-m*h*g=((T-r)/D)*q                               (13)

using (1) gives the explicit classification

    f = ( ((T-r)/D)*h'*q - m*h*q' )/C,
    g = ( ((T-r)/D)*k'*q - n*k*q' )/C.                   (14)

Because `C` is a nonzero scalar, every polynomial `q` gives polynomial `f,g`, and every polynomial kernel pair occurs uniquely this way.

**Theorem 1 (nonresonant homogeneous kernel).** For every integer `r!=T`,

    ker L_r ~= C[v]                                       (15)

by (14). There are no hidden root strata, denominators in `h` or `k`, or additional rational modes.

## 4. The unique Laurent cohomology row r=T

At

    r=T,                                                   (16)

the form (6) is

    alpha_T=(f*k'-g*h') dv
              +D*(n*f*k-m*g*h) d tau/tau.                 (17)

Closedness says

    D*(n*f*k-m*g*h)=c                                     (18)

for one scalar `c`, while the first coefficient is an arbitrary polynomial derivative plus the compatible part.

The Laurent de Rham decomposition is exact:

    alpha_T=d q(v)+c*d tau/tau.                           (19)

Solving as before gives

    f=(-m*h*q'+(c/D)*h')/C,
    g=(-n*k*q'+(c/D)*k')/C.                              (20)

Thus

    ker L_T ~= C[v] direct-sum C.                         (21)

The second summand is represented by

    (f,g)=(h',k')/(D*C).                                  (22)

It is the unique `d tau/tau` class. Repeated roots/collisions do not occur because (1) already forces the terminal contact to be squarefree, but the algebra itself uses only the constant Wronskian.

## 5. Geometric meaning: even the resonant class is a legal source-coordinate shift

The representative `(h',k')` is not an obstruction to preserving the Jacobian. The exact coordinate substitution

    v_new=v+epsilon*tau^(-T),
    tau_new=tau                                             (23)

has determinant one. Expanding `F0(v_new,tau),G0(v_new,tau)` to first order in `epsilon` gives precisely

    epsilon*h'*tau^(mD-T),
    epsilon*k'*tau^(nD-T),                                (24)

which is the resonant row `r=T`.

More generally, the nonresonant pairs (14) are the infinitesimal source-coordinate deformations whose contraction with the monomial Jacobian volume has Hamiltonian (10). Thus the one-dimensional Laurent cohomology at `r=T` measures a flux of the weighted primitive, **not** a failure of the pair to admit a source-preserving coordinate deformation.

This is a hostile-control result against declaring the `d tau/tau` class itself a universal H10 contradiction.

## 6. Consequence for recursive normalization

Suppose a complete Laurent pair has the same top contact and exact monomial Jacobian,

    F=tau^(mD)*(h+sum_(r>=1) f_r tau^-r),
    G=tau^(nD)*(k+sum_(r>=1) g_r tau^-r),                 (25)

with finite lower support. If all rows below `r` have first been removed by a formal source-coordinate normalization, the coefficient equation at order `r` is exactly

    L_r(f_r,g_r)=0.                                       (26)

Therefore:

- for `r!=T`, the row is generated by the unique polynomial Hamiltonian `q_r` of (14);
- at `r=T`, it is the sum of an exact `q_T` part and one simultaneous translation mode `(h',k')`.

Inductively, there is **no local coefficient obstruction** to formally normalizing every source-free row. Any terminal contradiction must use the fact that the required normalizing coordinate series may fail the original polynomial image, endpoint, deck, or finite-support marks. This is exactly the distinction demanded by H10.

The statement is formal/order-by-order. It does not claim that the resulting coordinate normalization is a finite polynomial automorphism or a legal H9 adapter.

## 7. Link to the complete adjoint and bottom moment

The one-dimensional row (19) explains why character-only or ordinary de Rham arguments repeatedly produce a scalar transgression without closing H10. The complete raw adjoint of R10-09 retains the affine mark rows precisely because local Jacobian cohomology alone is insufficient.

Likewise the bottom affine moment is consistent with this deformation complex: adding a function of `F` or performing a source-coordinate normalization changes no source slope. No independent source separator follows from (19).

## 8. Exact next target

The remaining obstruction is now global and sharply stated:

> show that the formal source-coordinate normalization supplied by (14),(20) cannot simultaneously preserve the finite inverse polynomial image of the original H6 pair, both endpoint marks, and the finite Laurent support, unless the contact is absent.

The weighted-tree defect of note 17 gives a finite combinatorial model for the top row of that normalization problem. The next executable calculation is to compute how a forced white-leaf pruning of the weighted tree appears in the first nontrivial polynomial `q_r`, and whether the exact inverse source dictionary permits that row.

## 9. Persistence decision

**FOLLOW THROUGH, but discard local-cohomology-only closure.** The entire homogeneous contact deformation complex is solved and has no local obstruction. Universal H10 must come from global marked descent/finite support. Continue with the weighted-tree leaf and exact inverse source map; do not attempt to promote the `d tau/tau` class itself to a contradiction.