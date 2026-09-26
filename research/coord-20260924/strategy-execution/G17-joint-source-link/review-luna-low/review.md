# Independent review: G17 joint Newton-edge / source-link adapter

**Verdict: PASS WITH SCOPE.** The Keller transfer and the paper’s set-valued constraint are correct at the stated scope. The packet does not construct a row-8c source adapter or establish an exclusion. This review does not promote any graph/status entry.

## Frozen inputs and source checked

The candidate base is `de4c2a107186eeec260021c83740fa3a409a2290`, equal to both `HEAD` and `origin/main` at review. Candidate SHA-256 values match `freeze.json`: result `952e8e08…0342ac`, script `cb1e2382…23f574`, JSON `bdee6c72…58db5`. I independently recomputed the specified concatenated no-index patch digest: `a48e3e06…e29b`. The local analysis PDF has the frozen SHA `21b7c381…8c308`; the cited project literature file and every listed row8c proof/review dependency hash also match. The source PDF is the frozen local copy; no PDF was downloaded or copied.

I inspected the printed pages directly, with visual checks of pp. 399–404 and 408–421 (the latter as recorded in the candidate’s page list). The decisive statements are on printed pp. 399–402: p. 399 gives the hypotheses (dominance and no common component of any `f-a`, `g-b`), p. 400 defines `C=Δ∪S`, `J=φ⁻¹(Δ)`, and the unramified restriction; p. 401 defines the positive-ray quotient, total Newton polygon, counter-clockwise orientation, `q(γ)=(y_B-y_A,x_A-x_B)`, and the joint link labels `c(v)=(lk(L_f^∞,ρ_v),lk(L_g^∞,ρ_v))`; p. 402 states Theorem 1.3. Theorem proof pages 408–421 were read/extracted and the visually weak formula pages checked as the frozen record specifies.

## Theorem reconstruction and transfer

The paper uses positive rational scaling of the ordered pair `q(γ)`, so the sign is retained. Its `Q_st^∞` comes from vertices of the minimal Eisenbud–Neumann graph of the **joint** link `L^∞_{f,0} ∪ L^∞_{g,0}` in the same ordered frame; the zero linking pair is omitted. Printed p. 402 says exactly: `Q_st^∞=Q_st` if either sign is `+`, and `Q_st^∞⊆Q_st` otherwise. In particular the negative-negative assertion is only inclusion. The candidate’s `Q_st` is built from the reduced equation of the whole `C=Δ∪S`, not just from `S` in the general theorem. For Keller, however, `Δ=∅`, so `C=S`.

For an actual polynomial Keller pair `(P,Q)` with constant nonzero Jacobian: the nonzero differential wedge gives algebraic independence and dominance. A common component of `P-a` and `Q-b` would have generic tangent annihilated by both differentials, forcing their wedge to vanish there, impossible for a nonzero constant. The critical locus is empty, hence `Δ=∅`; the complete curve used by the theorem is precisely the full nonproper-value locus `S`. These verify the literal hypotheses and transfer without changing the ordered output frame. The theorem yields only the displayed signed set constraint, with `Q_st^∞` computed from both fixed zero fibres jointly and `Q_st` from the complete reduced equation of `S`. It is a set-valued necessary condition. The packet correctly does not call it an independent stronger consumer or infer a scalar width/capacity consequence.

The article explicitly cautions on p. 402 that translating target values changes both the Newton polygon and links; only the `++` pieces are invariant as stated. Thus mixing links from one pair of fibre values with the complete-`S` polygon at another translation is not licensed.

## Calibration and edge cases

For the identity automorphism, the inverse exists, `Δ=S=∅`, and the reduced equation of `C` is a nonzero constant. Thus there are no Newton edges and every `Q_st` is empty. The two zero fibres are coordinate lines, whose link at infinity is the Hopf link; its minimal graph has no rupture vertex, and hence no nonzero vertex class in `Q_st^∞`. The theorem is satisfied vacuously. This is a valid empty-boundary calibration and supplies no obstruction to a noninvertible map.

I independently checked the candidate’s Example 1.4 polynomial algebra and hull from its displayed input/script: the reduced product has support `(0,4),(0,5),(1,2),(1,3),(2,1),(2,2),(3,0)` and counter-clockwise hull `(0,4),(1,2),(3,0),(2,2),(0,5)`. Applying the printed `q=(Δb,-Δa)` convention gives primitive positive rays `(-2,-1),(-1,-1),(2,1),(3,2),(-1,0)`, hence `Q_{++}={(2,1),(3,2)}`, `Q_{--}={(-2,-1),(-1,-1)}`, `Q_{-0}={(-1,0)}`, and `Q_{0-}=∅`. The article’s printed p. 403–404 reports the same Newton sets, including no other sets. This checks the candidate’s hull/calculation. The link-graph vertex labels are transcribed from the paper’s Figure 2; I did not independently reconstruct that graph. The example’s displayed map is polynomial but its Jacobian is nonconstant, as the exact factorization in the candidate confirms, so it is a calibration of the literature theorem, not a Keller-source example.

## Row-8c scope and first gap

The cited row8c-global-active-support theorem and review establish an actual original-plane source and positive-`xy` capacity ledger, with two first-exceptional split primes. The row8c-actual-adapter proof/review establishes that when the two image curves are distinct they are literal shared-end `(2,3)` cubics, and rules out those two curves as the complete active support under its stated hypotheses. It leaves coincident images and additional active components. Neither result supplies (a) the joint link graph of the two fixed source fibres `P⁻¹(0)∪Q⁻¹(0)` in a common original-plane compactification, or (b) the reduced equation/Newton polygon of the **complete** nonproper locus `S` in that same ordered target frame. The known cubic images cannot stand in for all of `S`.

The closest rational full-`J` control remains outside the theorem’s carrier: its outputs are rational with poles on the original plane, and its source is `U≅(C*)²`, not a polynomial map on `C²`. Its local constant Jacobian and nodal prime package do not repair either missing row8c input. This is consistent with the actual-adapter review and does not diminish the Keller transfer above.

**First unsupported bridge / first gap:** none in G17’s claimed conditional theorem transfer; the actual-source adapter stops exactly at the need for one common carrier furnishing both marked source links and the complete target `S` Newton polygon. No set constraint can be evaluated for the selected row8c source until those joint inputs are produced. The constraint itself is not a proof of an independent or stronger consumer.

## Verdict and limits

**PASS WITH SCOPE.** Literature applicability and the candidate’s exact bounded calibration pass. The result establishes a valid necessary joint-link/Newton-set condition for every polynomial plane Keller pair and a correct non-Keller example calibration. It does not establish a source-specific row8c test, a stronger independent consumer, source exclusion, or any conclusion about JC2.

**Reopening condition:** construct, from one actual row8c polynomial source, the marked joint link at infinity of its two fixed zero fibres and the reduced Newton polygon of the complete nonproper-value locus in the same output frame; then compare the independently computed sector sets.
