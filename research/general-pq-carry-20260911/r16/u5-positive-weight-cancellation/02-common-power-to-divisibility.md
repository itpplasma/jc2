# Positive cancellation is exactly ordinary degree divisibility

Date: 2026-09-16. Status: AUTHOR-PROOF; independent review pending. Universal existence remains OPEN. This is an exact equivalence and a scope diagnosis, not a proof of its universal premise.

## Theorem E

For a non-affine polynomial Keller pair P,Q, with ordinary degrees d,e, the following are equivalent:

1. Some strictly positive weight admits a cancellable power initial relation, in either orientation.
2. Weight (1,1) admits such a relation.
3. d divides e or e divides d.

Moreover, any relation supplied by (1) works at (1,1) with exactly the same coefficient, exponent and orientation.

Proof of 1=>2. U3 Theorem PW, read at 4124e21cec7d236416f79dc260760e45a7baed4d and independently passed by C0 at ac3fb702850ee72de56b0bdd9f344ddfc7868883, says that the prescribed target subtraction lowers ordinary degree. If deg(Q-cP^m)<e, comparison of ordinary leading degrees forces e=md and Q_e=cP_d^m. Otherwise one of Q or cP^m has a unique strictly larger ordinary degree and cannot cancel. The symmetric case is identical.

Proof of 2=>3. Compare degrees in the initial power identity.

Proof of 3=>2. Since d+e>2, the homogeneous Jacobian of the ordinary leading forms A=P_d, B=Q_e vanishes. Euler's identity gives d*A*dB=e*B*dA (the first d is the integer degree, whereas dA and dB denote differentials). If e=md, this is A*dB=m*B*dA, whence d(B/A^m)=0 and B=c A^m for a nonzero constant. Use the symmetric argument when d is a multiple of e. This proof uses no source change.

## What this excludes as a strategy

Let g=gcd(d,e), r=d/g and s=e/g. At total degree, UFD gives A=alpha H^r, B=beta H^s, deg H=g. A failed move is EXACTLY the case r>1 and s>1. It is not repaired by choosing an adjacent positive cone. Outside the axes-triangular case, note 01 proves more: the same reduced exponent pair occurs on every positive face with one coherent boundary polynomial.

Consequently the universal theorem in this assignment is equivalent to

    For every polynomial Keller pair, d|e or e|d.       (D)

The affine case has d=e=1 and is already terminal. This does not show (D). The implication from (D) to unrestricted JC2 is the elementary target-only induction written out in note 05. U4 already recorded its ordinary-degree conditional consumer in research/r16-u4-weighted-jung-20260916/02-fixed-weight-descent-and-plane-transfer.md, section 5; no novelty claim is made for that implication.

## An automorphism cannot be the requested falsifier

For a polynomial automorphism of C^2, the leading ordinary forms satisfy an integral power relation in the non-affine case. The precisely relevant primary source is:

Philippe Bonnet and Stephane Venereau, Relations between the leading terms of a polynomial automorphism, arXiv:0808.1821v1 (2008), section 5, assertion (*) and its two proofs. Read in the primary HTML at https://arxiv.org/html/0808.1821v1, section 5. The hypotheses are an algebraically closed characteristic-zero field and an ACTUAL polynomial automorphism. Their relation (*) states that, ordering the degrees, one leading form is a scalar times an integral power of the other. This is the standard degree-reduction content of Jung-van der Kulk.

Its hypothesis must not be weakened from automorphism to Keller. Applying it to an arbitrary Keller pair would assume the very conclusion under investigation.

It DOES imply the following useful falsifier contract: an explicit polynomial Keller pair with nondivisible ordinary degrees would already be a genuine noninvertible counterexample, not an innocent automorphism control. Together with note 05, this also shows that universal positive cancellation is logically equivalent to unrestricted JC2. This equivalence is not a proof of either universal assertion.

No such polynomial Keller pair is supplied here. The all-positive-fan control in note 01 fails the constant-Jacobian equation, and the rational bracket-one control in note 07 fails polynomiality of its mate. They must not be relabeled counterexamples.
