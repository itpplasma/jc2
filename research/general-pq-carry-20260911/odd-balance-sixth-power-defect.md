# Odd balance orders force a sixth-power endpoint off the remainder defect

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This is a universal higher-jet consequence of the resultant/contact identity. It strengthens the cubic defect at every ODD balance order without computing a tuple-specific coefficient row.

## 1. Balanced square equation in the local finite algebra

Keep a primitive lambda=0 endpoint balance

    a=3rho,

with hatted factorization

    Nhat=x^rho U,
    Qhat=x^(2rho) Qbar,
    Rhat=x^(3rho) V,                                    (1)

where U,Qbar,V are polynomial and not all divisible by x. The square equation becomes

    **U^2=Hhat*Qbar+x^rho V.**                           (2)

Modulo the monic polynomial Hhat,

    **U^2=x^rho V.**                                    (3)

At x=0 write

    G=Hhat(0,w),
    r=V(0,w).                                             (4)

Fix a root lambda of G such that

    r(lambda)!=0.                                        (5)

Let H_lambda be the local Weierstrass factor of Hhat whose roots specialize to lambda, and put

    A=ord_(w-lambda) G=deg_w H_lambda.                   (6)

The finite local algebra

    S=C[[x]][w]/(H_lambda)                               (7)

has rank A over C[[x]]. Let S^nu be its normalization. Since C is algebraically closed, every branch of S^nu over x=0 has residue degree one. If its ramification index is e_i, then

    **sum_i e_i=A.**                                     (8)

## 2. Odd rho forces even ramification indices

In S^nu, equation (3) still holds. Condition (5) makes V a unit on every branch specializing to lambda. Therefore on such a branch

    2 v_i(U)=rho v_i(x)=rho e_i.                         (9)

If rho is odd, the left side is even, hence

    **2 | e_i**                                          (10)

for every i. Summing (10) and using (8),

    **2 | A.**                                           (11)

This conclusion is independent of how H_lambda splits after adjoining x-power roots; no generic separability or simple-root assumption is used.

More generally (9) says `2/gcd(2,rho)` divides every e_i; the new content is the odd-rho case.

## 3. Combine with the cubic defect

Outside the narrow balance resonance, `primitive-zero-lambda-balance-cube-defect.md` gives at every root of G not dividing r

    A=3B,                                                (12)

where B is the multiplicity of the same root in the leading q polynomial.

For odd rho, (11)-(12) imply

    **6 | A**                                            (13)

and consequently

    **2 | B.**                                           (14)

Thus every irreducible factor of G away from the zero set of r occurs with multiplicity divisible by six.

## 4. Global sixth-power defect factorization

Factor G over C and remove the largest sixth power. Equation (13) shows that every residual exponent is supported on the zeros of r. Therefore

    **G=S^6 E,**                                         (15)

where every irreducible factor of E divides r and its exponent may be chosen in `{1,2,3,4,5}`. Hence

    **E | rad(r)^5 | r^5**                               (16)

and

    **deg E<=5 deg r.**                                  (17)

Similarly q is a square away from r, and n has multiplicity divisible by four away from r, but (15)-(17) are the form needed for endpoint rigidity.

This is strictly stronger than the leading cube-defect theorem at odd balance orders.

## 5. Live beta5 consequences

For beta5,s14 the balance orders have `rho=a/3`.

- `a=3,rho=1` is already closed by its first square jet.
- `a=9,rho=3` is odd and nonresonant, with `deg r<=2`. Hence

      G=S^6 E,
      deg E<=10,
      supp(E) subset supp(r).                            (18)

  Since `deg G=20`, `deg E` is congruent to 20 modulo 6, so only

      **deg E in {2,8}**                                 (19)

  can occur.

- `a=15,rho=5` is also odd and nonresonant. Balance-degree quantization
  excludes the raw fixed `t^5` candidate from the leading remainder, so the
  same degree-two sixth-power model applies as at `rho=3`.

Thus odd beta5 balances are reduced to bounded sixth-power defects rather than another coefficient recursion.

## 6. Relation to the resultant-square contact identity

Taking norms of (3) over S/C[[x]] gives locally

    Norm(U)^2=x^(rho*A) Norm(V).                         (20)

When V is a unit this is exactly the local form of

    x^(rho*g) Res(Hhat,V)=Res(Hhat,U)^2.

The parity theorem is therefore the branchwise content of the resultant contact identity, not an unrelated condition.

## 7. Scope and next target

At roots of G which also divide r, V is not a unit and equation (9) acquires the valuation of V; those roots are precisely the bounded defect support and are intentionally retained.

The theorem does not close even balance orders, where x^rho already has an integral square root in the base valuation. It also does not by itself eliminate the bounded E.

The next universal target for odd balances is to combine the sixth-power defect (15) with the marked factor and the opposite-end Newton trichotomy. A proof that E must itself be a sixth power would contradict primitive G and close every odd nonresonant balance simultaneously.
