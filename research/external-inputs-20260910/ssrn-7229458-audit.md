# Full-text audit of SSRN 7229458

10 September 2026. Source-based mathematical audit, with independently written counterexamples and repairs. This is not an independent human review or a Lean proof. It does not refute JC2; it invalidates the claimed proofs in this particular supplied text.

## Source and version

Lukasz Matysiak, *The Jacobian Conjecture in Dimension Two and the Role of the Condition 5''_s*. The user supplied `ssrn-7229458.pdf`: 19 pages, 325764 bytes, SHA-256

    32df180419ae5125943bef65f27da65aef72c501962be50a880b61fe51464722

All page references below use the printed page numbers, which equal PDF page numbers. The entire supplied text was read; the critical mathematical statements were checked against rendered pages, not just extraction. The public landing page still returned HTTP 403, but that no longer limits this audit: the uploaded bytes are the source. No assertion about a later online revision is made. The PDF and its proof prose are not republished in the repository. Only this original analysis, mathematical statements needed to identify the errors, original checking code, and source metadata are ingested.

This supersedes the earlier NOT RETRIEVED status for **7229458 only** in `squarefree-audit.md`. The companion SSRN 7229398 and references [8] and [9] have not thereby been supplied or verified. No verdict on their unseen formulations follows.

## Decision

**Do not use this manuscript as a positive proof input.** Its literal Definition 2.1 fails for the identity automorphism. Its first claimed proof finishes by confusing injectivity of a ring homomorphism with surjectivity. Its second proof assumes the universal condition it needs and then switches between two different quantifiers. Appendix A also contains false abstract monoid implications, with an explicit all-element counterexample below.

These are exhibited invalid implications, not an argument from the historical difficulty of JC2. The valid material consists of necessary facts about algebraic independence, image-ring factoriality, triangular inverses, and the Hamiltonian form of the Jacobian equation. None supplies the missing all-degree inversion step.

## 1. Definition 2.1 is false even for the identity (pages 4-5)

The source sets R=phi(A) and requires, for **every** factorization phi(f)=g*h with g,h in R and h square-free, that each square-free q dividing g divide h. Definition 3.1 makes q in R explicit.

Take A=k[x,y], phi=id, and

    f=x*y,  g=x,  h=y,  q=x.

All elements lie in R=A. Both factors are nonzero nonunits and irreducible; f itself is square-free and gcd(g,h)=1. We have q|g but q does not divide h. Thus the universal condition fails on a Keller automorphism with Jacobian 1. This does not depend on whether units are called square-free, or whether q is tested in R or in A.

Under the source's intrinsic-R interpretation the same failure occurs for every injective endomorphism in at least two variables: phi(x),phi(y) are distinct prime elements of R, and the image of xy gives the identical example. Consequently the universal premise of Theorem 6.1 cannot be established for all plane Keller maps as stated.

The same example also disproves the geometric prohibition in Sections 3 and 7: the divisor x=0 occurs in g and not in h already under the identity. It is not a pathology of a map or disappearance of a component of the whole product.

The forward direction 'automorphism implies the literal Definition 2.1' and Theorems 8.1/8.2 under that definition are false. The one-way implication 'Definition 2.1 implies automorphism' is not refuted by this example; with this impossible premise on Keller images it cannot establish JC2. This distinction matters when assigning a verdict to Theorem 1.1 versus Theorem 6.1.

## 2. Definition A.3 changes the quantifier (pages 12-13, 18)

The triangular proofs and Appendix Definition A.3 instead say that each element **admits some** suitable factorization a=b*c, with c square-free and every square-free divisor of b dividing c. This is not Definition 2.1.

In a UFD, write a=u*product p_i^e_i and choose c=product p_i, b=u*product p_i^(e_i-1). This proves the existential property, not the universal one. In the preceding example xy admits the good factorization 1*(xy), while x*y is a bad factorization for the universal property.

For any injective polynomial-ring endomorphism, R is abstractly isomorphic to the original polynomial ring. Therefore R is a UFD and has this existential property in every dimension. Even the non-Keller injection x->x^2, y->y has it. Intrinsic factoriality of the image is not equality of the image with the ambient ring.

More generally, an isomorphism-invariant property of the abstract ring or monoid R that holds for A holds for every injective image R. Such a property alone cannot provide new information about the embedding R subset A. Any implication from that property plus the Keller hypothesis to automorphy still has to prove the actual missing inversion theorem.

The earlier repository property 'a^2*b in R with b square-free in the ambient ring implies a,b in R' has different quantifiers and an ambient embedding condition. It must not be relabeled as either definition in this PDF. Its previously recorded proof and countercontrols are not a repair of this manuscript.

## 3. Theorem 5.1 proves at most algebraic independence (pages 7-8)

The source first differentiates a relation H(f,g)=0 and obtains H_U(f,g)=H_V(f,g)=0. It then treats these evaluated identities as vanishing of the polynomials H_U,H_V. That implication needs an argument; injectivity is exactly what is being proved.

There is a standard elementary repair. Choose a nonzero relation of minimal total degree. Multiplication by the inverse Jacobian over k(x,y) makes each partial derivative another relation. At least one partial derivative is a nonzero polynomial of smaller degree in characteristic zero, a contradiction. This proves algebraic independence and ker(phi)=0.

The repair works verbatim for n variables whenever det DF is not identically zero. The height-zero calculation is also valid in every dimension after algebraic independence: a polynomial domain has only the zero prime of height zero. Thus Section 9's claim (page 15) that a characteristic-zero Keller map in higher dimension can have nonzero kernel is false. No external counterexample or attribution is needed for this conclusion.

The fatal final step on page 8, repeated on page 15, is

    ker(phi)=0  ==>  phi is an automorphism.

Injectivity of the ring map does not imply surjectivity. The explicit injection k[x,y]->k[x,y], x->x^2, y->y has image k[x^2,y], with the same transcendence degree and UFD structure, but misses x. Distinct source monomials have distinct images x^(2i)y^j, proving injectivity; parity proves non-surjectivity. Its Jacobian is 2x, so it is NOT a Keller counterexample. It refutes the abstract inference made at the end of the argument. Recovering that conclusion using the Keller hypothesis would require the missing proof, not the height computation already given.

Likewise, an injective coordinate-ring map only establishes dominance of the associated polynomial map, not injectivity on points. No point-injectivity theorem can be applied on the strength of ker(phi)=0.

## 4. The second claimed proof is not independent (pages 8-11)

Theorem 6.1 assumes that every Keller image satisfies the condition and applies a cited implication. That is a conditional inference, not a proof of its universal premise. Under Definition 2.1 the premise is false by Section 1 above. Under Definition A.3 it is automatic, and the cited sufficiency theorem becomes the unproved load-bearing claim.

Corollary 6.2 explicitly appeals to Theorem 5.1. It therefore cannot provide an independent proof of that theorem. The true fact that k[f,g] is a UFD follows already from algebraic independence; it does not give surjectivity. Sections 7.3 and 7.5 supply assertions about plane curves and absence of known mechanisms, not a proof that excludes all Keller collisions or omitted boundary components.

The triangular inverses in Section 8 are correct. The ensuing inference from a square-free divisor of f to a divisor of one specified factor h is not: for the identity it would assert that x|xy forces x|y. The factorization-existence proof that follows changes the quantifier rather than fixing that inference.

## 5. Appendix A.4-A.6 have an explicit monoid counterexample (page 18)

Consider the commutative cancellative, torsion-free, atomic monoid

    H={t^n : n=0 or n>=2}=<t^2,t^3>.

Divisibility is intrinsic: t^a divides t^b exactly when b-a belongs to S={0,2,3,...}. Its square-free elements have exponents 0,2,3,5. Indeed these four have no nonunit square divisor; 4=2*2, and every n>=6 equals 2*2+(n-4), with n-4 in S.

Here is an ALL-ELEMENT proof of Definition A.3, writing a=b+c additively in exponents:

* n in {0,2,3,5}: choose b=0, c=n;
* n=4: choose b=2, c=2;
* n=6: choose b=3, c=3;
* n>=7: choose b=n-5, c=5.

In the last case every square-free element of H divides t^5: 5-2=3, 5-3=2, 5-5=0. Thus every square-free divisor of t^b divides t^c. The other cases follow directly from intrinsic divisibility. This proves the existential property for every element, not just a finite search.

Nevertheless t^2 is square-free and

    t^2 | (t^3)^2,  but t^2 does not divide t^3.

The first quotient is t^4 in H; the second would be t, not in H. Hence t^2 is not radical, disproving Lemma A.4. The atoms are t^2,t^3, and the same calculation makes the atom t^2 nonprime, disproving Lemma A.5. The distinct atom factorizations (t^2)^3=(t^3)^2 disprove Corollary A.6.

This counterexample addresses the abstract monoid statements with exactly their printed assumptions. It is not claimed to be a polynomial Keller image; such images are already intrinsically factorial by injectivity. The appendix cannot repair the main proof by these abstract implications.

Appendix A.1's square-free ascent is correct for Keller images using the unramified embedding, as separately proved in the earlier repository note. It is not true merely for arbitrary monoid inclusions: x^2 is an atom in k[x^2,y] but is not square-free in k[x,y]. Internal square-free elements in a UFD are already radical internally, independently of the proposed route through ambient divisibility. Again, internal and ambient assertions must be separated.

## 6. The PDE observation is necessary, not an inversion argument (page 16)

For fixed f, the equation f_x*g_y-f_y*g_x=c is indeed linear in g. If a polynomial mate exists, (f_x,f_y) is the unit ideal. The source's informal description of coefficients not forcing division does not prove a solvability or inversion theorem.

A precise control against replacing the missing argument by nonvanishing of the gradient is

    f=x+x^2*y,
    (1-2*x*y)*f_x+4*y^2*f_y=1.

Despite this polynomial Bezout identity, there is no polynomial g with {f,g}=1. Write g=sum_(i=0)^N a_i(y)*x^i. Comparing successive coefficients forces

    a_0=y+c_0,
    a_k'=(k-1)*a_(k-1)-2*y*a_(k-1)'  (1<=k<=N).

Induction gives deg_y a_k=k+1 with leading coefficient (-1)^k, irrespective of all integration constants. The remaining x^(N+1) coefficient would have to vanish, but it is

    2*y*a_N'-N*a_N,

whose y^(N+1) coefficient is (N+2)*(-1)^N, nonzero in characteristic zero. This contradiction covers every N. For nonzero c, rescale g to reduce to c=1.

This is a control on a proposed sufficient condition for existence of a mate, NOT a Keller counterexample and not an assertion that this exact false criterion was formulated as a numbered theorem. The correct linear-PDE identity is already present in the direct JC2 programme and does not prove polynomial inverse termination.

## 7. Effect on the current JC2/HC4 proof

The uploaded manuscript supplies no verified producer for

    r_d in radical(I_d) for all d,

nor for the source-line constant-cofactor premise in `source-line-adapter.md`. In particular, it does not justify treating source square-freeness as reducedness of the universal coefficient quotient. The finite quartic nonmembership certificates and existing direct JC2 reductions remain unchanged.

Retire this exact manuscript as a positive proof lead. A corrected version would have to fix both definitions, provide a genuinely valid surjectivity argument, and prove rather than assume the embedding-sensitive planar step. Do not restart an agent on the same injectivity-to-automorphy argument or treat changing 'every' to 'some' as a completed repair. Do not infer a verdict on the unavailable companion or on an author's other work.

Keep the current all-degree JC2 mathematical allocation. HC4 is used only through the established doubled-Keller adapter; this audit gives no reason to reopen unrelated rank classifications. The original unrestricted theorem remains unproved by this packet.

## 8. Exact replay and review boundary

`check_ssrn_7229458.py` implements the identity and triangular controls, the isolated evaluated-derivative and ring-injection controls, the numerical-monoid tests, and the PDE recurrence. Two fresh-process runs passed 924 exact checks with identical JSON. The monoid regression covers exponents through 200 and the PDE regression degrees through 8; the unbounded statements are proved above, not inferred from those bounds.

Checker SHA-256:

    d43c7e02d9c3f9980011f7369d09680a7cf1add60311111e5855842e683d5f0a

The checks use SymPy 1.14.0 and do not rely on Python assert statements that could disappear under optimization. Code and proof arguments are original to this audit. No external verification code, PDF text, or certificate archive was copied. Executed self-replay does not constitute an independent mathematical reviewer or formal-kernel certification.
