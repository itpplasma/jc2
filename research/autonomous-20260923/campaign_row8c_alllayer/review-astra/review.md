# Independent Astra review: GI8–GI10 and inverse-series termination

VERDICT: INDEPENDENT-PASS-WITH-SCOPE.

Reviewed frozen base `a0d4852ddcf61ae5a54efc71c3ff89e1dc7ffc7a`, candidate patch SHA-256 `ecda318fea5dd40328a4155c388408d90763b4bbdcdf1ae908f7f8f5e764a6f3`, proof SHA-256 `6448ce2fcb747a898d66badd1ca6c0e39ced4bfb970a0748d97ac17f147c335d`. I reconstructed base plus patch using an isolated temporary Git index and verified all six frozen input digests. No shared index or authority state was changed.

## Scope and calculation

The original carrier is C[x,y], t=xy, B=x³y², with E: B=1+ts and M: s=tw. The unchanged reviewed GI1–GI7 dependency supplies only its necessary primitive tests and finite marked repair. Its review at `row8c-third-leading-integral-max/review-luna/review.md` already passes; the candidate's “pending” label is historical, not a mathematical dependency gap.

The full-J identity gives the stated coefficientwise primitive necessity in K=C(w), w³=B−1, u=Bw². Lagrange inversion has the stated exponent n/6 and factor 1/n. I independently recomputed the B=0 residue using a partition expansion of the generalized binomial coefficient, with the local branch u=B(1−B)^(2/3). This uses neither the author's power recurrence nor its direct series reversion. The new `oracle.py` gives the unrepaired GI8 residue 2087716639/793437161472 and zero for repaired GI8, GI9 and GI10, including GI9 after adding nu B². It ran under `timeout 120`, exit 0. Both supplied scripts also replayed under `timeout 120`, exit 0; direct reversion confirmed residues at w=−1 and w=0 for GI8–GI10 and the unrepaired GI8 value.

There are no other finite poles except w=0 and the three points over B=0. The deck transformation w -> zeta w multiplies omega_n by zeta^(2n), so vanishing at w=−1 implies vanishing at the other two points. Zero finite residues implies zero infinity residue and rational exactness on P¹. This validates exactness, not merely a necessary local test.

The a0 correction is lambda B(B−1), an original polynomial. Its E order is one and its M order is two. Its first new inverse coefficient is GI7, where it gives the polynomial differential w⁴ a0(1+w³) dw/2; the GI8 residue slope is −1/12. Thus the specified lambda repairs GI8 while preserving GI1–GI7 and the original E/M markings.

The a1 correction contributes t(mu+nu B²), again an original polynomial, of positive order on E and M. Its first possible contribution is GI8: there it is u² a1/6 times dB/B, hence a polynomial differential in w. At GI9, mu gives the required residue correction and nu B² contributes no residue; at GI10 the specified nu cancels the remaining residue. The −y term first enters GI10 and contributes −w^10 dw/2, also polynomial. All these changes preserve the E principal part and P|M=w².

## Infinite-tail control

Omitting −y in this separate control leaves P=R7(Y)/Y with Y=u/t, monic R7 of degree seven and nonzero constant term. Therefore [K(Y):K(P)]=7. Adjoining Z with Z⁶=P has degree six by the valuation at P=0. The compositum has degree seven over K(Z): its degree over K(Y) divides six, and the tower degree equality forces that degree to equal six because gcd(6,7)=1. This also proves the needed linear disjointness without relying solely on an intersection assertion.

If the finite original polynomial Q0=Y⁹ had a terminating inverse-Z Laurent expansion, Y⁹ would belong to K(Z). Because this field contains ninth roots of unity, K(Z,Y)/K(Z) would then be a cyclic Kummer extension of degree dividing nine: all conjugate roots of X⁹−Y⁹ are already in that extension. Its degree cannot be seven. This independently proves the asserted infinite tail. The control is not a Keller pair.

## Boundary of the result

FIRST BAD BRIDGE: none within the stated finite scope. The first unproved bridge beyond it is passage from finitely many primitive repairs to all-order compatibility with finite original polynomial support (or a global support bound). Neither all GI_n exactness nor an actual polynomial Keller mate has been produced.

The unrepaired representative is excluded as a Keller first coordinate for every mate degree. The repaired representative establishes only that these necessary tests through GI10 do not exclude the marked carrier. The termination control refutes “finite original support implies terminating inverse-Z expansion.” It does not refute the stronger implication with full Keller hypotheses. No row-8c admission or unrestricted JC2 conclusion follows.

The closest reviewed three-chart support control likewise supplies unbounded original degrees at fixed named local jets and has a critical-point obstruction to every Keller mate. Its global-support limitation is consistent with this packet. The other cited hostile controls are contextual and unnecessary to the finite residue theorem or degree-seven termination control; no new scope is assigned to them here.
