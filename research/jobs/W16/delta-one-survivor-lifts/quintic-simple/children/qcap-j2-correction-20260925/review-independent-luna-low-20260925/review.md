# Independent review: corrected quintic-simple Q cap and J2 gate

**Disposition: PASS WITH SCOPE.** I found no invalid bridge in the stated coefficient-order Q-cap implication, corrected same-pair J2 equation, or necessary root-divisibility gate, under the packet's selected-carrier assumptions. The result is conditional and does not establish that the globally forced polynomial `G2` satisfies the gate.

## Reconstructed Q-cap implication

Since `D=p+q-2` and the selected parameters give `D>2`, the identity `B^h-lambda*A^k=z^D G` identifies the coefficients of degrees 0, 1, and 2 of `B^h` and `lambda*A^k`. With nonzero leading coefficients, formal expansion (equivalently, logarithmic coefficient comparison) yields

`B1/B0=(k/h)(A1/A0)` and

`B2/B0=(k/h)(A2/A0)+binom(k/h,2)(A1/A0)^2`.

The stated P cap gives `a2=2a1-a0`, hence the relative `1/s` terms of `A1/A0` and `A2/A0` are respectively `e` and `2e`, where `e=a1-a0`. Substitution and `q/p=k/h` give the stated Q ratios because

`(k/h) binom(p,2) + binom(k/h,2) p^2 = binom(q,2)`.

In particular, R1 gives `b1=b0+e`; the relative next coefficient required by the literal Q top cap is `2b1-b0=b0+2e`, which is exactly the one supplied by R2. Thus this is a uniform implication at the asserted coefficient order, for every parameter choice in the specified carrier where the caps and coefficient identity hold. It makes no claim about higher coefficients or J2.

## Reconstructed J2 equation and root gate

For the coefficient law `E_m=h*kappa*[z^(m-1)]B^(h-1)`, direct expansion gives

`[z]B^(h-1)=(h-1)B0^(h-2)B1`.

Therefore the m=2 right side is `h(h-1)kappa B0^(h-2)B1`; the correction is required for h>2 and agrees with the prior expression when h=2. Moving the non-G2 terms to the residual gives exactly the packet's `F2_correct=N2-h(h-1)kappa B0^(h-2)B1`.

With `A0=alpha*rho^(p/2)` and `W=rho^((w-2)/2)`, the G2 portion is

`(w-2)A0'G2-pA0G2' = -p A0 W (G2/W)'`.

Consequently J2 implies `(G2/W)'=F2_correct/(p A0 W)`. At a root of `rho` of multiplicity `m`, polynomial `G2` makes `G2/W` have pole order at most `m(w-2)/2`, so its derivative has pole order at most `m(w-2)/2+1`. The denominator `A0 W` has zero order `m(p+w-2)/2`. Hence necessarily `ord_root(F2_correct) >= mp/2-1`. Taking `m=5` at `a` and `m=1` at `b` yields exactly `(s-a)^(5p/2-1)(s-b)^(p/2-1) | F2_correct`. Since `d` is even, `p=dh` is even and these exponents are integers. This is a necessary local gate; it does not by itself establish existence of a polynomial `G2` satisfying J2.

## Verifier and boundary

I independently checked all four frozen hashes against `freeze.json` and ran the adjacent verifier. It passed its stated exact symbolic factor checks and delegated earlier Q-cap sample/mutated-control rerun. Those finite checks are consistency evidence; the derivations above supply the uniform algebra and local valuation argument. The verifier does not demonstrate the globally forced `G2` satisfies J2.

Boundary: selected `q_chart=1,n=3,beta=s`, two-root `rho=(s-a)^5(s-b)`, `a!=b`, even `d>=4`, coprime `h,k>=2`, original marked coordinate, and the stated same-pair `kappa!=0` condition. No root is set equal to `s=0`. No full pair, uniform obstruction, later-row result, source/chart admission, or W16/JC2 conclusion follows. The first unresolved implication is whether the forced `G2=[z^(D+2)](B^h-lambda*A^k)` meets this corrected J2 equation (in particular, its necessary divisibility gate).
