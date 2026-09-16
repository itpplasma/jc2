# Angular translation gauge and the eigenfunction-relevant source class

Date: 2026-09-16.
Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: **AUTHOR PROOF; independent review pending.**

The source-class/Hamiltonian normal form contains one constant angular
coordinate at every radial order.  This note separates their geometric role.
Except for the logarithmic row `j=S`, they form an exact Hamiltonian contact-side
gauge which does not change the radial straightening coordinate.  Note 006 has
already killed the `j=S` member by the original polynomial-descent flux mark.
Therefore these constant angular modes are irrelevant to rationality of the
terminal eigenfunction `T^-H`.  They are NOT deleted from the literal H9/U1
mark ideal unless all marks are transported through the gauge.

## 1. The contact-side angular translation subgroup

Let the straightened contact coordinates carry

    Omega=C*T^(S-1) dZ wedge dT,   C in A^*,            (1)

where `A` is an arbitrary commutative Q-algebra.  For a formal series

    c(T^-1)=sum_(j>=1) c_j T^-j                            (2)

put

    tau_c(Z,T)=(Z+c(T^-1),T).                            (3)

Then

    tau_c^* Omega
      =C*T^(S-1)(dZ+c'(T^-1)d(T^-1)) wedge dT
      =Omega.                                             (4)

The extra differential is a multiple of `dT` and wedges to zero.  Thus every
such translation is an exact weighted symplectomorphism up to its possible
Laurent flux class.  It leaves `T`, and hence `T^-H`, **exactly unchanged**.

Its infinitesimal contraction with (1) is

    i_X Omega=C*T^(S-1)c(T^-1)dT
             =sum_(j>=1) C*c_j*T^(S-j-1)dT.             (5)

For `j!=S`, the `j`th term is

    d( C*c_j*T^(S-j)/(S-j) ).                           (6)

For `j=S` it is

    C*c_S*dT/T,                                         (7)

which is the unique Laurent logarithmic cohomology class.  Therefore `tau_c`
is an exact Hamiltonian formal transformation exactly when `c_S=0`.

This is the finite-transformation version of note 007's first-row calculation.
No linearization is used in (3)--(7).

## 2. Unique zero-constant gauge for every straightening

Let

    Z=z+sum_(r>=1) A_r(z)t^-r,
    T=t*(1+sum_(r>=1) B_r(z)t^-r)                       (8)

be the unique formal straightening of note 007.  Compose on the CONTACT side
with (3):

    Zbar=Z+c(T^-1),  Tbar=T.                            (9)

**Theorem 16 (angular zero-constant gauge).** There is a unique sequence
`c_r in A` such that

    [z^0 t^-r](Zbar-z)=0          for every r>=1.       (10)

At order `r`, `c_r` enters (10) with coefficient one, while `c_j`, `j<r`,
contribute only already determined quantities through the expansion of
`T^-j`.  Hence the gauge is triangular, defined over `A`, and commutes with
arbitrary base change.  The radial coordinate is unchanged identically:

    Tbar=T.                                             (11)

**Proof.** Since `T=t(1+O(t^-1))`, one has

    T^-r=t^-r+O(t^(-r-1)).                              (12)

Therefore the coefficient of `t^-r` in `c(T^-1)` is `c_r` plus a polynomial
in `c_1,...,c_(r-1)` and the already fixed coefficients of `T`.  Its
`z^0` coefficient has the same form because every `c_j` is scalar in `z`.
Choose the unique `c_r` canceling the current constant coefficient of `Z-z`.
Induction gives (10) at all orders.  No division is used.  Equation (11) is
part of the definition (9). QED.

If the straightening obeys the complete polynomial-descent source system,
note 006 proves that its total logarithmic flux is zero.  In the factorization
of note 007, the only contact-side translation capable of carrying that flux
is precisely the `T^-S` term (7).  Thus the zero-flux straightening may be put
in the gauge (10) using an **exact Hamiltonian** angular translation: the
required coefficient `c_S` is zero after the row-S flux equation is imposed.
Equivalently, if one first constructs the purely algebraic zero-constant gauge,
its `c_S` records exactly the contact-side translation part of the flux and is
fixed by the descent equation rather than treated as a free gauge parameter.

## 3. Consequence for the terminal eigenfunction

By note 008,

    Yhat=T^-H.                                          (13)

Equations (9),(11) imply

    Yhat(Zbar,Tbar)=Yhat(Z,T).                          (14)

Hence every constant angular source-class coordinate at `j!=S` can be removed
from the **eigenfunction globalization problem** without changing the object
whose rationality is being tested.  The row-S constant was already removed by
the literal polynomial-descent flux equation.

This yields a smaller faithful formulation of the missing globalization
producer:

> after putting the unique formal straightening in zero-constant angular
> gauge, prove from the transported complete finite original-image, both
> endpoint, deck/root and tail marks that `T^-H` (or R12-04's logarithmic
> scalar) belongs to the original field.

Only nonconstant angular modes can influence `T` after this gauge.

## 4. Scope boundary for H9/H10

The original polynomial-image and endpoint equations are equations in the
original chart variables.  They need not be invariant under (3).  Therefore
Theorem 16 does **not** permit one simply to erase the constant coordinates
from the literal H9 incidence ideal.  If the gauge is used for saturation,
every mark must be rewritten by the explicit substitution (9), exactly as in
note 005's cap-preserving eliminations.

For the narrower rational-globalization problem no such loss occurs, because
`T^-H` is invariant under the gauge itself.  The theorem therefore removes a
large family of formal freedoms from the object-level globalization question
without making an illicit quotient of the marked coefficient scheme.

The remaining modes are the nonconstant Hamiltonian coordinates (including
the finite R12-15 response resonances after source-coordinate normalization),
high quotient/escape data, and the global endpoint/image equations that may or
may not force their radial component to descend.
