# Key-degree pivots and source-response resonances are different arithmetic layers

2026-09-16. **NEGATIVE CONTROL / interface clarification.**

The proposed composition in note 05 does not follow from the currently proved
arithmetic lists alone. This note freezes the exact reason so a later worker
does not identify unrelated integers by notation.

## 1. R12-07 key variables

The normalized source rectangle is

    U=alpha*dT, V=beta*dT, gcd(alpha,beta)=1,

and the global key has

    d_key+1=alpha*ell.

The exact low-weight target group lowers `deg_x K` iff

    ell in {n*dT} union {j*m*dT : 1<=j<=floor(n/m)+1}.   (1)

These variables live in the ORIGINAL source support and leading-x key
coefficient.

## 2. R12-15 response variables

The radial contact has

    M=mnD, S=(m+n)D,
    d_contact=(mn-m-n)E+1.

The canonical source-response block is singular only when

    j_row=S-r*(M/g),
    k=(d_contact/g)*r,
    g=gcd(M,d_contact),                                  (2)

with the displayed integer bounds. Here `j_row` is a radial defect row and
`k` is a polynomial-response coordinate inside degree `<d_contact`.
Neither is `ell` or `d_key`.

The existing canonical equations contain no theorem equating (1) and (2).
Such an equation would itself be a new H9 source/key bridge and must be proved
from the full marked incidence, not inferred from the common letters `d,j`.

## 3. Exact arithmetic control

Take the R12-07 nonpivot arithmetic control

    m=2, n=3,
    dT=3, alpha=2, beta=3,
    ell=1.

Then

    U=6, V=9, d_key=1,

while the key pivot set from (1) is

    {6,9,12}.

Thus this is a positive nonpivot key degree at the already recorded necessary
source-arithmetic level.

Independently choose the consistent terminal contact integers

    D=1, E=1.

Then

    M=6, S=5, d_contact=2,
    g=gcd(6,2)=2,

so (2) has the genuine response resonance

    r=1: j_row=2, k=1.

Hence an R12-15 resonance can coexist arithmetically with an R12-07 NONPIVOT
`ell`. The response resonance does not turn `ell=1` into one of `{6,9,12}`.

This is only an arithmetic/interface control, not a complete marked Keller
state and not a counterexample to H9. Its role is to falsify the shortcut

    "a surviving source-response resonance => key degree is a legal pivot"

without an additional proved identity attaching the response coordinate to
the original key coefficient.

## 4. What R12-08 adds

R12-08 supplies real cross-state constraints. With

    gamma=ord_(y=0) R_x,

it proves, at its stated author-proof scope,

    oE<=U-1,
    gamma>=E[o+floor((m+n)delta/q_deck)+1],              (3)

plus the cyclic passport restriction on `q_deck`. The R11 key identity gives

    (d_key+1) gamma = U*ord_0(k_d).                      (4)

Equations (3)-(4) are compatible lower/divisibility constraints. They do not
supply the missing universal UPPER bound on `gamma`, nor do they imply (1).
The pure-right-edge specialization `gamma=V` likewise gives a lower bound on
`V`, not a contradiction with arbitrary `U<V`.

## 5. Route decision

**PIVOT.** Do not spend another iteration comparing the two resonance lists
without a new source/key attachment theorem. The more promising common object
is the algebraic terminal eigenfunction extension from R12-04: its explicit
affine branch is transverse to the polynomial Keller frame, while the R12-01
stable-order theorem says any finite order carrying the transverse connection
must lose that ramification. The next attack is therefore to construct, or
falsify, the required finite full-frame lattice directly from the complete
marked source system.
