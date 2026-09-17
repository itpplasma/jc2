# Completion constants: exact local descent and a nontrivial cyclic control

Date: 2026-09-16. Status: **AUTHOR PROOF; independent review pending.**
This note corrects an important possible overstatement in the globalization
route. The canonical terminal eigenfunction already belongs to the completion
of the ORIGINAL source function field at the routed terminal valuation. The
remaining problem is not local algebraization, but descent of its completion
constant to the GLOBAL invariant field.

## 1. The formal eigenfunction lies in the source-field completion

Let `L=C(x,y)` be the original source field and let `nu` be the terminal
valuation selected by the reviewed H6/U1 route. R10-07 constructs the terminal
eigenfunction by successive corrections

    Y_N = y + H_1 + ... + H_N,

where every `H_j` is an actual rational/source-polynomial expression in `L`
and the terminal valuation of the remainder tends strictly to `+infinity`.
Therefore `(Y_N)` is a Cauchy sequence for `nu` and defines

    Yhat in Lhat_nu.                                     (1)

This is the same normalized formal solution as note 02 by the uniqueness of
the triangular `(V+c)` recurrence. Thus the finite algebraic construction of
note 02 does not place Yhat in a larger unrelated local field: its chosen
embedding lands in the actual completion `Lhat_nu`.

The same is true of

    ghat=W(Yhat)/Yhat=g0(Z),                             (2)

because W is a rational derivation of L and extends continuously to the
complete valued field on the domain where Yhat is nonzero.

## 2. Constants of the completed Euler field are residue constants

In the terminal chart, R10-07 gives

    V=(t/D) partial_t + N,                               (3)

where N strictly lowers the maximum radial degree. Equivalently in the
uniformizer `tau=t^-1`,

    V=-(tau/D) partial_tau + terms of strictly positive tau-order.   (4)

Let `f in Lhat_nu` satisfy `V(f)=0`. Write its first nonzero tau term as

    f=tau^r f_r + higher,

with `f_r` in the residue field `kappa(nu)`. Equation (4) gives the leading
coefficient `-(r/D)f_r`; hence r=0. Subtract the unique horizontal lift of
`f_0` and repeat. The same triangular recursion constructs, for every residue
constant, a unique V-constant lift. Therefore reduction induces an isomorphism
of fields

    (Lhat_nu)^V  ~=  kappa(nu).                         (5)

This is a purely local complete-field statement. It does NOT identify this
field with the global constant field `L^V`.

## 3. The R12-08 source residue field

Use the exact R12-08 local notation. Let

    s=gcd(H,{j>R : [t^j]A != 0}),
    i=gcd(s,R),
    q=s/i,

and let the terminal residue coordinate be

    u=(z+A_R)^q.                                        (6)

At that scope R12-08 identifies

    kappa(nu)=C(u),                                     (7)

while the target radial residue field is `C(psi)` and the residue extension
has degree `N/q`, where `N=mnE` is the angular degree.

Combining (2),(5),(7) proves the exact local descent statement

    g0(z) in C(u).                                      (8)

Thus the complete source-field completion forces the angular logarithmic
scalar through the local cyclic quotient. What Sol would need is the strictly
stronger global descent

    g0(z) in C(psi).                                    (9)

The missing bridge is therefore precisely

    completion constant compatible with every global source/endpoint mark
        => global V-constant.                           (10)

Local formal solvability alone cannot prove (10).

## 4. Cyclic form forced by local descent

Shift the finite cyclic centre to `s=z-z0` and let the residue deck action be

    s -> xi*s,       xi^q=1.                            (11)

Since `psi=k^m/h^n` is invariant, coprimality and UFD factorization give

    h=s^r H(s^q),
    k=s^t K(s^q)                                      (12)

for residue characters r,t modulo q. The constant Wronskian

    n h'k-m h k'=constant !=0                          (13)

forces

    r+t=1                                              (14)

as ordinary nonnegative integers after choosing the representatives appearing
in the polynomials. Consequently the logarithmic scalar

    g0=(a h'k+b h k')/kappa                            (15)

has character `r+t-1=0` and hence belongs to `C(s^q)=C(u)`, in agreement with
(8).

There are two endpoint cases:

    r=1,t=0:   q | (mE-1),  q | nE,
    r=0,t=1:   q | mE,      q | (nE-1).                (16)

Writing `u=s^q`, equation (13) becomes respectively

    n H K + q u(n H'K-m H K') = constant,              (17a)

or

    -m H K + q u(n H'K-m H K') = constant.             (17b)

These are the quotient Wronskian equations behind the arithmetic alternatives
recorded in R12-08.

## 5. Exact nontrivial control

Local cyclic descent is genuinely possible. Take

    m=2, n=3, E=2, q=3,
    h=s(s^3+1)=s^4+s,
    k=s^6+(3/2)s^3+3/8.                                (18)

A direct differentiation gives

    3 h' k - 2 h k' = 9/8.                             (19)

Thus the constant-Wronskian terminal face has a nontrivial q=3 cyclic quotient,
and every invariant angular scalar lies in `C(s^3)`. The target invariant
`psi=k^2/h^3` has degree `N=12`, so `C(s^3)/C(psi)` still has degree `N/q=4`.
There is no local reason for an invariant scalar in `C(s^3)` to lie in
`C(psi)`.

This is an exact countercontrol to the shortcut

    "formal/source-completion constant => global target invariant".

It is not claimed to satisfy the complete global H6/U1 marked polynomial
system. Its role is to prove that the missing implication (10) must use global
marks/gluing, not only the local cyclic source geometry.

## 6. Updated globalization target

The strongest currently justified chain is

    complete marked source system
      => Yhat in Lhat_nu
      => ghat=g0(Z) in (Lhat_nu)^V ~= C(u).

The terminal contradiction would follow from the single additional global
step

    ghat in L^V=C(zeta),                                (20)

because reduction would imply `g0 in C(psi)`, contradicting the independently
reviewed R12-05 same-fibre pole/unit theorem.

Hence future work should target a global gluing theorem for the one-dimensional
V-horizontal line, or an equivalent finite transition/monodromy statement.
Re-solving the radial recurrence, proving algebraicity again, or using only the
local deck quotient cannot close the bridge.
