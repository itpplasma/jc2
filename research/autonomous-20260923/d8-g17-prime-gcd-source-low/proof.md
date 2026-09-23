# The d=8, G=17 chart survivor is excluded

Status: AUTHOR-PROOF, awaiting fresh independent review. Consumer: the reviewed Theorem T chart survivor. This removes G=17 only; G=16, degree P=32 remains open. No chart-universality claim is made.

## Primary source check

Read directly from the publisher-version scan: Shreeram S. Abhyankar, notes by Marius van der Put and William Heinzer, updated by Avinash Sathaye, *Some remarks on the Jacobian question*, Proc. Indian Acad. Sci. (Math. Sci.) 104(3), August 1994, 515–542, DOI 10.1007/BF02867118. Primary repository: https://repository.ias.ac.in/101/ ; PDF https://repository.ias.ac.in/101/1/336.pdf . Downloaded 2026-09-23; retained as sources/ABH94.pdf (SHA-256 b641e2eddc9ab15a416d7654ff44f2e7a265c1891215f8d9ae544540292b6b9d).

Visual read depth: title page 515, section 3 assumptions on 523, continuation and weighted-degree definitions on 524, Theorem 3.6 statement and beginning of proof on 530. The theorem's proof and antecedent lemmas were not independently audited.

Section 3 assumes an algebraically closed field of characteristic zero. Its Jacobi condition is df wedge dg = theta dx wedge dy, with theta a nonzero field element (clarified on page 524). Theorem 3.6, page 530, concerns f,g in k[x,y] whose degrees n,m obey BOTH n not dividing m and m not dividing n. Its conclusion is exactly: “Then GCD(n, m) cannot be 1, a prime number or 4.” The first proof sentence explicitly uses ordinary degree (1,1); these are total polynomial degrees, not degrees in one selected variable. There is no minimal-counterexample assumption, degree ordering, or monicity hypothesis in its statement. The registry ABH94-T36 is correct at this scope.

## Actual-source adapter and proof

Take a hypothetical noninvertible plane Keller pair in the exact polynomial source chart C[f,u] of the reviewed Theorem T. Let Qtilde=Q-E(P) be its reduced polynomial mate. Subtracting E(P) preserves the nonzero constant Jacobian and invertibility equivalence. Theorem T at d=8, g=4, r=2, G=17 gives

    deg_(f,u) P=34,  deg_(f,u) Qtilde=17s,
    s=n/g a positive odd integer.

All displayed total degrees are in this SAME global polynomial source coordinate system. Using ABH94 here requires no comparison to degrees in any earlier source frame: the theorem applies to any pair in this polynomial ring.

If s>=3, then 34 does not divide 17s because s is odd. Also 17s does not divide 34 because s>=3 cannot divide 2. Euclid gives gcd(34,17s)=17 gcd(2,s)=17. Apply ABH94 Theorem 3.6 with (x,y)=(f,u) and its (f,g)=(P,Qtilde). The prime gcd contradicts its conclusion.

If s=1, ABH94 cannot be applied directly: 17 divides 34. Instead Qtilde has total degree 17. Let H be its nonzero homogeneous top form. Choose a nonzero vector v with H(v)!=0 and any vector w linearly independent of v. The invertible linear substitution (f,u)=w F+v U makes deg_U Qtilde=17, since the U^17 coefficient equals H(v); total degree cannot exceed 17. The transformed pair (Qtilde,-P) is Keller with a nonzero constant Jacobian. Apply the reviewed prime-source-degree corollary of Theorem C_cop with first coordinate Qtilde and distinguished variable U. Its polynomial target reduction terminates at positive U-degree not divisible by 17; primality makes that degree coprime to 17. C_cop gives a polynomial inverse. Undoing the linear source substitution, target swap/sign, and Q reduction gives a polynomial inverse for the original pair, contrary to noninvertibility.

Thus no noninvertible pair in the reviewed chart has d=8 and G=17. The exact implication proved is the removal of the degree-34 branch from T's smallest composite survivor. The degree-32 branch has G=16 and is untouched.

## Hypothesis controls

The s=1 divisibility exception is real and cannot be silently discarded. The tame plane automorphism P=f+(u+f)^34, Q=u+f has Jacobian 1 and total degrees (34,1), whose gcd is 1; ABH94 does not apply because 1 divides 34. Likewise P=f+u^2, Q=u+P^2 is a Keller automorphism of total degrees (2,4), with prime gcd 2; the divisibility guard prevents a false exclusion.

For even s the proposed prime-gcd arithmetic is false: gcd(34,17s)=34, and 34 divides 17s. For G=16 and odd s>=3, the same nondivisibility calculation gives gcd=16, which is outside ABH94's forbidden list. These isolate exactly the new exclusion.

The three-dimensional normalization control in docs/control-normalization.md is outside both inputs: ABH94 is a two-variable polynomial theorem and C_cop uses a one-variable formal fibre and an original-plane polynomial line section. No dimension-free claim is used. The Laurent control in C_cop's reviewed packet is outside C[f,u] and cannot replace the actual global source chart.

## Frozen dependencies

Base commit: 471bded6192a30024ac9cfe607c4f0661b59c6d2. Origin fetched before writing. Files read unchanged at this base:

- research/coord-20260922/bb7-c3-faber-prime-degree/proof.md: SHA-256 4c860ea1de5d19a4d9f1e8fe14a43714ee6f58559eb6bb6af499abadcfa00365.
- Its review-luna/review.md: SHA-256 8395c4fc961cd7d11062bfbad3c5d9d15427636fd2be0c82587fe1c631793df3.

The present adapter depends on their reviewed T degree transfer and C_cop prime-degree corollary. It does not re-audit those proofs. Source-check status is QUOTED-CHECKED; the new adapter remains AUTHOR-PROOF until an independent reviewer passes it. No finite arithmetic experiment is needed: the Euclidean identities above establish all positive odd s.
