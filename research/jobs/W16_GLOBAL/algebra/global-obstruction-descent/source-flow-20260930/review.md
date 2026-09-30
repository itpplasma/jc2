# Independent audit: source-native flow on reciprocal R-type charts

30 September 2026. Requested review setting: gpt-6-luna, reasoning effort max. The serving identity was not independently queried. I applied the proof-audit workflow and project mathematical-contract safeguards. This review uses only the frozen packet and nearest repository evidence.

## Verdict and scope

**VERDICT: PASS WITH SCOPE.** The structural theorem is correct under its stated actual-chart hypotheses. It gives an all-degree locally nilpotent source derivation on the actual partial normalizer, the exact whole-chart regularity threshold, q=1 sharpness on the source intersection, and the boundary fixed/translation dichotomy.

It deserves persistence as a reusable scoped lemma. It is not a new U3 producer: it gives neither integrality over literal R nor a derivation of R, and it does not cover the B-type complement or select an R-type chart for every source.

**FIRST UNSUPPORTED BRIDGE:** the theorem does not establish that the source shear preserves R=C[P,Q], nor that the exact Keller equations force a target-side action or an integral reciprocal. The already reviewed non-Keller all-moments/finite-jet control carries the same source flow and boundary behavior.

## Freeze and replay

All candidate and listed evidence digests in the supplied freeze reproduce. The base and observed HEAD are bc82132897b4b05d34e5d23f8315fc8a547db243 and the recorded repository patch is empty. The exact verifier replay matches checks.json with 102 bounded checks; these check identities and examples, not the uniform theorem. The project worktree remains clean. Hashes are recorded in review-freeze.json. No repository file was changed.

## Reconstruction

Let V be the actual affine normal partial normalizer with X=Spec S, S=C[x,y], and complement M=A1, and let the actual chart morphism have coordinates x=u^(−q), y=phi(u)+u^n c, n=q+e, into E=C(u,c). Here e is the chart exponent; no identification with the original prime’s ramification index is used. The chart map is assumed to dominate M and be defined on the whole chart. Put T=C[u,c] and I=S∩T inside E.

The identity I=O(V) follows from the actual morphism and normality. Pullbacks of regular functions on V lie in both S and T. Conversely, an element of S∩T is regular along every height-one divisor inside X because it lies in S. At the generic point of M, the chart boundary divisor dominates M; a pole there would pull back with negative order multiplied by a positive ramification index, contradicting membership in T. These are all height-one divisors of V. Since V is normal, the height-one intersection criterion gives regularity everywhere, including at its possible isolated singular point. This argument depends on the actual whole-chart map and generic domination; it would not justify the identity for an arbitrary gluing or a chart that merely shares a function field.

For a≥0, the source derivation delta=y^a partial_x is locally nilpotent on S, fixes y, and has kernel C[y]. It preserves dx wedge dy because its divergence is zero. Its unique extension to the separable chart field E is obtained by solving delta(x)=y^a and delta(y)=0:
delta(u)=−(1/q)y^a u^(q+1),
delta(c)=(1/q)y^a(u^(1−e)phi'(u)+n u^q c).
These expressions have the correct source-to-cover direction even for q>1; they do not assert u∈L.

Write phi=a_r u^r+ higher terms with a_r≠0 and 1≤r<n. The lowest order of y is r. The first term of delta(c) has lowest exponent
k=(a+1)r−e
and coefficient (r/q)a_r^(a+1). The other term has strictly higher lowest order, by n−r>0. Also delta(u) has order ar+q+1>k. Thus delta(T)⊂T exactly when k≥0. If k<0, the displayed nonzero leading term cannot cancel, so delta(c) has a pole. This proves the least whole-chart exponent a_min=max(0,ceil(e/r)−1) for nonzero phi.

Because delta preserves S and, under this threshold, T, it preserves I. For f∈I⊂S, delta^m(f)=y^(am) partial_x^m(f), so delta is locally nilpotent on I without being locally nilpotent on all of T. Since y∈I, its kernel on I is exactly C[y]. Exponentiating on I gives the original source shear (x,y)↦(x+t y^a,y) and a regular Ga action on V. This distinguishes the complete source action from a merely rational vector field on the chart.

The sharpness statement is correctly restricted. When q=1, c=x^n y−x^n phi(1/x) lies in S because every exponent of phi is between 1 and n−1; also c∈T. If k<0, delta(c) has the nonzero pole above, so I is not preserved. For q>1, c need not lie in L, and this proof gives no sharpness on I. The threshold for T remains sharp for every q.

For k>0, both lifted coefficients vanish along u=0, so the induced source action fixes M pointwise. For k=0, delta(c)|_(u=0)=(r/q)a_r^(a+1) is nonzero and delta(u)|_(u=0)=0. The boundary action on the cover line is translation; by generic dominance it induces a nonzero locally nilpotent derivation on O(M)=C[z]. Any such derivation is a nonzero constant multiple of partial_z, hence the action on M is translation. If V had one singular point on M, every automorphism would preserve that singleton, contradicting translation; X is smooth, so V is smooth. The dichotomy uses the at-most-one-singular-point hypothesis. Equality k=0 is precisely (a+1)r=e; no statement equates e or r with an original ramification, residue, or pole index.

The separate phi=0 case is properly excluded from the nonzero-leading-coefficient claims: a=0 already gives a regular lifted field fixing the boundary, but there is no coefficient (r/q)a_r^(a+1) or moving-boundary conclusion.

## Comparison with the reviewed control

The selected old control lies in the theorem’s q=1,e=2,r=2,a=0 case: s=1/u, t=−u²+u³c. Its source derivation is delta=partial_s, and the lifted field is
D=−u² partial_u+(−2+3uc)partial_c.
It is locally nilpotent on the full source intersection I and translates the boundary, exactly as the new theorem predicts. It is not locally nilpotent on all of T: D^m(u)=(−1)^m m!u^(m+1), so the theorem correctly does not claim that.

This same reviewed control has all target polynomial moments zero and matches any fixed finite Jacobian jet as its parameter grows, but its full source Jacobian is 1−(m+1)(v/a0)^m, nonconstant for m≥1. It is not a Keller pair. The control nevertheless shows that source membership, the complete source flow, boundary translation, all those moments, and arbitrary fixed jets do not alone yield literal-R integrality.

The flow also does not induce a derivation of the control’s target ring R. For p(k)=k(3k−2), P=s p(k), k=s²t+1, one computes delta(P)=15k²−18k+4. At s=0, (P,Q)=(0,t) and delta(P)=1. If delta(P)=F(P,Q) for a polynomial F, then F(0,Q)=1, so F(P,Q)−1 is divisible by P in S. But on k=0, P=0 while delta(P)−1=3. Contradiction. Thus delta(R) is not contained in R in this control. No target Ga action or preserved target connection follows from the source flow alone.

This is consistent with the repository’s nearest U3 assembly: the missing step is a source-global producer or full same-source exclusion. The new flow can become useful if an additional theorem couples the exact constant-Jacobian identity to its source-native Ga module. The present non-Keller control leaves that coupling open.

## Persistence and non-claims

Persist this as a reusable lemma for admitted positive-coordinate R-type charts. Its arbitrary-q/e/r formulas, exact threshold, q=1 source sharpness, and boundary action are useful structural input. Do not record it as a U3 producer or promote W16: it neither selects an R-type chart, handles the B-type complement, preserves R, nor constructs a monic equation for u. The global JC2 target remains unrestricted and open. No impossibility claim or literature-priority claim is made.