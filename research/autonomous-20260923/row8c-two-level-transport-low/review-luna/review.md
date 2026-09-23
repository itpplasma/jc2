# Independent Luna review: row 8c two-level Q-side transport control

- VERDICT: PASS, with the exact Q-side scope below.
- REVIEWED SCOPE: frozen `proof.md`, `witness.json`, and `verify.py` at base `09c9d1867d959ce422b64fe24a1f92f0884e4b06`, worktree patch SHA-256 `0c5019112d351805508f45df50861d91f4756a02855e39219e81a3f30280a77d`. I checked the frozen file hashes against `freeze.json`; they match.
- CLAIM: the specified connected Q-side cover of the marked P2 cable space, with outer lattices \(\Lambda_T,\Lambda_2,\Lambda_3\), inner menu \(R9,R9,M36\), and the stated V and boundary-2 fillings, can transport the V meridian to the pinned \(\pm(23,15)\) slope. Thus a contradiction based only on those Q-side data and a forced mismatch of that slope is unavailable. The single-piece \(\Lambda_2=\langle(18,0),(0,1)\rangle\) option is excluded by the same phase condition.
- FIRST BAD BRIDGE: none in this scoped claim.

## Evidence

The packet hashes match the freeze. I reran
`timeout 120 python3 research/autonomous-20260923/row8c-two-level-transport-low/verify.py`; it exits 0 and reports the 54-sheet cover, torus lattices, inner menu, rank-one rational homology, and kernel ratio.

I separately reconstructed the permutation checks from the saved witness with a fresh word interpreter and a breadth-first orbit search, without importing the packet verifier. The permutations satisfy \([X,Y]=1\), \(t^3=X^2Y^3=H\), and the marked word \(m=t^{-1}XY\). The generated action is transitive on all 54 sheets; the cycle data are \(H:9^6\), \(t:27^2\), and \(m:1^{18}36^1\). The missing slope \(m^4H^{-1}\) fixes the 36-cycle orbit. The three \(\langle X,Y\rangle\)-orbits have sizes 9, 18, and 27; the stated lattice generators fix their representatives, and their determinants equal these orbit sizes, so the stabilizer lattices are exactly the displayed ones.

The phase calculation is consistent with the witness. Summing rotation phases over the six H-cycles gives \(\Phi(t)=2\), \(\Phi(m)=1\), and \(\Phi(a)=3\) for \(a=XY=tm\). The three outer orbits contribute \(s_T=8,s_2=2,s_3=2\), as claimed. In particular the corrected \(\Lambda_2=\langle(18,0),(14,1)\rangle\) has the required phase, whereas the proposed single-piece lattice has \(s_2=1\) and fails it.

For transport, the peripheral vectors are \(U_T=a-8h=(-15,-23)\), \(U_2=2a-2h=(-2,-4)\), \(U_3=3a-2h=(-1,-3)\), and \(H=9h=(18,27)\). The inner sections sum to \(6m-h\), while the outer sections sum to \(6a-12h\). Using \(a=m+t\) and \(h=3t\), their difference is \(-9h=-H\), giving the stated oriented pair-of-pants relation. This calculation is on the unfilled cover; it does not assume that the base map extends across the inner fillings.

In the \((U_T,H)\) basis, the V meridian vector \((3,-2)\) is \(13U_T+11H\), while the boundary-2 filling is \(U_2\). Eliminating these using \(U_T+U_2+U_3=-H\) leaves the primitive boundary-3 meridian \(13U_3+2H\). Its target vector is
\[
13(-1,-3)+2(18,27)=(23,15).
\]
The topological filling description supports the algebraic kernel: the V filling adds a cone of order 13, the \(U_2\) filling is regular, and the remaining disk-base Seifert piece with one cone is a solid torus.

Both completions have the claimed slope intersections. In the \((U_3,H)\) basis, \(\mu=(13,2)\). The unknotted filling slope \(\lambda=(6,1)\) has determinant 1 with \(\mu\). For the trefoil completion, \(H_1=(45,7)=3\mu+\lambda_K\), where \(\lambda_K=(-33,-5)=H_1-6\mu\), and \(\det(\mu,\lambda_K)=1\). Its boundary fibre is the trefoil slope \(6\mu+\lambda_K=H_1\). These are valid topological S3 completions of this Q-side piece.

## Conditional suffix and non-claims

The exact Q-only mismatch route is killed: the marked Q-cover and fillings admit the pinned transport, including both an unknotted and a knotted topological S3 completion. The old single-piece \(\Lambda_2\) choice is ruled out, but its multi-piece replacement realizes the phase constraint.

This does not construct the complementary P1/P2 covering regions or a complete Keller source map. The arbitrary solid torus and trefoil-exterior completions establish topology only; they do not produce the required deeper cover. In particular, the actual-source Kp admission remains open, as do Kc and the wider row 8c pattern. No JC2 proof or counterexample follows.

- REOPENING CONDITION: to settle Kp, construct or exclude the complementary P1/P2 lifts with their marked meridians inside this same S3 source. Kc requires a separate actual-source argument for the collapsed P1 region.
