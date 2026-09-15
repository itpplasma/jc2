# R8 MR to CI/Fitting/apolarity: odd eight-generator theorem with b retained

AUTHOR PROOF, not independently reviewed. Corrected canonical R5 rows,
every odd d=2s+1>=7, BOTH leading roots, every coordinate-zero stratum.
Source: worker/r8-maximal-rank-gpt-6-astra-pro-20260916.
Note: r8-odd-eight-generator-gpt-6-astra-pro-20260916.md.
Checker: check_r8_odd_section.py, 70 PASS, 7.128 seconds.

The COMPLETE (q_s=u,c) section, not just selected rows, is exactly

 bar(J_d)=bar(I_d)=(c^2,u^5,cu^3), length EIGHT,
 bar(b)=zeta*cu^2, zeta!=0; socle spans u^4 and cu^2.

Thus b is a nonzero socle element with square zero ON THIS SECTION only.
Both source jets are retained: b=v2*cu^2 and a=[y^2]A=l4*u^4.
The original reciprocal square gives scalar units eta,alpha,beta,zeta in

 bar(R_(4s+2))=eta*c^2, bar(R_(5s))=alpha*u^5,
 bar(R_(5s+1))=beta*cu^3.

Nonvanishing is UNIFORM, by explicit degree-9/7/3 numerator polynomials
and Bezout certificates excluding every rational/quadratic root, modulo
23/31/17 respectively. The original-y oracle includes split degree 27.

FULL RELATIVE RESULT: let B=K[q_i: i!=s], with c excluded. This base
omits the HALF index, not the high index used by the older ten-generator
route. R/(R_(4s+2),R_(5s)) is an ACTUAL free rank-ten B-algebra: initial
monomials c^2,u^5 are coprime in the selected-variable filtration.
The literal relation columns R_(5s+1) and u*R_(5s+1) have a triangular
unit pivot block beta^2 on basis rows cu^3,cu^4. Eliminate them.

Both full R/J_d and R/I_d are MINIMALLY generated over B by

      1,u,u^2,u^3,u^4,c,cu,b.

The list without b instead uses cu^2; the swap has scalar unit zeta.
This is an exact EIGHT-row Schur presentation, not a claim of B-freeness
or a shortcut based on projected multiplication matrices commuting.

The d=5 weight collision is handled separately, not discarded:
bar(I5)=(c^2+kappa*u^5,cu^3,u^6), length NINE. The established full-d5
finiteness plus graded Nakayama gives its minimal nine B-generators.
Together with the preceding even theorem, full R/I_d needs at most NINE
generators over B_d=K[q_i:i!=floor(d/2)] for EVERY d>=4, both roots:
exactly 9 for even d and d5, exactly 8 for odd d>=7.

FIRST GAP: the non-origin B-support has NOT been eliminated. The small
number of B-generators does not prove finite K-dimension, full MR or B16.
The section nilpotence exponent is NOT asserted in the full ideal.
