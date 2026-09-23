# Fresh review: R1 CAP adapter is excess-free (w7r2-r1-yside-fibration-cap)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for the load-bearing claim: under SP1-SP3 + coprime frame 2<=r<s + actual C/201-202, C/126 interfaces, the CAP contract of FA/06 s.5 and SP4' hold for every I. The fibration part s.1(a)-(c) is CONDITIONAL on quoted-unchecked inputs and not load-bearing.
- REVIEWED: proof.md (114 lines) and check_danielewski.py as on disk at base 337af69e (untracked author files, dirty tree); not edited.
- RECONSTRUCTED INPUTS: CAP adapter second review s.1-6 (slack-one-445e31a3-astra/review-cap-contract-second-20260921-db811329/review.md); 01-source-extension.md s.2-3; 03-marked-collar-repair.md s.0,3,4; one-smooth-prime-cap.md SP1-SP4 and s.1; rank-one-normalizer proof.md s.0,1,4,5 and its review+followup; rank-zero (Stein-trace) proof.md s.0 and its review verdict.
- DEPENDENCY CLOSURE: all inputs are IPWS (adapter, marked cap, rank-one s.1 retained deck, Stein trace, C/201-202, source-index formulas (1.2)). No new unreviewed input enters the CAP part.
- CONSEQUENCE: FA/06 leaf I.MB2.cop.rigid.1p (hM=1, Y smooth, f=1, M=A1, coprime) loses its only COND item H_cap(I>=2); it is excluded at SP1-SP3 scope by the Stein-trace consumer. The residue moves to the partition leaves (sg, f2, 2p, np).
- ORACLE: review-opus/oracle.py (sympy corner Jacobian over random (r,s,e,k); brute-force F_p counts for Danielewski, p=5,7,11,13; SP4' divisibility enumeration). All PASS. Author checker also rerun: PASS.
- CONTROLS: fail at the lines stated in the author card (checked below).
- FIRST BAD BRIDGE: none in the CAP/SP4' part. Minor misattribution in table row 2 (positivity does not need residue one; residue one is used for exact pole orders r,s).
- NON-CLAIMS: SP1-SP3 not derived for any I>=2 source; no JC2 claim; the fibration statements (b),(c) are not promoted.

## 1. Where I=1 enters the producer chain (confirmed)

01-source-extension.md: I=1 is used in s.2 lines 66-94 ((4) mu<=2e, (5) mu=2e, d=e, J=e-1, c=1, L=0),
in s.3 lines 102-147 (the local germs (7),(8), cusp exponent v=1, Y smooth, M=A1) and line 147 (SP4).
These are exactly the producers of SP1, SP3, SP4. The adapter review lists them as HYPOTHESES
("Reviewed scope and hypotheses", lines 62-80); the "one finite cusp exponent" there is used only to get
M=A1, which SP1 now assumes. Its scope sentence "I=1 multibranch sector" is a label of the input, not of
any step. Confirmed.

## 2. Adapter s.1-6 reconstructed without I

- s.1 (projective S, pi_bar^-1(A2)=Y): normalization of P2 in C(x,y) restricts to Y; resolve only over
  L_inf because Y is smooth. Uses SP1 only.
- s.2 (one transverse end): S0-Y = supp pi_bar^*L_inf (since pi_bar^-1(A2)=Y), connected by nef+big/Hodge
  index; boundary of X=A2 is a rational tree (C/201-202); Mbar is a vertex outside the connected subtree,
  so one edge. Positivity of Mbar.A = deg(Mbar->Cbar)(Cbar.L_inf)>0 needs no residue hypothesis; residue
  one (SP3) plus M=A1 gives M -> C^nu = A1 finite birational, hence iso, hence pole orders exactly r,s.
  No I.
- s.3 (retained ends separated): embedded resolution with centres on S0-Y. No I.
- s.4 (S3 plumbing): common resolution with source P2, identity on X=A2. No I. (Plane enters.)
- s.5 (corner): I recomputed dP^dQ for P=u^-r(A0+u^k w^e), Q=u^-s: it is s e u^(k-r-s-1) w^(e-1) (oracle
  check 1), so A=k-r-s-1. div omega on Y is (e-1)M: omega is a unit on X (Keller) and M has index e.
  Projective regularity of P/Q gives k+s-r>=0. No I, no mu=2e.
- row 6 (k=eb+r+s-1): div omega.Mbar=(e-1)(-b)+A (only E1 meets Mbar in the boundary, and on Y the
  divisor is (e-1)M), adjunction K.Mbar=b-2, so A=eb-2 and k=eb+r+s-1. Agrees with 03 eq. (0).
- s.6 / 03: the collar isotopy (Lemma A), log-collar, disk surgery and slope (7)-(9) use the corner, the
  one end, and trivial fibre monodromy. SP4 enters 03 and one-smooth-prime-cap s.1 only at Z(Gamma)=1 =>
  rho(h_t)=1 (grep: SP4 appears only at contract lines and that step). The rank-one review (line 126-132)
  independently confirmed this single SP4 entry.

## 3. SP4' without I

rank-one proof.md lines 64-111: z=rho(h_t) central in the transitive image; orbits all of length o;
z preserves R=Fix(sigma), R_beta, F_y, hence o | mu, d, e, n_y, Delta_y; (1.2) mu-1=e+sum Delta_y gives
o | 1. (1.2) is the reviewed source-index identity (review-source-index-663c97d4) at arbitrary branch
multiplicity; e=sum a_j f_j with c=1 needs only SP3. The rank-one review/followup passed this at
arbitrary multiplicities and states no I bound; H3 (rank one) is not used in s.1. Oracle check 3 confirms
the arithmetic (no o>=2 for mu<=24).

## 4. Consumer applicability

Stein-trace proof.md s.0 assumes exactly (H1)-(H2) + C/201-202, C/126 + marked cap of 03 with the
retained-deck SP4 replacement; imports rank-one s.1, s.4, s.5 degree-free corollary (H3-free, reviewed
line 61). grep finds no mu=2e, cusp, or I restriction in it; its review scope excludes only several
primes, higher residue, singular Y, reducible support, special infinity. The leaf definition in FA/06
(line 416) is precisely these predicates, so the COND is discharged. "No isolated omissions" is
automatic (complement of an affine open in normal Y is pure codim one).

## 5. Fibration part and Danielewski model (not load-bearing)

Pic(Y)=Z via O(Y)*=O(X)*=C*, Pic(A2)=0, Y smooth: correct. chi(Y)=2, pi1(Y)=1: correct. (b),(c) are
valid given Miyanishi-Sugie/Fujita existence, disjoint-A1 fibre structure and AMS, all QUOTED-UNCHECKED;
status CONDITIONAL. The complete-type and horizontal-M gaps are correctly flagged. Danielewski:
independently confirmed |Y(F_p)|=p^2+p, |L1|=p, phi bijective F_p^2 -> Y\L1, empty singular locus
(p=5,7,11,13). It is a non-Keller geometry check only, correctly labelled.

## 6. Controls

- Briancon: no mate, no Y; SP1 fails at row 0. Correct.
- C*xC (PP): X is not A2; s.2 tree/one-end and s.4 S3 fail (plumbing boundary is not S3), O(X)*!=C*.
- C3 (docs/control-normalization.md): 3-fold; Hodge-index one-end (s.2) and S3 plumbing (s.4) are
  surface statements; fails there.
- RK (ideas.md s.3): Omega != C2, so SP1 (Y\M=A2) and s.4 fail; the argument needs the full plane.
- Henon: mu=1, no M, e>=2 fails (SP3). Correct.
The decisive plane input is s.4 (S3 from X=A2) and s.2 (rational tree of A2); the decisive Keller input
is div omega=(e-1)M (row 5/6) and (1.2). Every control lacking the plane or the mate fails there.
