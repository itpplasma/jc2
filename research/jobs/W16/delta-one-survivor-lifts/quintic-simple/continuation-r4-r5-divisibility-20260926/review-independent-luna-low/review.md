# Independent Luna Low audit: R4/R5 continuation

**Verdict: PASS WITH SCOPE.** I independently checked the coefficient recurrences, the root valuations, and the same-array row assignments in the frozen result. The exact R4 and R5 claims are valid on the stated fixed gate locus, and the displayed fixture supports the stated rowwise survival. This does not establish a full coefficient array or pair.

## Validity

Writing `rho=(s-2)^5(s-5)`, the R4 solution has its only possible denominator in

`4 J^2(6 J^2-rho L)/rho^2`.

At `s=2`, if `r=ord_2(J)<=2`, the two summands inside the parentheses have unequal orders `2r<5`, so the numerator has order `4r<10`. If `r>=3`, it has order at least `2r+5>=11`. At `s=5`, `J(5)!=0` gives order zero for the numerator; if `(s-5)|J`, both factors give total order at least three. Thus polynomiality is equivalent to `(s-2)^3(s-5)|J`, with no cancellation exception at either marked root. The degree estimate for A4 follows from `deg(J)=10`, `deg(L)=14`, and `deg(rho)=6`; the rational term has degree at most 28 after polynomial division, matching its coefficient budget.

For R5, the obstruction is the fraction `M(4JM+3rho^2 B3)/(6rho^4)`, with `M=12J^2-rho L`. At a marked root of rho-order `m`, if `r+mu<2m`, then `4JM` has order `r+2mu`, strictly below the competing `rho^2 B3` order `2m`; after multiplication by M this is below `4m`, so no polynomial B3 removes the pole. If `r+mu>=2m`, `4JM/(3rho^2)` is locally regular, and choosing B3 to cancel it to order at least `max(0,2m-mu)` makes the fraction regular. The two jet conditions are independent by CRT, with combined modulus degree at most `10+2=12`; a representative of degree below 12 respects `deg(B3)<=18`. This proves the stated iff criterion for the fixed gate point.

For `J=(s-2)^3(s-5)s^6`, `ord_2(J)=3`, `ord_2(M)=5`, hence `ord_2(JM)=8<10=ord_2(rho^2)`. The leading `4JM` term cannot be canceled by any polynomial B3, so this is a valid R4 survivor obstructed at R5.

For the surviving family `J=rho S`, `deg(S)=4`, the displayed B3 has degree at most 18 and satisfies `4JM+3rho^2 B3=0`. The displayed A3/A4/A5 then solve R3/R4/R5; the A6/A7/A8, A9 and high coefficients give the claimed R18/R19/R20 while preserving R0-R2 and corrected J1/J2. The assignments respect the stated individual degree bounds. I checked the formulas algebraically and the verifier checks all indicated rows on one and the same array.

## Scope

The result is conditional on the fixed `(d,h,k,a,b)=(4,3,2,2,5)` corrected-J2/top-cap locus, selected carrier and marked coordinate described in the packet. It establishes exact narrowing through R5 and one nonempty same-array rowwise family satisfying R0-R5 and R18-R20. It leaves R6-R17, lower literal membership rows, both ordinary-t endpoints, and full-array existence or exclusion unresolved. No transfer to a source, profile-wide claim, W16 closure, or JC2 conclusion follows.

## Computation and provenance

The verifier passed with exact SymPy rational/polynomial arithmetic. I replayed `candidate.patch` against the frozen base in a temporary archive checkout; patch application succeeded and reproduced the frozen result and verifier hashes. The repository had unrelated pre-existing worktree changes; I did not modify or stage them. Hash and command details are in `provenance.json`.
