# A successful formal quantum lift that does not prove inversion

9 September 2026. Author derivation, not independently reviewed. This is a
screening result: formal quantum lifting is NOT one of the three retained
terminal strategies. No finite hbar-algebraization or JC2 theorem is claimed.

## 1. Exact all-order statement

Let k have characteristic zero and P,Q in k[x,y] satisfy {P,Q}=1, with
{a,b}=a_x b_y-a_y b_x. On k[x,y][[h]] use the Moyal product

    a star b = sum_(n>=0) h^n/(2^n n!) sum_(j=0)^n
               (-1)^j binom(n,j) (d_x^(n-j)d_y^j a)
                                 (d_x^j d_y^(n-j) b).

This has [x,y]_star=h. For polynomial entries each individual product is
finite, and the product extends coefficientwise in h. Associativity follows
by applying the same commuting exponential bidifferential operators to a
triple tensor product. No global coordinate inverse is used to define it.

There exist P_h=P+sum_(r>=1)h^(2r)p_r and Q_h=Q+sum_(r>=1)h^(2r)q_r, with
EVERY p_r,q_r a polynomial in the original x,y, such that

    [P_h,Q_h]_star=h.

Proof. Suppose the normalized commutator is 1+h^(2r)R+O(h^(2r+2)). Only even
powers occur because the entries are h-even and the star commutator is odd.
Choose the polynomial A=-integral R dx (zero x-integration constant) and set

    p_r=A P_x,        q_r=A Q_x.

The coefficient change is

    {A P_x,Q}+{P,A Q_x}
     = A_x {P,Q}+A d_x{P,Q}
     = A_x=-R.

All earlier powers remain unchanged. Induction gives an exact h-adic pair.
Polynomial integration uses characteristic zero. This is an all-order formal
existence proof, not evidence from finitely many computed orders. It provides
no bound on degrees in x,y and no termination in h.

## 2. Why this success is not the desired abstract breakthrough

The pair defines a continuous k[[h]]-endomorphism Phi of the h-adically
completed Weyl algebra, viewed through Moyal symbols. Its reduction modulo h
is substitution x->P,y->Q. That classical substitution is injective: a
nonzero Jacobian makes P,Q algebraically independent. Taking the first
nonzero h-coefficient proves that Phi is injective as well.

But the precise assertion is

    Phi is an h-adic algebra automorphism
        iff k[P,Q]=k[x,y].

One implication is reduction modulo h. For the other, if the classical map
is bijective, lift the inverse coefficient by coefficient; h-adic completeness
and bijectivity at order zero supply a continuous inverse. The coefficients
of that inverse are polynomials because the classical inverse is polynomial.
Thus formal quantum AUTOMORPHY still contains exactly the classical inverse
obligation. Formal quantum EXISTENCE has added no independent restriction.

No Dixmier theorem is assumed, and an implication JC2=>DC1 is not reversed.
Nor can an h-adic infinite series be specialized at h=1 as though it were a
polynomial. A finite algebraic lift plus an independently proved inverse
descent theorem would be a different, still-open route; it was not obtained.
Kontsevich's formal deformation-quantization theorem [K] is background, not a
source of polynomial algebraization for this argument.

## 3. Exact calibrations

Take P=x+y^3 and Q=y+P^3. Then {P,Q}=1 but

    [P,Q]_star/h = 1-(3/2)h^2.

The finite correction

    Q_h=Q+(3/2)h^2 y,      P_h=P

gives [P_h,Q_h]_star=h exactly. This is an actual nonzero correction and is
checked by the full finite Moyal formula, not just by its first bracket.
It is also Q_h=y+P star P star P, consistent with the shear construction.

Conversely, even the identity classical map has a nonterminating CHOSEN lift

    P_h=x/(1-h),       Q_h=(1-h)y,

read in the h-adic ring. Their commutator is h. This does not disprove the
existence of a finite lift (x,y is one); it disproves automatic termination
of an unrestricted formal choice. A method relying only on formal cohomology
vanishing cannot distinguish these choices.

## 4. A separate categorical falsifier

Let M=k[t,t^-1] with the algebraic connection

    nabla=d/dt + (1/2)/t.

It is a nonzero rank-one regular-singular D-module with monodromy -1. On the
Laurent basis, nabla(t^n)=(n+1/2)t^(n-1), a bijection, with inverse

    t^n -> t^(n+1)/(n+3/2).

Its algebraic de Rham complex is acyclic. Tensoring with the trivial polynomial
connection in a second variable gives a nonzero holonomic, finite-monodromy
regular-singular object on the affine plane with acyclic total de Rham
complex. Thus holonomicity, finite monodromy and vanishing de Rham cohomology
do not supply abstract object-vanishing. The tensor statement follows from
the explicit contraction in the Laurent variable and the usual polynomial
Poincare contraction in the other.

This module is not the particular unital polynomial algebra object attached
to a hypothetical plane map. Its role is to refute the categorical inference
without that additional multiplicative/global structure, not to refute JC2.
