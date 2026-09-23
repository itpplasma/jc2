# Independent Luna review: second global leading-integral obstruction

**Verdict: PASS — INDEPENDENT-PASS-WITH-SCOPE.** The coefficient extraction, second-layer classification, and stated all-degree obstruction are valid for actual original-plane polynomial Keller pairs on the frozen first-free carrier. I find no unsupported load-bearing bridge in the claimed scope.

## Frozen inputs

- Base commit: `196400005f1c3a90423ea1fbe422fc7690f8f1d0`
- Candidate patch SHA-256: `8d84f500db53dee77463799f46ae84305b19df2f45c2f0d0758f55709706d1f1`
- Proof SHA-256: `c5c710ff56dfb97cb99b176c489c1a963163431beec419e5c073f6e9f2d81c4c`
- Candidate checker SHA-256: `fbaa2d74c793cdafb4dcded1a990ebf1e78f949ce9304d3d0509511627084a38`
- Independent oracle: `review-luna/independent_oracle.py` (run passed)

## Reviewed scope

The carrier is the rational chart of the same original ring \(\mathbb C[x,y]\), with \(t=xy\), \(B=x^{m+1}y^m\), \(x=B/t^m\), and \(y=t^{m+1}/B\). The hypotheses require actual original polynomials \(P,Q\) and the exact identity \(J_{xy}(P,Q)=\kappa\ne0\). For the second-layer classification, the specialization is \(m=2,c=1,\ell=0,r=6,a=B^6(B-1)^4\), with the stated E-pole bound two. This review does not extend the result to a formal Keller jet or to arbitrary row-8c sources.

## Reconstructed decisive implication

The chart Jacobian is \(P_tQ_B-P_BQ_t=-\kappa/B\). Set \(Z=P^{1/r}\) in \(K[[t]][t^{-1}]\), where \(K=\mathbb C(B,u)\), \(u^r=a\), and write \(t=\sum_{n\ge1}v_nZ^{-n}\). The coordinate change \((t,B)\mapsto(Z,B)\) gives

\[
 Q_B\vert_Z=-\frac{\kappa}{rB}Z^{1-r}t_Z
 =\frac{\kappa}{r}\sum_{n\ge1}n\frac{v_n}{B}Z^{-r-n}.
\]

Because an original polynomial \(Q\) is a finite Laurent polynomial in \(t,B\), its substitution has a Laurent expansion bounded above in \(Z\), with coefficients in \(K\). Comparing coefficients therefore gives \(q_{-r-n}'=(\kappa n/r)v_n/B\) for every \(n\ge1\). This is an exact primitive in \(K\), not a termination assertion about a formal mate. The derivative is taken in the unique extension of \(d/dB\) to the separable field \(K\).

For \(v_2\), direct root expansion yields \(v_2=bu^2/(ra)\). The cyclic Galois group of \(K/\mathbb C(B)\) permits projection of a primitive onto the character of \(u^2\), including when that character is trivial. Its eigenspace is \(u^2\mathbb C(B)\), so the rational ODE in the proof follows. No later coefficient of \(P\) enters \(v_2\), and no later coefficient or degree bound on \(Q\) can alter the coefficient equation.

## Second-layer and residue audit

At \(t^{-5}\), the original monomial inequalities give \(b\in B^3\mathbb C[B]\). Substituting \(B=1+ts\), the E bound two requires \(\operatorname{ord}_1 b\ge3\). Terms from other \(t\)-layers that reach the same E order carry different powers of \(s\), so they cannot cancel the first nonzero coefficient of this layer. Thus \(b=B^3(B-1)^3h(B)\) with polynomial \(h\). At \(M\), where \(s=tw\), this layer has order at least \(-5+2\cdot3=1\), so it is M-regular for every such \(h\).

With \(w^3=B-1\), \(u=Bw^2\), hence \(K=\mathbb C(w)\), and the inverse coefficient gives \(v_2=hw/(6B)\). Pulling \(\omega_2=v_2\,dB/B\) to the \(w\)-line, at each point over \(B=0\) its residue is \(w(0)(h'(0)-h(0)/3)/6\). Since these points have nonzero \(w(0)\), exactness forces precisely \(3h'(0)=h(0)\). Conversely, under this relation, writing \(h=h_0(1+B/3)+B^2H\) gives

\[
\omega_2=d\!\left(\frac{h_0w^4}{6B}\right)+\frac{wH(B)}6\,dB.
\]

The second term becomes \(w^3H(w^3+1)dw/2\), a polynomial differential, so it has a polynomial primitive. This proves the iff for this differential test; it does not assert existence of a Keller mate.

## Control and correction

For the former control, \(h=-2B\), so \(v_2=-w/3\) and \(\omega_2=-w^3/(w^3+1)dw\), whose residue at \(w=-1\) is \(1/3\). Hence no actual Keller mate can share its two displayed D0 layers, whatever later layers are chosen or how large the mate degree is. The leading differential itself is exact, with primitive \(3w^5/5\).

The correction \(\delta P=(3/2)x^4y(B-1)^4\) contributes \((3/2)B^3(B-1)^4t^{-5}\), changing \(h=-2B\) to \(h_{new}=-(B+3)/2\). It leaves \(h(1)=-2\), so the E leading coefficient remains the same; its E order is \(-1\), its M order is \(+3\), and its D0 order is \(-5\). The corrected second differential has primitive \(-w^4/(4B)\). This only shows that GI2 does not exclude every allowable second layer and does not produce admission.

The candidate checker passed. I also ran the separately written exact rational-line oracle in `independent_oracle.py`; it independently checked the inverse coefficient, all three residues above \(B=0\), residue-zero primitives on polynomial test generators, and the old control's nonzero residue. The universal claims rest on the coefficient comparison and displayed algebra, not finite examples.

## First bad bridge

None in the reviewed claims.

## Conditional suffix that survives

The necessary primitive condition for every inverse coefficient and the residue obstruction for \(3h'(0)\ne h(0)\) survive exactly at this original-plane carrier. For GI2-satisfying \(h\), only the second differential test is passed; later inverse coefficients and the global Keller equations remain unresolved.

## Non-claims and reopening condition

No universal row-8c admission, later key-polynomial-stage result, finite-support bound, or JC2 conclusion follows. Extending the theorem requires an actual source adapter identifying another row-8c carrier with this original polynomial chart and its hypotheses, or a new global implication controlling the remaining coefficients.
