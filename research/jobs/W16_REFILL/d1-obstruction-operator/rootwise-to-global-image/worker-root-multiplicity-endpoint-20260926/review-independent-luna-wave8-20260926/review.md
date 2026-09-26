# Independent review: root multiplicity endpoint obstruction

Decision: **PASS WITH SCOPE** for the claimed fixed-profile same-array system over `C` with `d=1`, `p=2`, `q=3`, `deg(r)=3`, the displayed common polynomial arrays, and the retained nonzero endpoint.

Write `A0=alpha*r^2`, `B0=beta*r^3`, where `alpha,beta` are nonzero, and take all rows in the integral domain `C[s]`. From R0,

```text
beta^2*r^6 = lambda*alpha^3*r^6,
```

so cancellation of the nonzero polynomial `r^6` gives `lambda=beta^2/alpha^3`. R1 becomes `2*alpha*r^2*B1=3*beta*r^3*A1`; cancellation of `r^2` gives `B1=(3*beta/(2*alpha))*r*A1`.

Substituting both identities into R2 gives

```text
(9*beta^2/(4*alpha^2))*r^2*A1^2 + 2*beta*r^3*Y
 = (3*beta^2/alpha)*r^4*X + (3*beta^2/alpha^2)*r^2*A1^2.
```

Subtract the left `A1^2` term. The remaining coefficient is
`3*beta^2/alpha^2 - 9*beta^2/(4*alpha^2) = 3*beta^2/(4*alpha^2)`. Cancelling the common nonzero polynomial `2*beta*r^2` yields

```text
r*Y = (3*beta/(2*alpha))*r^2*X
       + (3*beta/(8*alpha^2))*A1^2.
```

The scalar multiplying `A1^2` is nonzero. Rearranging this polynomial identity shows `r` divides `A1^2` in `C[s]`.

For any root `a` of `r` with multiplicity `m` and `n=ord_a(A1)`, divisibility gives `2n >= m` (with `n=+infinity` if `A1` is zero). A cubic over `C` has either a simple root (multiplicity pattern `1+1+1` or `2+1`) or a triple root. At a simple root, `n>=1`, so `A1(a)=0` and `ord_a(A1^2/r)=2n-1>=1`. At a triple root, `n>=2`, so again `A1(a)=0` and `ord_a(A1^2/r)=2n-3>=1`. Since divisibility makes `A1^2/r` a polynomial, divide the displayed identity by `r` in the fraction field and evaluate the resulting polynomial identity: `Y=(3*beta/(2*alpha))*r*X +(3*beta/(8*alpha^2))*A1^2/r`. Both terms vanish at the selected root, hence `Y(a)=0`.

The retained endpoint at that same `a` is

```text
X'(a)*Y(a) - A1(a)*B3'(a) = kappa.
```

Its left side is zero, contradicting `kappa != 0`. No coefficient that may vanish at `a` is divided out. The only polynomial cancellations are of nonzero factors `r^6`, `r^2`, and `2*beta*r^2` in a domain; the scalar inversions use `alpha,beta != 0`. Dividing by `r` for the root evaluation is valid because `r | A1^2`, so the quotient is polynomial.

This verifies emptiness for the stated same-array fixed profile from R0--R2 and the retained endpoint alone. It makes no inference from separate local solutions and gives no transfer to other profiles, `q=1` or `q>1` source-cover claims, a global Keller-source statement, or singleton/multiple-prime conclusions. No invalid bridge was found within this scope.
