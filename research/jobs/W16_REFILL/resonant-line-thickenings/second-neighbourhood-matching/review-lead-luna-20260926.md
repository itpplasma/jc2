# Independent lead review: repeated-root full-array result

**Verdict: pass with scope.** I independently reconstructed the highest-row argument from the exact derivation identity. For (P=\sum_{j=0}^p c_j(s)t^j), (U=Ft+g), and (V=-F't^2/2+(h+k-g')t+C), the coefficient of (t^{p+1}) in (U P_s+V P_t=hP) is exactly

\[
F c_p'-(p/2)F'c_p=0.
\]

Since (p=2mh), this gives ((c_p/F^{mh})'=0) in (\mathbb C(s)); hence (c_p=C F^{mh}). The dispatched endpoint has (c_p=A_0=\alpha(s-a_0)^{mh}), so degree comparison forces \(\deg F=1\), and equality of zero divisors forces its only root to be (a_0), with multiplicity one. Thus neither repeated-root fiber branch can occur under this endpoint profile.

The identity is a necessary consequence of the same-pair nonzero-Jacobian/power equations, so not separately eliminating lower rows is legitimate for this exclusion. I found no exponent or sign error in the top coefficient calculation. The result is conditional on the listed q_chart=1 strict delta-one source profile and exact source adapter; it does not cover generic affine-Wronskian sources or settle W16. No graph promotion is made.

Review base: `cad573c12911ab688aa21afc9cea734e9539237a`.
