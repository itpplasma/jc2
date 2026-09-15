# R6-1: full-equation forcing budget and a control against P-rigidity

15 September 2026, GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**. Complete delivery produced in this session. The full note is preserved in the attached delivery archive; this branch marker records the proved checkpoint and exact artifact provenance.

TERMINAL CLAIM remains OPEN: exclude every c=0, b!=0 mixed contact/noncontact divisor with >=3 nonzero locations for all d, both m strata and both leading roots.

AUTHOR-PROOF checkpoint proved in the delivered note: for m=0, writing q=y^k HJ with h=deg H, S the squarefree simple-A noncontact factor of degree s, and u=deg rad(J), the full ODE forces

    W = y^(2k-2) J^2/(S rad J) K,
    deg K = 4h+2s+u-2k-2j+1 >= 0,

hence

    2d <= 6h+2s+u+1,
    d <= 5h+2s-k+1.

This uses the full differential equation at regular noncontacts, not merely contact principal parts, origin moments, infinity data, or polynomiality of A.

The delivered note also constructs an all-degree control showing that those local/profile/P conditions alone survive for every d>=11 at both leading roots. The d=48 exact fixture fails the original square with coefficient [lambda^4 y^40]E=19/49. Thus it falsifies the intermediate P-rigidity conjecture, not (Res_j), B16, or JC2.

The m!=0 analysis retains the f=2 cancellation and f=1 resonance 3 beta q'(beta)=m and proves the necessary divisor bound stated in the delivered note. It does not close arbitrary simple regular noncontacts.

Checker: check_r6_mixed_moment.py, 85 PASS / 0 FAIL / 3.607 s in the delivery run; no Groebner bases. Full exact note and checker were generated at:
- research/general-pq-carry-20260911/r6-mixed-moment-gpt-6-astra-pro-20260915.md
- research/general-pq-carry-20260911/check_r6_mixed_moment.py

First gap: force the remaining full differential equation to contradict arbitrary contact complexity (m=0) and arbitrarily many simple regular noncontacts (m!=0).

Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD
