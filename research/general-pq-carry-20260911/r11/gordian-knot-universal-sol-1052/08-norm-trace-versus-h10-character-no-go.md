# Norm trace is not the final H10 character moment

2026-09-16. **NEGATIVE CONTROL / exact character calculation.**

Decision: **PIVOT** the direct identification proposed in note 07. The exact
binomial norm pole from R12-04 remains useful, but ordinary trace cannot equal
the H10 `I_1` functional without an additional character/sheet projector.

## 1. H10 lives on a nontrivial Kummer character

Use the exact collapsed H10 setup

    F(s,w)=s^m+sum_(a=0)^(m-2) D_a(w)s^a

and adjoin the formal monic root

    u^m=F.

For `1<=j<=m-1`, R10-09 defines

    I_j=Res_(s=infinity) G F_s F^(-j/m) ds
       =Res G F_s u^(-j) ds.                             (1)

Under the deck automorphism

    sigma_xi(u)=xi*u,       xi^m=1,

while `F,G,s,w` are fixed. Therefore the integrand in (1) transforms by

    sigma_xi(G F_s u^(-j)ds)=xi^(-j) G F_s u^(-j)ds.     (2)

Thus `I_j` is a character-`-j` coefficient of the chosen formal branch. In
particular `I_1` is NOT deck-invariant when viewed before the branch
coefficient is extracted.

## 2. Ordinary field trace kills this sector

Let `K0=C(w,s)` and `K1=K0(u)` on the generic Kummer locus. For
`1<=j<=m-1`,

    Tr_(K1/K0)(u^(-j))
      =u^(-j) sum_(xi^m=1) xi^(-j)
      =0.                                                (3)

Since `G F_s ds` is in the base field,

    Tr_(K1/K0)(G F_s u^(-j)ds)=0.                        (4)

This is the representation-theoretic reason the H10 moments are useful:
they retain a nontrivial deck character which an ordinary trace deliberately
forgets.

## 3. Norm logarithmic derivatives are invariant traces

For any finite separable extension `E/L` and nonzero `Y in E`, every base
derivation `D` satisfies

    D log Norm_(E/L)(Y)=Tr_(E/L)(D(Y)/Y).                (5)

R12-04's exact norm formula

    Norm(Yhat)=C/Delta^s

therefore gives

    Tr(D(Yhat)/Yhat)=-s D(Delta)/Delta.                  (6)

The left side of (6) is invariant under every permutation of the sheets. It
belongs to the trivial representation. Equations (2)-(4) show that no scalar
multiple of this ordinary trace can equal `I_1` at the pre-descent Kummer
interface for `m>1`.

The same conclusion is visible from R10-09's triangularization: the moments
`I_j`, `1<=j<=m-1`, are precisely the nonzero fractional-power character
coordinates. An ordinary norm trace has already averaged those coordinates
away.

## 4. What an identification would require

A character-resolved trace can be written formally by inserting the group
idempotent

    e_j=(1/m) sum_(xi^m=1) xi^j sigma_xi.                (7)

But `e_j` is an operator on the split Kummer extension, not a rational base
function or a free sheet selector in the original marked source ring. Turning
(7) into a scalar base functional requires exactly the sort of
sheet/character selector whose finite-pole cost is tracked in R10-05.

Therefore the implication

    `I_1 = trace(connection) = d log Norm(Yhat)`

is unavailable without a NEW integral/marked theorem controlling that
projector. Using it for free would repeat the previously recorded
sheet-selector/cohomology shortcut.

For `m=2` the nontrivial sector is still the sign character and the full trace
still kills it; there is no exceptional rescue.

## 5. Surviving bridge

The following remains correct:

- R11 core 06 identifies `I_1` as a residue of the same global weighted-Euler
  one-form whose polynomial potential differentiates to the H9 key;
- R12-04 identifies an invariant norm/different pole of the algebraic terminal
  eigenfunction;
- R12-01 proves that a genuinely derivation-stable finite order cannot retain
  monic-supported ramification.

What is missing is an **integral character-resolved lattice/projector** built
from the complete U1 marks. The direct ordinary-trace shortcut does not supply
it.

No H9/H10/JC2 promotion follows from this note.
