# Independent Luna Max review: mixed-hyperbolic assembly audit

Reviewed against main@9611b950f99d3728d0e0bca5bf9e9c6126aac55f.

Status: INDEPENDENT-PASS-WITH-SCOPE after encoding-only repair.

Pre-repair note SHA256:
1689fb4e90bab1487b085e4a73354da4fdcf2e604ed0a59200c7e9c672577781

Post-repair note SHA256:
2cceb4ae9040f8a2b9acb3dcd83401082d3fbf2c5e6167f048209cd2d6e8c7eb

The exact assembly identity, central-piece warning, parallel-part warning,
and saturation countercontrol are mathematically correct. The repaired note
has no control bytes and preserves the negative scope. The explicit
H=x(1+xy), S=Hy example shows that H^m K in C[H,S] need not imply K in that
subalgebra.

First unsupported bridge: using that invalid saturation implication to claim
the terminal opposite-sign contradiction. The proper-power, weight-zero, and
source-global adapters remain open.
