# Horizontal boundary residues do not globalize for free

2026-09-16. Status: **AUTHOR PROOF / ROUTE FALSIFIER**, independent review pending. No H9/H10/JC2 promotion.

Decision: **PIVOT** from literal `I_1 = local residue` to marked Cech gluing.

## 1. Local finite-value puncture and its relative de Rham class

Let `p=P` be the base parameter and let an actual finite-value boundary branch of the generic P-fibre have target value

    q=phi(p)

and ramification index `e>=1`. After the usual finite base change/etale completion needed to split the branch and absorb a unit, take local parameter t with

    h:=q-phi(p)=t^e.                                      (1)

The relative differential on the P-fibre is

    d_rel q=e*t^(e-1) dt.                                 (2)

On the punctured formal disc the logarithmic one-form

    alpha=d_rel q/(q-phi(p))=e*dt/t                       (3)

has residue e and is not relatively exact: the residue of the differential of a Laurent series is zero.

Thus every finite-value boundary puncture carries a canonical local de-Rham residue class. Notice that its residue is e, whereas the different contribution is e-1. The class sees an UNRAMIFIED missing puncture e=1; the different does not. This exactly matches the R12-06 sheet-loss warning.

## 2. The local residue class is horizontal for the transverse Hamiltonian ODE

The transverse lift is `D_P`, with

    D_P(p)=1,  D_P(q)=0.

Hence

    D_P(h)=-phi'(p),
    D_Q(h)=1.                                             (4)

Apply `D_P` to the coefficient h^-1 in (3):

    D_P(h^-1)=phi'(p) h^-2
             =-phi'(p) D_Q(h^-1).                        (5)

Since `D_P` and the relative differential commute, (5) says

    nabla_(D_P)[alpha]=0                                  (6)

in local relative de-Rham cohomology. Equivalently the moving puncture residue is a horizontal Gauss--Manin class.

This is the ODE/multiple-chart version of the obvious topological fact that a marked puncture supplies a locally constant residue coordinate.

## 3. Why the class is usually NOT in the global affine relative de Rham module

Let

    C=Spec(A_K),  A_K=C[x,y] tensor_(C[P]) C(P)

be the generic affine P-fibre. A global representative of (3) would require

    1/(Q-phi(P)) in A_K                                  (7)

(after clearing any scalar denominator in phi).

If `Q-phi(P)` has an affine zero on C, (7) is not regular there and alpha is not an element of `Omega^1_(A_K/K)`. This is not a removable technicality: over a generic point of a nonproper target curve there may be both retained affine sheets and missing boundary sheets. The same target equation vanishes on both.

For the special case `phi(P)=f(P)` with f polynomial, the plane polynomial

    Q-f(P)                                                (8)

cannot be a nonconstant unit in C[x,y]. If it had no affine zero anywhere, Hilbert's Nullstellensatz would make it a unit, hence a nonzero constant, impossible because `D_Q(Q-f(P))=1`. Therefore a polynomial graph target value cannot isolate a missing boundary sheet by the denominator alone.

The rational-phi case is the same after clearing a denominator on the open base where that denominator is nonzero: the resulting target equation generically includes every affine sheet over that target curve as well as the missing branches.

Hence the local class (3) cannot be inserted into Friedland's global module merely by writing `d log(Q-phi(P))`.

## 4. A selector is exactly the missing gluing datum

To turn one missing-sheet residue into a global marked functional, introduce a rational selector E on the normalized compactified generic fibre with the following jets at the points over the same target value:

- E=1 to the required order at the chosen missing puncture;
- E=0 to the required order on every affine/other sheet whose pole must be cancelled.

Then a candidate form is schematically

    E * d_rel q/(q-phi(p)).                               (9)

Its residues isolate the chosen branch, but E must acquire poles elsewhere unless the relevant component separation is already global. This is exactly the selector problem of R10-05 `03a-sheet-selector-pole-budget.md`.

On a connected projective component with r marked sheets and M-jet separation, that theorem gives

    deg poles(E)>=M(r-1),                                 (10)

and the differential-divisor bound

    deg poles(E)>=r(M-1)-2g+2-s,                         (11)

where s is the number of distinct permitted poles. On the B16 canonical two-sheet rational cover with poles only at infinity the sharp cost is

    deg E>=2M-1.                                         (12)

Thus a local logarithmic residue is cheap; a **global polynomially legal residue separator is not**.

No assertion is made that (10)--(12) themselves exclude a Keller pair. They constrain the proof object E, and the source/mark system must still prove that its allowed pole budget is smaller than this cost.

## 5. Cech interpretation

Cover the compactified generic fibre by

    U_aff=C,
    U_i=small puncture charts at the boundary.

Local Hamiltonian primitives exist very broadly on the U_i; R9/R10 terminal deformation theory explicitly confirms this at H9 contacts. The obstruction to a global polynomial primitive is therefore represented by transition differences on `U_aff intersect U_i`.

For a finite-value boundary branch the transition class has a logarithmic residue coordinate (3). Choosing a selector E is a concrete way of splitting that Cech class into a single sheet. The pole budget measures the cost of such a splitting.

This makes the relation to the three-layer R10-11 obstruction tower precise in category, without claiming an isomorphism of every coordinate presentation:

- local ODE/formal primitive = local chart data;
- vertical local cohomology / selector principal parts = Cech gluing obstruction;
- literal H6/U1 endpoint/source marks and nonlinear incidence = permitted global lattice.

The local contact cohomology is soluble precisely because the obstruction lives in the gluing, not in the existence of local primitives.

## 6. Consequence for the H9/H10/different synthesis

There are two related positive local invariants:

1. missing-puncture residue `e`, which includes e=1;
2. different length `e-1`, equivalently twice the Kummer logarithmic-connection trace of note 01.

A universal nonproperness obstruction must in general retain BOTH: the different alone misses unramified missing sheets, while a residue selector alone pays a global pole/descent cost. R12-06's exact component loss uses the local degree e and therefore has precisely this stronger sensitivity.

Accordingly the hoped-for literal identity

    final H10 I_1 = TrRes(different connection)

cannot be the whole theorem. At best H10's complete marked system must encode a **selector-corrected** sum of the ramification residue and the finite-return/missing-sheet term.

This explains why R11's Euler-potential residue was tautological and why the complete opposite endpoint/marks remained after every local moment reduction.

## 7. New exact target

The elegant multi-chart producer would be a theorem of the form:

> For every hypothetical prepared Keller counterexample, the complete H6/U1 two-ended source marks provide a globally legal selector/connection lattice for each finite-value boundary orbit with pole cost strictly below the universal requirement (10)--(11).

Such a theorem would force all finite-value punctures to disappear (or yield a retained proper sheet), hence kill both unramified loss and the different. It would then feed either R12-06's retained-sheet consumer or R10-05/R12-01's different/stable-lattice consumer.

No such pole-budget comparison is proved here. This note instead rigorously removes the false shortcut in which local logarithmic residues are treated as free global H10 adjoints.
