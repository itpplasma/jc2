# Handoff: actual all-even central free algebra, not just a section

AUTHOR PROOF, unreviewed. Source branch:
worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Source note: r8-ci-central-free-cover-gpt-6-astra-pro-20260916.md.
Checker: check_r8_ci_central_cover.py (26 PASS, 26.133 seconds).

For every even d=2s>=4, BOTH roots and EVERY free-coefficient stratum,
put u=q_s and B=K[q_i:i!=s]. The ACTUAL pair F=R_(4s),G=R_(5s), with
all other q_i retained, is regular and R/(F,G) is FREE of rank TEN over
B. The basis is 1,u,...,u^6,z,u*z,u^2*z, z=c+kappa*u^2.

The scalar units f0,rho,delta,kappa,ell,beta are those already proved in
the half-degree section note (including the s=2 low-jet correction).
After the polynomial coordinate change, define

 p=F/f0, h=(G-rho*u*F)/delta,
 p0=z^2+ell*u^2*z+beta*u^4, h0=u^3*z,
 k=(u^3*p-(z+ell*u^2)*h)/beta.

The three polynomials p,h,k are an explicit monic Groebner basis OVER B,
not only its fraction field. Compare selected weight (u,z)=(1,2), then
lex z>u. Their leading monomials are z^2,u^3*z,u^7. All S-pairs have
exact standard representations, especially

 beta*(u^4*h-z*k)=-(p-p0)*h+p*(h-h0).

Both products on the right have selected weight below nine. Every
B-dependent coefficient is retained and has strictly smaller selected
weight. No free-coordinate division or genericity assumption occurs.

Remaining prefix rows act by exact polynomial ten-by-ten multiplication
matrices on this ACTUAL free algebra; no extra commutator closure is
needed. Unlike the half-index section, the full algebra does NOT satisfy
u^7=0: k gives a monic relation with B-dependent lower terms.

This does NOT finish full CI_d or B16. Being finite over this base and
the preceding high-band base does not imply finiteness over their
intersection (the curve z^2=x^2 is a control). The remaining non-origin
base support is still open. Independent review and controller gates
have not run; nothing is promoted to PROVED HERE.
