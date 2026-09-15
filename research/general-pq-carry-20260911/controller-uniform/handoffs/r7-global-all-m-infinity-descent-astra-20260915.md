# R7 all-m global-connection handoff

Branch: `worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915`.
Mathematical commit: `4b58e0996457661d5d1f8589507373a5c96cacca`.
Status: **AUTHOR PROOF, unreviewed**. Arbitrary mixed sector **OPEN**.

Consumers: R7 mixed-origin rows, finite-colength / Hilbert / Groebner,
corrected-system contract, and rational-profile / CRT workers.

Exact hypotheses: full corrected normalized scalar GGV system over C,
c=0,b!=0,d>=3, monic q of degree d, deg A=2d, q(0)=m,q'(0)=0,
A(0)=-m^2/4,A'(0)=b,[y^2]A=0. Both m strata, both leading roots,
and arbitrary complex root locations and multiplicities are retained.

Let R=1-2yT, theta=[y^-1]T, theta^2=d/3 and r=1-2theta. The canonical
formal half-section Phi=y^d sum h_n y^-n satisfies
Phi'/Phi=R'/(2R)+3yT^2, h_0=1. Then EVERY normalized full lift has

- z=q-m=[Phi]_(strictly positive powers), m=-theta*h_d/r;
- A0=(z^2-m^2)/(4R), F0=L_T A0+(3/2)m(z+m)T;
- b=(r/theta)[y^0]_infinity F0, A=A0+by/R.

Thus T alone determines q,A,m,b over its own coefficient field, in BOTH
m strata. In particular h_(d-1)=0 is necessary and m=0 iff h_d=0 on the
full locus. No free lift variables remain. The exact T-only residual is
J_T=0, equation (10) of the note; it must not be dropped. It forces
polynomiality of A automatically, or D|z^2-m^2+4by can be tested first.

At m=0 with ord_0 q=k>=2 there is the stronger horizontal gap
h_(d-k+1)=...=h_(2d-2)=0, h_(d-k)!=0,
h_(2d-1)=2theta*b/(2d-1)!=0. This is a proposed consumer target for
uniform gap / finite-colength methods, not an asserted nonexistence theorem.

Supersedes the predecessor 216ebaba's limitation of T-only field descent
to m=0; the mq forcing is handled by the first sourced infinity row.
Does NOT supersede the local CRT controls or assert a new JC2 bridge.
The degree-48 beta=-1, degree-243 beta=1/4, and reviewer's degree-48
beta=1/3 profiles have h_(d-1)=92,661,353 mod 1009, respectively,
with exact rational arithmetic and invertible denominators. They admit
no full lift in either m stratum; the inherited degree bounds already
exclude these fixed large profiles independently.

Checker: `check_r7_ggv_infinity_descent.py`, 58 PASS, 0 FAIL, 11.331 s.
Note: `r7-ggv-infinity-descent-gpt-6-astra-pro-20260915.md`.
The note also records a failed divisor shortcut: A=C=0 is a 0/0 value
of R=C/(4A), not R=0. No repository-wide gate or independent review claimed.
