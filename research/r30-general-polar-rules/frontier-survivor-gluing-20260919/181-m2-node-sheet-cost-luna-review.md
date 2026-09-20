# Independent Luna Max review: M2 node sheet cost

Reviewed against main@e2f41c3b3e21fd802948df3ab54e7889878e68c6.

Status: INDEPENDENT-PASS-WITH-SCOPE after a precision repair.

The two-fibre ramification count is correct. The local form
u=s^e, v=t, the inequality r_C >= e, and the generic bound
N >= e(f+1) follow under the stated ordinary-node and smooth-endpoint
hypotheses. The original draft's sentence excluding a second missing
component through q was too strong without an explicit dependency. It has
been repaired by citing Theorem 3(a) of
frontier-essential-jets-20260920/02-polynomialization-kummer-and-boundary-points.md,
the reviewed disjoint-boundary theorem.

Pre-repair note SHA256:
19e16c9ff7f81534e870611b1c326cccab04e1f6beaf784b6d29877155219e82

Post-repair note SHA256:
30bb571ba4a6f01d23947bc978f71ff31b4d192700705ea0767c6109bcb5b6f4

First unsupported bridge: aggregating the resulting node-cycle costs
globally without double-counting one retained component that visits several
nodes. The note does not prove that every finite cycle contains an ordinary
node or that the hypotheses cover every source.
