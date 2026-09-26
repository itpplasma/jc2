# The coefficient-curve differential obstruction

22 September 2026.  DISCOVER/FALSIFY packet at base
`f6a32fc40fafbd32a2098e8617a653afc511c728`.  This is a reusable
necessary criterion, not an A1 closure or an integrality theorem.

## 1. One-place/differential lemma

Let `C` be an irreducible affine curve over `C`, let `nu:Ctilde -> C` be
its normalization, and let `omega` be a rational differential on `Ctilde`.
Suppose a nonconstant polynomial coefficient curve

    f:A1_x -> C

lifts to `Ctilde` and satisfies

    f^* omega = kappa dx,       kappa in C*.

Assume also that every rational function used as an affine coordinate of
`C` pulls back to a polynomial in `x` (as it does for the depressed
coefficients of an original polynomial source).  Then:

1. the smooth completion of `Ctilde` is `P1`;
2. `Ctilde` is `A1` and has exactly one place at infinity;
3. the extension of `f` to smooth completions has degree one;
4. `omega` has no finite zero or pole and has a double pole at the unique
   point at infinity.

Consequently, after an affine coordinate `s` on `Ctilde=A1`,

    omega=lambda ds,  lambda in C*,

and every normalized coefficient is a polynomial in `s`, while `s` is an
affine-linear function of the original source coordinate `x`.

### Proof

Polynomiality of all affine coordinate functions extends `f` to a map
`fbar:P1_x -> Cbar`, where `Cbar` is the smooth completion of `Ctilde`, and
the inverse image of `Cbar-Ctilde` is contained in `infinity`.  Since `f` is
nonconstant, `fbar` is finite and surjective.  Thus `Cbar` has genus zero
and there is a unique point of `Cbar-Ctilde`.

For a point `p` of `P1`, with ramification index `e` over `Q=fbar(p)`, the
order formula for differentials is

    ord_p(fbar^*omega)=e ord_Q(omega)+(e-1).

At every finite `p`, the left side is zero.  Hence
`e(ord_Q(omega)+1)=1`, so `e=1` and `ord_Q(omega)=0`.  At infinity the left
side is `-2`; hence `e(ord_Q(omega)+1)=-1`, so again `e=1` and now
`ord_Q(omega)=-2`.  There is no ramification anywhere.  Riemann--Hurwitz
(or the absence of ramification for a finite map `P1 -> P1`) gives degree
one.  The final coordinate statement follows because a differential on
`P1` with divisor `-2 infinity` is a nonzero constant multiple of `ds`.

This lemma is the intrinsic version of the AR46 Pell argument.  A
coefficient curve with two places at infinity is impossible, but one place
is not enough: its Jacobian differential must have precisely the displayed
divisor.

## 2. How the form arises from the exact Magnus/Jacobian equations

After a generic linear source choice, write the original source polynomials
as monic polynomials in `y` over `C[x]`, and depress the first one by the
polynomial source change

    t=y+a_(d-1)(x)/d.

All depressed coefficients remain in `C[x]`.  For a fixed degree pair and
fixed Magnus parameters, expanding the exact Magnus form of the second
coordinate gives algebraic positive-power Jacobian equations among these
coefficients.  The constant coefficient of the exact Jacobian is linear in
their derivatives.  If these equations cut out a one-dimensional
irreducible component and that linear expression descends to its
normalization, write the resulting rational 1-form as `omega`.
The original Keller equation is exactly

    f^*omega=kappa dx.

Thus the lemma uses both pieces that the finite-jet controls omit: all
positive-power coefficient identities and the exact constant Jacobian
differential.  It does not replace them with arbitrary Laurent data.

## 3. Exact quartic/sextic hostile control

In the monic AR46 odd residual, set the fifth-power parameter `alpha=0`,
the third-power parameter `gamma=1`, the isolated-linear parameter
`epsilon=0`, and the two constants `I=K=0`.  With
`v=p^2-4r`, equations (10.2) become

    I=24v(q+1)-12p^2=0,
    K=3v^2-24pq^2-24pq=0.

Their constraint curve contains the entire line

    p=0, v=0, q arbitrary.

So neither polynomial coefficient regularity nor the algebraic coupled
coefficient equations forces a parameter-independent eliminant: there is a
literal polynomial `A1` component.  But (10.3) restricts on this line to

    omega=-(3/4)q(q+1) dq.

It has finite zeros at `q=0,-1` and a pole of order four at infinity, so the
lemma excludes a nonconstant polynomial parametrization with nonzero
constant Jacobian.  Directly, `q(x)(q(x)+1)q'(x)=constant !=0` has no
nonconstant polynomial solution.

`check_exact.py` recomputes the elimination factor and the restricted
differential over `Q`; it is a check of this hostile control only.

## 4. Exact scope and remaining gap

This gives a general pole-at-infinity test for every one-dimensional
coefficient-constraint component.  To finish the proposed universal route
one must still prove, for every residual composite-gcd component of the full
Magnus equations, either that its normalization is not `A1`, or that its
Jacobian form does not have divisor `-2 infinity`, or that the resulting
affine-line component induces a lawful target degree descent.

That classification is essentially the unresolved content: the one-sided
source property alone cannot supply it, because generic monicization and
polynomial depression give that property for every hypothetical polynomial
Keller pair.  The lemma therefore sharpens the target without claiming that
one-sidedness by itself closes A1.
