# Independent review: E2 minimal valuation

Status: **PASS WITH SCOPE**

Reviewed the continuation frozen at base `6e35546e9a7f8ddf790db44a454f2db52398d515`. That commit exists and is an ancestor of the observed checkout. The candidate result and patch hashes match its freeze. The exact parent result and its independent review, and the frozen `offline-next-20260925` result/freeze, match the candidate freeze's input hashes.

## Coefficient and valuation audit

For the stipulated simple-root profile with `h=2,k=3`, `L=1`, `d=2m>=6`, the leading orders are `ord(A0)=2m`, `ord(B0)=3m`, `ord(G0)=m+1`; `p=4m`, `w=2m+2`, and `D=10m-2`. Thus the stated `R1`, `E1`, and `E2` are available exact rows of the same finite arrays. The prior parent bound specializes to `v=ord_a(A1)>=m-1` (with `v=+infinity` when `A1=0`).

Assume the only excluded case `v=m-1`, and write `A1=a1*x^(m-1)+O(x^m)`, `a1!=0`, where `x=s-a` is used only for local orders. `R1` gives `B1=(3/2)B0*A1/A0`, hence `ord(B1)=2m-1`. The parent's exact `E1` parameterization gives

`G1=G0*((m+1)/(2m))*A1/A0 + (eta/sigma)*G0`.

The first summand has order zero and leading coefficient `g*=gamma*(m+1)*a1/(2m*alpha) != 0`; the second has order `m+1`. Hence `G1=g*+O(x)` and `G1` is a polynomial because it is a coefficient of the finite polynomial array.

In `E2`, term orders are as follows under this supposition. `(w-2)A0'G2` and `pA0G2'` have order at least `2m-1`; `(w-1)A1'G1` has exact order `m-2` and leading coefficient `(2m+1)(m-1)a1*g*`, which is nonzero; `(p-1)A1G1'` has order at least `m-1` (or is zero); `wA2'G0` and `(p-2)A2G0'` have order at least `m`; and `2*kappa*B1` has order `2m-1` (or higher if its scalar vanishes). These lower bounds use polynomiality of `A2,G2,G1` in `s`; in particular derivatives of polynomial coefficients have no negative orders. Since `m>=3`, `m-2 < m-1`, so the displayed `A1'G1` term is the unique term of least order and cannot cancel. This contradicts `E2=0`.

The conclusion is exactly the stated valuation improvement: `v>=m`, or `A1=0`. The coefficient is unique and nonzero because `w-1=2m+1`, `m-1` and `a1` are nonzero, and `g*!=0`. The contradiction actually does not use `kappa!=0`; the candidate correctly notes this while keeping its application inside that stipulated carrier.

## Same-array and boundary

The `R1/E1` identities are applied to the same `A,B,G` arrays, and the `E2` equation uses their actual next coefficients. Polynomiality is essential for the nonnegative-order bounds on `A2,G2` and `G1'`; it is guaranteed by the finite polynomial setup. No membership equation is changed to the local coordinate `x`: the marked coordinate remains `s`. The complete power, Jacobian, and membership rows remain necessary constraints on one pair, but this argument uses only a necessary subset and does not purport to solve or exclude the full array.

Pass applies only to the conditional selected `q_chart=1,n=3,beta=s` simple-root resonant profile `(h,k)=(2,3)`, even `d>=6`, with one unchanged pair. It removes `v=m-1` only. It leaves `v>=m`, including `A1=0`, and supplies neither a full-array obstruction nor a compatible full array. No broader source/chart or W16 conclusion follows.
