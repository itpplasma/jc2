# Balanced square core has a global spectral Kummer class

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This packages the higher-band resultant-contact parity into an exact function-field statement. At every balance order the Euclidean remainder defines a prescribed square class on the spectral curve `Hhat=0`. The result is global in x and w and does not require a fixed remainder or a tuple-specific next jet.

## 1. Balanced square equation

Keep a lambda=0 square-core balance

    a=3rho

and write

    Nhat=x^rho U,
    Qhat=x^(2rho) Qbar,
    Rhat=x^(3rho) V,                                    (1)

where U,Qbar,V are polynomials and not all divisible by x. The exact square equation

    Nhat^2=Hhat Qhat+Rhat

becomes

    **U^2=Hhat Qbar+x^rho V.**                           (2)

Let

    K=C(x),
    C_H: Hhat(x,w)=0

and let `K(C_H)` denote the total function field of an irreducible spectral component; the statements below apply componentwise when Hhat is reducible.

Modulo Hhat, equation (2) gives

    **U^2=x^rho V in K(C_H).**                           (3)

Thus the square class of V is completely prescribed by the base parameter x.

## 2. Even and odd balance orders

If rho is even, write rho=2m. Then (3) gives

    **V=(U/x^m)^2 in K(C_H).**                           (4)

So V is a square in the spectral function field.

If rho is odd, write rho=2m+1. Then

    **x V=(U/x^m)^2 in K(C_H).**                         (5)

So xV is a square.

Equivalently, for every discrete valuation v of the normalization of the spectral curve,

    **v(V) == rho*v(x)  (mod 2).**                       (6)

This includes valuations above x=0, x=infinity and every finite zero of V.

## 3. Branch-divisor interpretation

Equation (6) says that the odd part of the divisor of V on the normalized spectral curve is exactly the odd part of rho times the pullback of the base divisor of x.

Hence:

- for even rho, every zero and pole of V on the spectral normalization has even order;
- for odd rho, every valuation of V away from the zero/infinity fibers of x is even, while parity above those two fibers is prescribed by the ramification index of x.

Thus a zero of V lying over a finite nonzero x-value always has even intersection multiplicity with Hhat, for every balance order.

This is a global Kummer condition, not merely a parity statement about the total resultant.

## 4. Norm recovers the resultant-contact identity

Taking field norm in (3) gives

    Norm(U)^2=x^(rho*g) Norm(V),                         (7)

when Hhat is monic of degree g and the norms are interpreted componentwise with multiplicity. In polynomial form this is exactly

    **Res_w(Hhat,U)^2=x^(rho*g) Res_w(Hhat,V).**         (8)

Therefore `higher-band-resultant-square-contact.md` is the norm shadow of the stronger branchwise Kummer law (6).

In particular, the zero-resultant stratum is naturally retained: if Hhat and V share a component then the Kummer identity lives in the corresponding quotient/component and must be analyzed there rather than divided away.

## 5. Odd balance ramification parity

At a root of the endpoint polynomial G which is not a root of the leading remainder r, V is a unit. Equation (3) then gives on every branch above that root

    2v(U)=rho*v(x).

For odd rho the ramification index v(x) is even. This recovers `odd-balance-sixth-power-defect.md`: together with the cubic multiplicity law away from r, endpoint multiplicities become divisible by six.

Thus the sixth-power theorem is a local consequence of the global Kummer class.

## 6. Two-ended consequence

The same spectral function field contains the global polynomial V and the same base function x. Therefore (6) simultaneously constrains all finite points and both ends of the coefficient curve.

Combined with `two-ended-normal-defect-support.md` and `newton-valuation-endpoint-trichotomy.md`, a surviving balance must satisfy all of:

1. finite Laurent support of U/N between the zero and infinity endpoint cones;
2. the zero-end endpoint-order balance;
3. the infinity Newton endpoint trichotomy;
4. the global parity divisor condition (6).

This is the correct higher-band analogue of the earlier fixed hyperelliptic/Picard spectral obstruction, but the spectral curve Hhat now varies with x.

## 7. Conductor-headroom descent criterion

Let `A` be the coordinate ring of a reduced spectral component, `Atilde` its
normalization, and write the conductor in `Atilde` locally on the branches as

    conductor*Atilde = product_i t_i^(c_i) Atilde.       (9)

Set `W=U/x^floor(rho/2)` and `epsilon=rho mod 2`. In both cases (3) gives

    2 v_i(W)=epsilon*v_i(x)+v_i(V).                      (10)

Assume `W` is regular away from the conductor support and the endpoint fibres.
If, at every branch in those fibres,

    epsilon*v_i(x)+v_i(V) >= 2*c_i,                      (11)

then `v_i(W)>=c_i`, so `W` lies in the conductor ideal of `Atilde` and hence

    **W in A.**                                          (12)

This is the exact local repair needed to turn the spectral square class into
ambient descent. It is only conditional: the current reductions provide no
uniform upper bound on the conductor exponents `c_i`, and valuation bounds do
not encode the gluing conditions at a multi-branch singularity.

The two basic hostile singularities are explicit. For the cusp
`A=C[s^2,s^3]`, the conductor is `s^2*C[s]`; `W=s` has `W^2=s^2` but
`v_s(W)=1<2`, so it does not descend. For the node
`A=C[s^2-1,s(s^2-1)]`, `W=s` has `W^2=s^2` in `A` and is a unit on both
normalization branches, but its values at `s=1` and `s=-1` do not glue, so
`W` is not in `A`. On a zero-resultant component, `V=0` forces `U=0` and
this invariant becomes vacuous.

## 8. Scope and next target

The Kummer condition does not by itself make V a polynomial square in C[x,w]. A function can be a square on the spectral curve without being a square in the ambient polynomial ring. The obstruction is precisely the divisor/Picard data of the moving spectral normalization.

The next universal spectral target is therefore:

> show that, under the marked two-ended polynomial descent and the degree bounds on V, the square class (4) or (5) cannot occur on a nontrivial moving spectral curve Hhat; or reduce it to a bounded divisor class supported at the two endpoint fibers.

A success here would replace further next-jet coefficient calculations by a global divisor theorem.
