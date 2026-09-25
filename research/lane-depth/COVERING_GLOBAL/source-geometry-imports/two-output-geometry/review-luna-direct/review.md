# Independent review: R4 two-output geometry

**Verdict: PASS WITH SCOPE** for the same-source two-direction ramification ledger on the stated actual R4 carrier. No mathematical bridge in the ledger fails. The scope paragraph should describe R6/R7 membership as an open transfer question, as detailed below.

## Freeze and inputs

- Base 2d0ce5d8f44ce857cd9f03560cc8c70da59b5ca5 exists.
- result.md matches SHA-256 cb28d677a67e43b0474cb0c002d7dc1d53b9e222f66fbb1c8b7432e25fbe6a89.
- candidate.patch matches SHA-256 8aa371eeeea655d0dbeb20ddb84986a8416c4299778f2040ed87da0110b0d1b4; regenerating the recorded git diff --no-index /dev/null result.md recipe gives the same digest.
- All 26 input byte strings match the recorded digests. The two Git inputs match at c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7. Twenty-two working-tree inputs still match the shared checkout. The other two (docs/proof-graph.yaml and docs/queue/row8c-geometry.yaml) differ in today’s shared checkout, but their expected digests match the frozen base commit above exactly. Their working-tree labels therefore do not describe the present checkout, while the frozen bytes remain recoverable.
- The R4 incidence and R4 v2 frozen dependency lists also match. The pruned five-horizontal proof/review blobs match their recorded digests at abe3a5e0f1affec1e07fe59c08c041b76cbf92ad; the R4 source reduction proof/review match at 8c98d2f031d285936dbcc16b82a3e6c203a1c6b1.
- The original dispatch returned no mathematical verdict because openai/gpt-5.6-luna was unavailable. Its recorded status is not evidence for or against the result.

## Carrier and directional formula

The exact carrier is an original-plane Keller pair with \(\mu=11\), \(u=y\circ F\), \(v=x\circ F\), complete nonproper support \(D\cup D'\), and exactly the two missing normalizer primes \(E(3,2)\), \(E'(2,1)\). Retained primes, if present over either component, have normal ramification index one because the source map is etale there. The source carrier and the two missing primes are the reviewed R4 inputs, not an abstract cover.

The cusp \(D:v^2=u^3\) has normalization degrees \((\deg_u,\deg_v)=(2,3)\). The local Chau 2004 Theorem 1 input gives the same primitive degree ratio \(2:3\) for every actual nonproper component. Since \(\deg_u(D'^\nu)=4\), it forces \(\deg_v(D'^\nu)=6\). This application uses the component degree statement, not Chau’s printed corollary.

For either coordinate \(w\), write \(z\) for the other coordinate and \(K=\mathbb C(w)\). The normalized generic fibre has a degree-\(\mu\) map \(z:C_w\to\mathbb P^1\). The R4 data give positive finite ramification in each direction. Since \(\mu=11\) is prime, a non-geometrically connected generic curve could only arise from a degree-11 constant-field extension; after base change its components would each map to \(\mathbb P^1\) with degree one and have no ramification. The positive contributions from \(E,E'\) rule this out. Thus Riemann–Hurwitz applies to the connected geometric generic fibre; \(g_w\) is its genus and \(k_w\) is the number of its geometric poles.

At a point of the actual affine source, the Keller Jacobian makes \(z|_{w=c}\) unramified. Any point of the completed generic fibre with finite \(z\) that is absent from the source lies over the complete nonproper support \(D\cup D'\). A generic \(w=c\) avoids component intersections and projection-critical values. It meets \(D_j^\nu\) in \(\deg(w|D_j)\) points; each such point has \(f_j\) geometric points over it in the normalization, and each has restricted ramification index \(e_j\). Thus that component contributes \((e_j-1)f_j\deg(w|D_j)\). No retained prime contributes because \(e=1\). Blow-up exceptional divisors are not additional finite-normalizer primes.

If the poles of \(z\) have orders \(m_1,\ldots,m_{k_w}\), then \(\sum m_i=\mu\). Their total Riemann–Hurwitz contribution over \(z=\infty\) is \(\sum(m_i-1)=\mu-k_w\). Subtracting this from total ramification \(2g_w-2+2\mu\) gives the finite identity
\[
R_w=\sum_j(e_j-1)f_j\deg(w|D_j)=\mu+2g_w+k_w-2.
\]
This counts every infinity branch through the pole divisor and does not assume a common compactification of both surface fibrations.

## Counts and the R4 v2 scope

For \(w=u\),
\[
R_u=(3-1)\,2\,2+(2-1)\,1\,4=8+4=12.
\]
The reviewed R4 source/fibre reduction supplies \(g_u=0\) and exactly \(k_u=3\) generic poles of \(v\). Hence \(11+0+3-2=12\), consistent with the independent directional count. This is only a generic-fibre statement; it does not by itself identify the whole boundary of a surface compactification.

For \(w=v\),
\[
R_v=(3-1)\,2\,3+(2-1)\,1\,6=12+6=18.
\]
Therefore \(18=11+2g_v+k_v-2\), so
\[
2g_v+k_v=9.
\]
The nonconstant \(u\) has at least one pole on the complete generic \(v\)-fibre. With \(g_v\ge0\), the only integer profiles are
\[
(g_v,k_v)=(0,9),(1,7),(2,5),(3,3),(4,1).
\]
No \(v\)-side pole count or genus is selected by these inputs.

The corrected, independently reviewed R4 v2 proof excludes the three triple-point passports from the six-passport incidence list. It leaves exactly the node-only passports \((4,0,0,4),(2,1,0,4),(0,2,0,4)\), and its review expressly excludes none of them. Equation \(2g_v+k_v=9\) has no implication to the special-fibre incidence labels, so it closes none of those three. No R4 source or parent theorem follows.

## Crosswalk scope and first gap

The R6 and R7 summaries are properly bounded: the reviewed closures apply at their named special \((4,6)\), \(I=1\), separated-end, distinct-\(\kappa\), finite-tree, or sole-active trigonal hypotheses. They do not exclude this complete degree-eleven carrier. The frozen Row8c records also support the stated limits: the historical \(o=1\), \(e_j\mid k_j\) gate remains open and is not the distinct-image \(m=7/m=9\) chart; the \(m=9\) boundary-tree and marked-root statements are restricted to missing and retained primes respectively; the reviewed \(m=7\) capacities still leave the complete same-source residual open.

One wording adjustment is needed before reusing the crosswalk sentence as a settled scope fact. The frozen docs/queue/covering-global.yaml leaves overlap-map, r4-r6-adapter, and r4-r7-adapter open. Thus “this carrier is inside the overlapping R4/R6/R7 residuals” should mean it is tracked against those residual audits, not that membership or transfer into both R6 and R7 has already been proved. Minimal repair: say “This R4 carrier is tracked against the open R6/R7 residual adapters; the crosswalk does not establish those transfers. The residuals are not asserted to be disjoint.”

**First bad mathematical bridge:** none in the two-output calculation.  
**Surviving conditional suffix:** any actual source satisfying this exact carrier has the five listed \(v\)-fibre profiles.  
**Non-claims:** no listed profile is realized; no node-only passport is excluded; no R4/R6/R7 cell or unrestricted JC2 is closed.
