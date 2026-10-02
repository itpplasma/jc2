# Independent review: affine-prime pole control

Consumer: `B0_NEW_GLOBAL_INPUT`  
Job: `B0/joint-factor-divisors/pole-cross`  
Verdict: **review passes for the scoped control; no universal B0 input or promotion**.

## Frozen inputs

Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`  
Pre-review worktree patch digest: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

SHA-256 of reviewed inputs:

- Candidate `astra-ultra-wave-20260926/result.md`: `2b59bf4f2396a1c0e8c61f47f849ad0b70cd9c7bf4101f63f4c890becf3db539`
- Candidate manifest: `e1e9814ed7395f63f003da664f802e65f8fd6de933d09b26a5d32f2681a17d0c`
- `docs/agent/rules.md`: `e06e96f35cf299c36e953818644a4273e25923c15162a2c4f2cdc2fa9e6f253a`
- `docs/proof-graph.yaml`: `7908cecdfee8b1358a78b886de14c59c712eddce219310434205764b5ab4624a`
- `docs/lane-queue.yaml`: `db113e15e84bc57aa11201bb267784fc1722792a33a46aaa972ca3808b28a`

All listed inputs were clean at the frozen base. The unrelated pre-existing untracked files were outside this review.

## Review of the candidate

I found no invalid bridge in the candidate's stated conclusion. The common resolution is computed from the sole base point \([0:1:0]\). In the displayed charts, \(P=x^2-a\), while the successive charts reduce \(Q\) to \((x-b)/(2x^3b)\), \((1-s)/(2x^3s)\), and \(c/(2x^3)\). Three further blowups resolve \(c/x^3\); the complementary charts have a nonzero numerator over a vanishing denominator and no new base point. The listed volume orders also agree with the chart valuations: the first exceptional weights \((1,1),(2,1),(3,2)\) give \(-2,-1,-2\), and the final charts \(c=x^j c_j\) give \(-1,0,1\). The affine divisor \(A_0=(x=0)\) is not exceptional and has pole orders \((0,3)\) for \((P,Q)\); the carrier \(h=0\) misses it because \(h(0,y)=1\). This is the first and exact loss in passing from restrictions to the ambient surface.

The carrier parameterization is internally consistent: \(P=z^2, Q=z^3\), with \(x^2=z^2+a\), and the two points \(x=0,z^2=-a\) are missing finite-target points on the source normalization. They do not lie on the affine carrier in the original \((x,y)\)-plane. The complete output-pole data and finite carrier jets therefore do not constrain the ambient order along \(A_0\).

The polynomial lifts \(v_m=(1-h^m)/x\in\mathbb C[x,y]\) and \(Q_m=(x^2y-1)v_m^3/2\) establish the claimed finite-order control on the carrier. They do not imply a polynomial Keller pair: for this fixed \(P=x^2-a\), every polynomial \(q\) has \(J(P,q)=2xq_y\), hence \(J(P,q)|_{x=0}=0\). The rational \(Q\) has an actual order-three pole there. This is a valid fixed-\(P\) obstruction only; the control is a rational Keller pair on \(U\), not a full-plane polynomial Keller source.

## Exact source-polynomial row and its scope

There is an elementary universal coefficient restriction that names the affine row involved. Let \(P,Q\in\mathbb C[x,y]\) satisfy \(J(P,Q)=1\). Write

\[
P=p_0(y)+xp_1(y)+O(x^2),\qquad Q=q_0(y)+xq_1(y)+O(x^2).
\]

Taking the coefficient of \(x^0\) in the full-plane Jacobian identity gives the exact row

\[
p_1(y)q_0'(y)-p_0'(y)q_1(y)=1. \tag{A0-row}
\]

Thus for every actual polynomial Keller source, and every affine line after an area-preserving affine change of source coordinates, this row holds identically. It records the source-polynomial coefficient data at the prime \(A_0=(x=0)\). For the control's fixed \(P=x^2-a\), \(p_0=-a,p_1=0\), so the left side is zero for every polynomial \(Q\); no polynomial extension of that fixed \(P\) can be Keller. This recovers and sharpens the candidate's fixed-\(P\) calculation.

The row gives **no new universal discriminator beyond the full polynomial Keller identity**: it is its restriction to one affine line. It does not exclude arbitrary \(P\) profiles, imply a divisor inequality, or establish that some polynomial output pole must be absent (that absence is already part of \(P,Q\in\mathbb C[x,y]\)). It also cannot be applied to the rational control's \(Q\) at \(A_0\), where \(q_0,q_1\) do not exist as polynomial coefficients. I found no derivation from this row to the required complete-source RNS statement. Treat it as a scoped exact row, not as the missing B0 theorem.

## Quantifiers, gain, and residual suffix

Before review, the frozen candidate proves existence of a localized rational Keller control with the specified complete carrier, ambient affine pole and all finite carrier-jet lifts; it also proves that for its one fixed \(P\), no polynomial \(q\) satisfies \(J(P,q)=1\). After review, those quantifiers are unchanged. The only reusable delta is the explicit universal \(A_0\)-row for polynomial Keller pairs and its specialization excluding this fixed \(P\). This gives **NO NEW INFORMATION** for the universal B0 consumer: it does not restrict all actual polynomial sources or their joint factors.

Residual suffix: derive a coefficient or valuation condition from an arbitrary actual full-plane polynomial Keller source that constrains the marked finite-target boundary allocation, including the unsaturated affine primes, and then connect it to the admitted B0 cross-factor obligation. The bare facts \(P,Q\in\mathbb C[x,y]\), \(J=1\), and carrier restrictions do not yet supply that relation. Do not reuse the local row, fixed-\(P\) argument, common surface ledger, or further fixed-thickness carrier lifts as if they did.

Falsifier: the given \(U=\operatorname{Spec}\mathbb C[x,x^{-1},y]\) control has \(J=1\), complete polynomial carrier \(h=0\) with \(h(0,y)=1\), and a genuine ambient pole of \(Q\) along \(x=0\), while satisfying the complete output-pole and every fixed carrier-jet test. It falsifies the implication from those restricted data to ambient polynomial extension. It is not a polynomial-source counterexample and does not refute a polynomial-source theorem.
