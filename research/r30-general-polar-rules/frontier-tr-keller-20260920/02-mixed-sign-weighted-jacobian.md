# TR-Keller packet 02 — mixed-sign reduction and weighted Jacobian bound

20 September 2026. Author derivation only. Independent review required.
Does not prove TR-Keller or JC2. Companion to packets 00 and 01.

PARENT: 3, native endgame
CONSUMER: collapse Claim B1 mixed-sign places to one valuation shape, then
exclude positive leading Jacobian weight

## TERMINAL CLAIM

Notation of packets 00-01. Let q be a missing prime of a Keller pair with
N>=2 and v_q(y)<0.

**Claim B1-red.** After a source translation (a polynomial automorphism of
Jacobian 1), one may assume v_q(x)>0 whenever the residue of x in kappa(q)
is a nonzero constant. Combined with Claim B0.1, every mixed-sign missing
Keller place is equivalent to

    alpha := v_q(x) > 0,     beta := -v_q(y) > 0.

**Claim B1a.** In these coordinates, the support-minima

    m_P = min { alpha i - beta j : x^i y^j in supp P }
    m_Q = min { alpha i - beta j : x^i y^j in supp Q }

cannot both be nonnegative.

**Claim B1-W.** Let in P, in Q be the corresponding weighted initial forms,
and W = m_P + m_Q - alpha + beta. If J(in P, in Q) is not the zero polynomial,
then W <= 0.

**Claim B1-rest (open).** Surviving mixed-sign possibilities, and both-polar:

- J(in P, in Q) identically 0 (weighted-homogeneous dependence; RNS common-power face);
- J(in P, in Q) not identically 0 and W = 0, with J(in P, in Q)(u,w) = kappa;
- J(in P, in Q) not identically 0, W < 0, vanishing on the branch, lower terms give v_q(J)=0;
- both coordinates polar.

## Proof of Claim B1-red

If v_q(x)=0 and the residue of x is x0 in C^*, the source translation
tau(x,y)=(x-x0,y) is a polynomial automorphism with Jacobian 1.
P_new(x',y)=P(x'+x0,y). Chain rule gives J(P_new,Q_new)=J(P,Q)=kappa.
The place q still misses the source plane, v_q(y) is unchanged, and
v_q(x')=v_q(x-x0)>0. Packet 01 already excluded a nonconstant residue.
The swap of x and y covers the opposite mixed-sign.

## Proof of Claim B1a

Suppose m_P>=0 and m_Q>=0. Every monomial in P satisfies alpha i - beta j >=0.
For i=0 this forces j=0, so P(0,y) in C. Same for Q. Then P=p0+x P1,
Q=q0+x Q1, and J is divisible by x, contradicting kappa in C^*. This is
packet 00 Claim A in the translated coordinates.

## Proof of Claim B1-W

A term x^i y^j has weight alpha i - beta j. Differentiating in x drops weight
by alpha; differentiating in y raises weight by beta. Therefore every term of
J(in P, in Q) has weight W = m_P + m_Q - alpha + beta, when that Jacobian is
not the zero polynomial.

The remainder P - in P has strictly larger support-weight, and likewise for Q.
Cross terms in J(P,Q) therefore have weight > W. Hence the lowest weight in
the polynomial J(P,Q) is exactly W if J(in P, in Q) is not identically zero.

A constant kappa != 0 has weight 0 and v_q(kappa)=0. If W>0, every term of
J(P,Q) has weight at least W>0, so v_q(J)>=W>0, which is impossible.
Vanishing of J(in P, in Q) at (u,w) can only increase the actual valuation.

Thus J(in P, in Q) not identically zero forces W<=0.

## Controls

F_m has alpha=(m-1) beta on the escaping sheet, m_P=alpha, m_Q=-beta, W=0,
and J=1+m x y^{m-1} nonconstant. B1-W does not fire. Automorphisms have no
missing prime. G_N is not quasi-finite.

## FIRST GAP

B1-W does not exclude W=0 or W<0, and it does not exclude J(in P, in Q)=0.
The last is the GGV/RNS common-power face; it is not a new closer.
Do not infer TR-Keller.

## EVIDENCE CLASS

AUTHOR-PROOF for B1-red, B1a, B1-W.
OPEN for B1-rest and TR-Keller.
NOT INDEPENDENT-PASS.
