# Fresh independent review (Opus): R5(ii) all-singular H>=3, lens-space filling

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (A) and (B). First bad bridge: none found.
- SCOPE (A): actual plane Keller normalization X=C2->Y->C2, irreducible nonproper curve, non-special coprime (r,s) marked end, H>=2 missing primes, all singular (each has its unique BGV/ADM quotient point). Every degree, quotient order and Seifert pattern t.
- CONDITIONAL ON (all reviewed): Theorem R; BB1 Lemma S; the all-H source assembly and equations (1),(3)-(5) of r5-hmge3-smooth-cap-low (Luna IPWS); the whole-boundary identification, BdO transport and OS import of r5-two-singular-trace-low (Luna IPWS).
- NEW COMPOSITION CHECKED: (i) dW_Y=V0(m_1..m_H) is a lens space at every H; (ii) the H-cable form and its explicit positive class; (iii) BdO and OS for the whole core with H chains.
- CORRECTION ACCEPTED: the FA/12 RED line "three cone points" is wrong. The quotient points are interior, and dW_Y has only V0's t<=2 cones.
- (B) no-go: correct, but moot once (A) holds. It retires Donaldson only for closed manifolds that contain the trace (or any two Sigma_i).
- ORACLE: my own geometric Gauss-linking check (review-opus/oracle_gauss.py, .log) covers all 6 patterns (t, #K exceptional) and agrees exactly with Q.
- CAVEAT: check_h3.py "Oracle B" re-expands the same m_i formula, so it is not an independent path. Not load-bearing.
- CONSEQUENCE (for the coordinator, no status edit here): with hM=1, mixed and H=2, the non-special coprime R5(ii) sector would be fully closed.

## Freeze
Base 3a5be80d (HEAD). SHA256: proof.md 928ee2a6...ce2a6c; check_h3.py f77fbee0...a595a; check_h3.log abdd45d5...18d7b.
Also read: the H=2 packet and its Luna review, the mixed H>=3 packet and its Luna review, FA/12 s.3-5, PLAN, and registry lines 343-347 (no prior all-singular H>=3 entry).

## Reconstruction
1. Source assembly. I re-read s.2-3 of the mixed H>=3 packet. The simultaneous cut S3=V0 u (u P_i), the slope beta_i=a_i m_i-g_i h, a_i e_i=g_iL-1, Delta(m_i,h)=1, (3), (4) and (5) are all derived with arbitrary g_i. The first use of a smooth prime is its s.3 line "Fix a smooth prime j". The Luna review scopes its conditional consumer to "any allowed pattern of quotient and smooth caps". The assembly therefore applies to an all-singular source without change.
2. Whole boundary. dW_Y=V0(m_1..m_H) is a per-prime statement: filling each missing-prime collar along its normal meridian. The H=2 review reconstructs this with the quotient points interior. With more disjoint patches nothing changes. Since Delta(m_i,h)=1, each filling adds a regular fibre. The base is S2 because filling along the beta_i gives S3. The cones are the t<=2 genuine cones of V0, and the retained fillings have order 1. The Euler number is E_Y=-1/Pi+sum g_i/a_i=mu/(rs), which is nonzero because Pi*sum g_i/a_i>=g_1>=2. A Seifert space over S2 with at most two cones and E!=0 is a lens space (S3 allowed).
3. Trace form. The handle at a regular point of M_i attaches along the normal circle m_i with the normal-parallel framing (checked: it is the 2-handle with core the normal disk, and its surgery gives V0(m_i)). I rederived the pairings by a different route: in a Seifert S3 with multiplicities p,q (pq=Pi), fibres link as Pi/(alpha beta), so lk(K_i,K_j)=-Pi/(a_i a_j) and lk(h,K_i)=-Pi/a_i in the E<0 orientation. This gives Q=Dg-Pi v v^T, and it matches (5). Integrality of q_i follows independently from L == Pi/a_i mod a_i, so g_i Pi/a_i == 1 mod a_i.
4. Sign robustness (my addition). With the positive meridian, the four sign choices of (sigma in beta=a m - sigma g h, orientation of S3) give Q=Dg -/+ Pi v v^T. Both have b2+>=1 for H>=2, and Z^2=g1g2^2a1+g1^2g2a2 in both cases. Only a global flip to -(Dg+Pi v v^T), the negative-definite Danielewski-type form, would kill the argument. That flip needs the Dg sign opposite to the complex orientation, and Lemma S together with the H=2 review excludes it. The oracle also shows that for a_i>=3 the congruence g_i Pi/a_i == 1 is compatible with m_i integral only in the E<0 (mirror) orientation, which confirms the packet's convention.
5. Positive class. Z=g2a1 Sigma_1-g1a2 Sigma_2 is orthogonal to v. Z^2>0 makes Z nonzero in H2(W), so b2+(W)>=1 without any injectivity assumption. Symbolic check at H=4: Z^2 is as stated, and det(Dg-/+Pi v v^T)=prod(g/a)(1-/+Pi sum g/a).
6. Stein domain and L-space. The resolved core has H disjoint minimal chains and no (-1)-curve, and every compact curve is exceptional. The mixed Luna review checked BdO (2') and Prop (2) for a disconnected exceptional set, and the H=2 review checked transport of the whole inner core with its collar. OS G&T 8 (2004) Thm 1.4 gives b2+=0 for symplectic fillings of L-spaces, and lens spaces of either orientation are L-spaces. I did not re-open the PDFs; the quote-checks are inherited from both Luna reviews.

## (B) no-go
det Q<0 and Dg>0 give signature (H-1,1). The trace contains classes of positive and of negative square, so any closed manifold containing it (either orientation) is indefinite and Donaldson's hypothesis fails. Retired implication: "Donaldson on a closure of the trace or core". Donaldson applied to a manifold containing at most one Sigma_i is not covered, but it cannot see Z either.

## Controls
- C*xC: the source boundary S1xS2 has no S3 Seifert count, so the argument fails at (a).
- Fold cusp and Briancon: no Y corner or mate, so (1) is unavailable.
- Danielewski: no Keller slope (1) or transfer (5), and its trace is negative definite, the one sign scenario that step 4 shows fatal. I did not recompute its trace.
- C3 control: no 4-dimensional Stein filling or Heegaard Floer input.
In each case the failure sits at the plane (source S3=dB4) or the mate (Jacobian corner order and fibre-degree-one transfer) input.

## Oracle (independent code path)
oracle_gauss.py re-enumerates H=3 data from (1),(3),(4) with its own loop: 22 (t,A,a) classes. It realises S3 as orbits of (e^{iq th}z1, e^{ip th}z2), orients it as the mirror, and takes each K_i as a fibre of multiplicity a_i. It draws C_i on a thin torus about K_i in the class (mu_i+g_i h)/a_i and measures every pairing, including the framing pushoffs, by a discrete Gauss integral. Inertia comes from exact Fraction diagonalisation. Six cases cover every (t, #exceptional K) pattern: (0,0),(0,1),(0,2),(1,0),(1,1),(2,0). In all six: Gauss values are within 0.05 of integers; lk(K_i,K_j)=-Pi/(a_i a_j); lk(h,K_i)=-Pi/a_i; Q=Dg-Pi v v^T exactly; Z^2 as claimed; inertia (2,1); E_Y!=0. Each run: timeout 120, exit 0.

## Non-claims
Special or reducible ends, other RED cells, unrestricted JC2. No authoritative status is changed.
