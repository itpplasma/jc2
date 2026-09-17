# Angular residue bridge: the rational source scalar already sees g0, but not its constant lift

Date: 2026-09-16. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.

This note tests a possible shortcut to the R12-04 scalar-globalization target.
The shortcut is partly correct: the exact rational source scalar `W(y)/y`
has the same terminal residue as the algebraic logarithmic scalar
`W(Yhat)/Yhat`.  Consequently the polynomial `g0` descends from the auxiliary
`z`-line to the actual terminal residue field of the original source.

That statement is not yet rational globalization.  The descended residue
field is strictly larger than the invariant residue field in the terminal
nontrivial cover, and the cyclic arithmetic obtained from `g0` is exactly the
already-known deck/passport arithmetic rather than a new contradiction.

Universal H10 remains open.

## 1. Setup

Use the terminal chart and exact source

    x=A(t)+z*t^R,      y=t^-H,
    R-H=(m+n)D,
    P=h(z)t^(mD)+lower,
    Q=k(z)t^(nD)+lower,
    D*(n*h'*k-m*h*k')=-H*kappa.                       (1)

Choose integers `a,b` with

    a*m+b*n=1.

As in R12-04 put

    V=mP partial_P+nQ partial_Q,
    W=-bP partial_P+aQ partial_Q.                       (2)

The source-frame definitions give

    partial_P(y)=-Q_x/kappa,
    partial_Q(y)= P_x/kappa.

Therefore the following is an element of the ORIGINAL rational source field
`L=C(x,y)`:

    g_raw:=W(y)/y
      =(b*P*Q_x+a*Q*P_x)/(kappa*y).                    (3)

The algebraic terminal logarithmic scalar of R12-04 is

    ghat=W(Yhat)/Yhat=g0(Z),
    g0(z)=(a*h'*k+b*h*k')/kappa.                       (4)

## 2. Exact leading-residue bridge

### Theorem R12-AR1

At the terminal valuation,

    res(g_raw)=g0(z).                                   (5)

**Proof.** Since `y=t^-H`, holding `y` fixed is the same as holding `t`
fixed on the auxiliary chart.  From `x=A(t)+z*t^R`,

    partial_x=t^-R partial_z.

Hence

    P_x=h'(z)t^(mD-R)+lower,
    Q_x=k'(z)t^(nD-R)+lower.

Substituting in (3), the leading t exponent is

    (m+n)D-R+H=0

by (1).  Its coefficient is exactly

    (b*h*k'+a*k*h')/kappa=g0(z).

All other terms have strictly positive terminal tau order. QED.

Thus the formal V-constant and an actual rational source function have the
same angular leading term.  This is stronger than a comparison of unrelated
local germs: both use the same embedded original field and terminal chart.

## 3. Consequence for the actual residue cover

Use the exact auxiliary deck analysis of R12-08.  Let

    u=z+A_R

be its translated residue coordinate and let `q` be the residue-cover degree.
The normalized terminal valuation of the ORIGINAL source field has residue
field

    kappa(nu)=C(u^q).                                    (6)

### Corollary R12-AR2

One has

    g0(z) in C(u^q).                                     (7)

Equivalently, for every q-th root of unity omega,

    g0(omega*u-A_R)=g0(u-A_R).                          (8)

**Proof.** `g_raw` belongs to `L`; therefore its residue belongs to the
residue field (6).  Apply Theorem R12-AR1. QED.

This is a genuine descent statement supplied by original source rationality,
not by treating an auxiliary z-root as a source function.

It is nevertheless weaker than the scalar-globalization target.  Under the
closed invariant-field input used by Sol/R12-04,

    L^V=C(zeta)

and its terminal residue is `C(psi)`, where `psi=k^m/h^n`.  The inclusion is
in general strict:

    C(psi) subsetneq C(u^q) subset C(z).                (9)

R12-08 gives `[C(u^q):C(psi)]=mnE/q>=mE>=2` on the terminal state.  Thus (7)
does not put `g0` into the residue field of a GLOBAL V-constant.

## 4. Two-value factorization of the descended scalar

Put `c=H/D`.  Solve the Wronskian equation in (1) together with (4).  The
matrix

    [ n  -m ]
    [ a   b ]

has determinant `nb+ma=1`.  Therefore

    h'*k=kappa*(m*g0-b*c),
    h*k'=kappa*(n*g0+a*c).                              (10)

Define

    chi=(m*n/c)*(g0+a*c/n).                             (11)

Then exactly

    chi= m*h*k'/(c*kappa),
    1-chi= -n*k*h'/(c*kappa).                          (12)

Consequences:

- every root of h lies over `chi=0`;
- every root of k lies over `chi=1`;
- `deg chi=(m+n)E-1`, with nonzero leading coefficient;
- by (7), `chi` also belongs to `C(u^q)`.

No root separation beyond the squarefreeness already forced by the nonzero
Wronskian has been assumed.

## 5. The cyclic arithmetic is recovered, not strengthened

Assume `q>1`.  The point `u=0` is fixed by the cyclic residue action.  The
invariant rational function `psi` has local degree divisible by q at that
point.  If `u=0` were neither a root of h nor a root of k, (1) would give
`psi'(0)!=0`, so its local degree would be one, contradiction.  Hence the
fixed point is a root of h or k.

Because h,k are squarefree:

- if the fixed point is a root of h, the local degree of psi is n, hence
  `q|n`;
- if it is a root of k, the local degree is m, hence `q|m`.

At infinity, invariance gives

    q | ((m+n)E-1).                                     (13)

Combining these produces exactly the two alternatives

    q | gcd(n,mE-1),
    or
    q | gcd(m,nE-1),                                    (14)

up to swapping the labels of the 0/infinity fibres.  This is the arithmetic
restriction already proved independently in R12-08.

The factorization (12) explains the same fact at the polynomial level.  If
u=0 is, for example, a simple h-root, invariance of chi forces the remaining
factor k' to vanish there to order q-1; equivalently k is a polynomial in
u^q to first allowed character.  This is precisely the cyclic quotient
structure, not an exclusion of it.

### Explicit nontrivial control

For

    h=u^2+A,
    k=u^3+(3A/2)u,
    m=2, n=3,

one has

    3h'k-2hk'=-3A^2,

and both `psi=k^2/h^3` and `g0` are invariant under `u->-u`.  Thus q=2 is a
real contact symmetry satisfying (7), (10)-(14).  It is not a full H9 source
state, but it prevents treating the new residue descent as a universal q=1
theorem.

## 6. Why equal residue is not scalar globalization

The exact R12-04 identity is

    ghat=g0(Z),              V(ghat)=0,                 (15)

whereas the rational source scalar satisfies

    V(g_raw)=-c*W(K/y).                                  (16)

Equation (5) says their difference has positive terminal order.  It does not
say the difference vanishes.  Correcting `g_raw` to a V-constant is the
unique formal radial recursion, and the missing integration constant is
exactly the algebraic branch `g0(Z)`.

The auxiliary constant cover has genuine affine ramification over
`Q^m-Lambda P^n=0`; this permits the V-constant lift to be algebraic but not
rational even though its leading residue is represented by a rational source
function.  Taking a trace or norm would descend to L, but averages the angular
branches and lands in `C(psi)`, destroying the single-branch mixed-fibre data
which supplies Sol's contradiction.

Therefore the following inference is invalid:

    rational g_raw + res(g_raw)=res(ghat)
      => ghat in L.                                      (17)

The new exact bridge is instead

    complete source rationality
      => g0 in C(u^q),                                   (18)

while the terminal contradiction would follow from the strictly stronger

    complete marked system
      => g0 in C(psi).                                   (19)

Equivalently, the missing theorem must kill the nontrivial residue extension
`C(u^q)/C(psi)` for this V-constant, not merely descend from C(z) to the
original source residue field.

## 7. Verification

Predictions were committed first.  The exact checker
`check_angular_residue_bridge.py` uses the q=2 family above with multiple
centres and source scalings and reports

    2160 PASS, 0 FAIL.

It checks the Wronskian, (5), (10)-(12) and cyclic invariance.  The written
proofs are universal at their stated scopes; the controls do not constitute a
universal H9/H10 computation.

## Status

**FOLLOW THROUGH.**  The branch-sensitive residue has been descended as far
as original source rationality alone permits.  Universal H10 is now reduced,
along this route, to forcing the descended angular scalar from the original
residue field into the smaller invariant residue field.  No such mark theorem
is asserted here.
