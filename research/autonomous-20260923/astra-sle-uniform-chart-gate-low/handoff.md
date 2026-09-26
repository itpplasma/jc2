# Low SLE gate handoff — not an admitted-chain counterexample

AUTHOR calculation, 23 September 2026. Initial base a7901a799414d5595d30256cf700f5903f44b386. No authority changes. Parent requested stop and Max continuation.

## A. q=1 numerical escape, auxiliary failure
For a>=1 put g=2a+1, eta=(-a,3a+1), (A,B)=(3g,g). Then (b-a)/(bB-aA)=1. This meets the numerical ratio but is NOT an auxiliary-face escape. For t=X^b Y^a, candidate square face R² with top R=(3g,g) permits R=X^(3g-kb)Y^(g-ka)h(t), k<=2. In the one-root binomial cases h=(t-1)^k, k=1,2, the polynomial auxiliary F=XY f(t) of degree<=2 cannot solve [F,R]=R/2: k=1 yields the unavoidable factor (1-t) after f=(t-1)(ct+d); k=2 forces an overall t factor. No general q=1 impossibility is proved.

## B. Exact auxiliary-face escape at b=2a
This is the stronger handoff. Set t=X²Y, R=Y(t-1)^13, P=R²+X², Q=R³+X³. Ordinary degrees are (80,120), Y-degrees (28,42), so d=28, g=14, G=40. The genuine eta=(-1,2) faces are R²,R³ with normalized aligned starts (26,14), positive weights 4,6, and auxiliary ratio 1/2. The polynomial

F=XY f(t),
f(t)=(t-1)(256t^5-1408t^4+3168t³-3696t²+2310t-693)/1386

satisfies f+2tf'-13tf/(t-1)=1/2, hence [F,R]=R/2 and [F,R²]=R². Its start (13,7) is exactly half (26,14). The displayed identity was verified by exact symbolic polynomial coefficient solving locally; it is directly checkable by differentiation.

Take the literal original E1 chart X=z^-1, Y=z²+z³L (beta3=-1, other beta coefficients zero). Then t-1=zL and R=z^15(1+zL)L^13 is regular. Thus nu(P)=-2, nu(Q)=-3. The Laurent centre removal Z=Y-X^-2 gives nu(Z)=3 and is precisely TIED at eta: the correction weight 2 equals b. It changes the eta face; the SLE strict b>2a gate is unavailable. This realizes chart degree/pole data, aligned power faces and a genuine polynomial auxiliary at a surviving even degree, but NOT the full GGHV necessary chain or an actual Keller source.

Indeed R and all first derivatives vanish on Y=0; there P=X²,Q=X³ and the full Jacobian vanishes. The toy is explicitly non-Keller. It disproves only automatic b>2a from numerical degree/pole/auxiliary-face data. Whether Thm 2.20(13) plus the FULL actual standard-pair chain excludes it remains for Max. No chart exclusion or counterexample to JC2 is claimed.

## Source scope
Read C42 proof and independent review at research/coord-20260922/bn3-chart-c42-swapped-edge-return, and reviewed filter at research/autonomous-20260923/common-chart-lower-power-pole-low/proof.md. C42 review explicitly requires actual auxiliary alignment; Lemma SLE is conditional. GGHV local PDF used: research/coord-20260922/bl3-r8c-b2-g16-minimal-by-heitmann/sources/1708.07936v1.pdf. No complete-chain verification was performed. No new review or theorem promotion.
