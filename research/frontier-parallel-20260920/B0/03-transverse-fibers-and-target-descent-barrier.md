# B0 — Transverse target fibers and the target-only descent barrier

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED / derived consequence of reviewed inputs**.
No execution or independent review receipt is claimed.

Pre-write live main: `87802390459787e3087105f937149e2b8cb41c16`.
The live comparison from `9bb084063710bc6f58dba2f2850232ec18a80c4b` changes no external B0 dependency. Note 02 was committed at `d09f727b6c8e96ef8134da2aa52d56a92b98d813` and verified remotely.

## 1. Exact inputs and scope

Keep the literal polynomial RNS pair, original source coordinates and notation of notes 01-02. In particular

    H=M^d, M=x^p y^q, p,q>0 coprime, p!=q,
    u=dp, v=dq, h=u+v,
    1<r<s, gcd(r,s)=1, beta!=0,
    in_w P=H^r, in_w Q=beta H^s for every positive w,
    J(P,Q)=1.

Let F(Z,T) be a minimal-target-total-degree transverse observable from Theorem 3 of note 02, and G=F(P,Q). That theorem is an AUTHOR-PROOF dependency, not an independently passed input.

The no-companion and degree-descent claims below additionally consume this precise reviewed theorem:

> If A,B in C[Z,T] have J(A,B) in C*, and (a,b) is a coprime positive unequal weight with a>1 and b>1, then in_(a,b) A is a monomial.

This is exactly the exclusion of nonmonomial unequal positive faces proved in sections 1-2 of
`research/general-pq-carry-20260911/r16/u5-positive-weight-cancellation/09-unequal-weight-face-certificate.md`.
The source proof was read at `9d8922f51444cbec57d43263654a24e8b815a77f`, blob `36975c96ae5fedfe1ca2e6b5731a4f69521cfda6`. Its original independent Luna audit was read in checkpoint 7 of `c0-terminal-referee/terminal-status.md` at commit `ddb63071eacdfc62be91e781262de0c373500e26`, blob `3da4e499b4f02cb43c728e9e18b0313c8a7e9872`. The later Sonnet structural-reduction review was also read. The input permits an arbitrary nonzero constant Jacobian and does not require the pair (A,B) to be an automorphism.

This note applies that theorem in the TARGET polynomial ring. It does not transport a signed chart or identify two source minimality notions. It does not import any Kaliman change of coordinates.

## 2. Every fiber of the minimal transverse target polynomial is irreducible

**Theorem 4.** For every c in C, the polynomial F(Z,T)-c is irreducible in C[Z,T]. This is a target-plane assertion; no irreducibility of G(x,y)-c is inferred.

**Proof.** Suppose F-c=A B with nonconstant target polynomials A,B. Both have total degree strictly below deg F=n_*. By the definition of n_*, every positive-weight initial of A(P,Q) and B(P,Q) is central. Their product therefore has central initial for every positive weight. But

    A(P,Q) B(P,Q)=G-c,

whose initial is the transverse corner gamma xy M^t from note 02. Subtracting c cannot affect that nonconstant corner. Contradiction. QED.

The same argument handles a factorization into any number of factors, repeated factors and every exceptional value c. No generic-fiber qualification is needed. It does not prove that the fibers are smooth, rational, or of constant genus.

## 3. The top target face carries the cusp relation

Set

    R(Z,T)=T^r-beta^r Z^s,
    D=deg_(r,s) F,
    F_D=in_(r,s) F.

**Lemma.** R divides F_D.

**Proof.** The leading substitution sends Z to M^(rd) and T to beta M^(sd). If F_D(M^(rd),beta M^(sd)) were nonzero, it would be a nonzero scalar multiple of M^(dD). Every lower target-weight term has strictly lower source weight at every positive source weight. Hence G would have a central initial, contrary to note 02. Thus F_D lies in the kernel of this leading substitution.

That kernel is exactly (R). To see this without an irreducibility shortcut, divide a target polynomial by the monic polynomial R in T. The remainder is a sum of monomials Z^i T^j with 0<=j<r. Their substituted exponents d(ri+sj) are distinct: a collision implies r divides j-j', hence j=j' and i=i' because gcd(r,s)=1. No nonzero remainder can vanish. QED.

In particular F_D is nonmonomial. The factor R has two nonzero monomials and cannot divide a monomial in the target UFD.

## 4. The minimal transverse polynomial cannot have a Keller companion

**Theorem 5.** There is no polynomial K(Z,T) with

    J_target(F,K) in C*.

Consequently no polynomial target automorphism can have F as a component.

**Proof.** Such a pair (F,K), at the coprime positive unequal target weight (r,s), would satisfy the reviewed positive-face theorem from section 1. Since r,s>1, that theorem makes F_D a monomial. Section 3 makes it nonmonomial. Contradiction. QED.

This strengthens the boundary stated in note 02. Under the additional reviewed positive-face input, a target companion for this particular transverse observable is not merely missing: it is excluded. Seeking one cannot close B0. The target fibers in Theorem 4 can be irreducible without the target polynomial being a coordinate; there is no conflict between Theorems 4 and 5.

## 5. No target-only Keller reparametrization lowers the original degree sum

**Theorem 6.** Let A(Z,T),B(Z,T) be any polynomial pair with J_target(A,B) in C*. Then

    deg_x,y A(P,Q)+deg_x,y B(P,Q) >= (r+s)h
                                      =deg P+deg Q.         (1)

The target pair need not be an automorphism. Thus (1) applies, in particular, to every lawful polynomial target automorphism of the fixed RNS pair.

**Proof.** The reviewed positive-face theorem says that both A and B have monomial (r,s)-initial forms. Consequently no leading cancellation occurs after substitution, and

    deg_x,y A(P,Q)=h deg_(r,s) A,
    deg_x,y B(P,Q)=h deg_(r,s) B.                           (2)

Both target components are nonconstant, so each weighted degree is at least r. At least one depends on T, since otherwise their target Jacobian is zero. A polynomial depending on T contains a monomial of (r,s)-weight at least s, so that component has weighted degree at least s. The sum in (2) is therefore at least (r+s)h. QED.

The assertion is about a fixed original RNS pair. An explicit polynomial SOURCE change can alter its rectangles and its exposed positive faces; after such a change target cancellation may become possible. No assertion that source changes also preserve (1) is made.

In particular a target-only approximate-root proposal cannot lower the original ordinary degree sum while preserving a nonzero constant Jacobian. Producing H_+ in C[P,Q] would not bypass (1), and a target coordinate whose pullback had degree h would be impossible because every nonconstant component of a target Keller pair has pullback degree at least rh>h. This does not claim that arbitrary target polynomial membership of H_+ is proved or refuted here.

## 6. Exact consumer and narrowed remaining task

The universal B0 parent is not removed. The new statements eliminate a specific proposed closure mechanism at all parameters:

    target-generated transverse root
      => polynomial target companion giving a smaller Keller pair

is impossible for the minimal transverse F, and no target-only Keller reparametrization of the fixed RNS pair lowers its degree sum at all.

The surviving possibilities are therefore an original-source support contradiction, or a polynomial SOURCE operation with a proved strict decrease (possibly followed by target operations in the new coordinates). A source operation must be written explicitly and its inverse carried back to the original pair. The formal Hamiltonian flow, division by H, and initial-algebra saturation remain invalid substitutes.

The exact new contradiction data are now simultaneous: the first cancellation and Euler potential of note 01; the all-order angular transition theorem; the genuine minimal transverse G with two central derivative cofactors; and an irreducible-fiber target polynomial F whose weighted top is divisible by R. No argument in this note makes those data incompatible. That is the first remaining mathematical gap, not an unrecorded companion assumption.

## 7. Finite Luna obligations

1. Check Theorem 4 for every fiber c, distinguishing factorization in C[Z,T] from factorization after pullback into C[x,y].
2. Check the leading-substitution kernel and the monic-in-T division proof; retain beta and d, and do not replace gcd(r,s)=1 by gcd(u,v)=1.
3. Audit the exact positive-face input against note 09 and its checkpoint-7 review. The no-companion and target-only degree conclusions depend on this reviewed result, not on a classical automorphism theorem silently applied to a Keller pair.
4. Check both identities (2), the nonconstant/at-least-one-T-dependent alternatives, and the distinction between fixed-pair target operations and source changes.
5. Confirm that note 02's possible target-companion continuation is superseded by Theorem 5, while its theorems and proofs remain unchanged.

All conclusions in this packet remain AUTHOR-PROOF pending fresh independent Luna review. No shared PLAN, proof graph or route ledger was changed.
