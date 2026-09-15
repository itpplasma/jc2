# R8-3 origin-order handoff

AUTHOR PROOF, unreviewed. Full corrected normalized scalar GGV, c=0,b!=0,
both leading roots, arbitrary complex mixed profiles and multiplicities.
Branch worker/r8-mixed-infinity-residual-astra-20260916; preceding
checkpoint 51f8c262851602d061761721ee443b4ee0f53aba.

New exclusion: if m!=0 and nu=ord_0 T>=2, then either nu=2 or
nu=2ell-1, ell=ord_0(q-m)>=2. Thus EVERY even-nu>=4 stratum is empty
on m!=0, with no root-count, reality, or fixed-degree assumption.
On the odd branch tau=ell*eta^2/[m^2(2ell-3)], eta=lc_0(q-m).
The resonant nu=2 branch explicitly retains q_2=0.

Countercontrol to overextension: each odd nu=2ell-1 has two full formal
q germs for arbitrary fixed m,b!=0 and T, with eta^2=m^2(2ell-3)tau/ell.
The new coefficient pivot in original E row n+ell is
m^2(n+ell)eta/2. These are NOT polynomial solutions.

Improved full modulus: let p=2h+s be the denominator degree of T.
Then y^(min(ell,nu+1)-1)(q-m) divides the C5 polynomial P^3 J(T),
whose degree is exactly 3p. In particular d+ell-1<=6h+3s on the odd
branch; on nu=2 and ell>=3, d+2<=6h+3s. No upper bound on h,s follows.
The possible cancellation eta+m*tau=0 at nu=2,ell=3 is retained.

Note ../../r8-mixed-origin-dichotomy-astra-20260916.md.
Checker ../../check_r8_mixed_origin_dichotomy_astra.py.
56 PASS, 0 FAIL in 10.642 s; optimized Python 10.679 s. The checker
uses the ORIGINAL square and independent free-jet modulus identities.
No rational Groebner basis, independent referee or repository-wide gate.
Consumers: R8-3, global connection (origin-order branch detector),
T9 (coefficient strata and sharper bounds), infinity decoder.
First gap: exclude full polynomial lifts on resonant and odd-order
m!=0 strata and the arbitrary m=0 mixed sector. B16 remains unproved.
