# Handoff: uniform half-index CI section, including nonzero mu3

AUTHOR PROOF, unreviewed. Branch:
worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Source: r8-ci-halfdegree-section-gpt-6-astra-pro-20260916.md.
Checker: check_r8_ci_halfdegree.py; 58 PASS, 0 FAIL in 1.532 seconds.

For EVERY integer s>=2, d=2s, both leading roots, set ONLY q_s=u and
all other q_i=0; retain c=mu3 arbitrarily. The entire PREFIX ideal
specializes to (R_(4s),R_(5s)) in K[u,c]. It is a complete intersection
of length 10 and socle weight 6s. No characteristic-zero GB computation.

There are explicitly defined scalar units delta,beta and a polynomial
coordinate change z=c+kappa*u^2 such that this section ideal is

    (phi,u^3*z), phi=z^2+ell*u^2*z+beta*u^4.

The exact cofactor identity is

    beta*u^7=u^3*phi-(z+ell*u^2)*(u^3*z).

The three monic polynomials phi,u^3*z,u^7 are a proved Groebner basis.
Thus u^7=0, u^6!=0, c^4=0 in the section quotient. All u=0,c=0 strata
are retained; all inverses are scalar units at BOTH roots.

The proof is uniform through an exact degree-16 resultant polynomial in
theta, theta^2=2s/3. Positive shifted coefficients cover theta>=3/2 and
theta<=-1; s=3 is completed by an explicit nonzero norm. A second
polynomial proves delta nonzero. At s=2 the mu1 jet changes the retained
R_(5s) row; it is kept and its two nonzero exact norms are recorded.

This is NOT a certificate in the full J_d or I_d. It is NOT the existing
ten-generator finite-d mixed-plane computation, which retains more high
variables. Arbitrary low-coordinate support, full CI_d and B16 remain
OPEN. No independent review or repository-wide gate has been run.
