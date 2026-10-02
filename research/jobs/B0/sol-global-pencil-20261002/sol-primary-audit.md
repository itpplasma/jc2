# Primary-source audit: exact differential and rational pencil routes

Author evidence only; independent review is required before promotion.
Consumer: B0_NEW_GLOBAL_INPUT. This file supplies a scoped literature audit,
a surviving source-global polar-end input, and a precise primary-text block.
It does not supply the requested BOTH-output marked infinity allocation.

## Freeze and read depth

Exact base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
SHA-256 of `git diff HEAD --binary` before this untracked output was written:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
Other agents' edits are preserved. No commit, push, host, or cluster operation.

Read the mathematical contract; ran `proof_context.py status`.
Searched local `literature/` by author/title/identifiers before web access.
Only Chau2004 matched locally. Original/corrigendum Heitmann PDFs were absent
also from the local recovery/quarantine trees, Downloads, relevant caches,
and indexed filename search. The two absent Chau sources were downloaded
once to gitignored `literature/`; no primary PDF is committed.

Primary sources and SHA-256:

- Chau, *Note on the Jacobian condition and the non-proper value set*,
  Ann. Polon. Math. 84 (2004), 203–210; local published PDF,
  `literature/chau-2004-note-jacobian-nonproper.pdf`:
  `68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`.
  Read printed pp.203–204, theorem and corollaries; not its full proof.
- Chau, *Pencils of irreducible rational curves and plane Jacobian conjecture*,
  Ann. Polon. Math. 101 (2011), 47–53; published PDF,
  `literature/chau-2011-pencils-irreducible-rational-published.pdf`:
  `7b9c383c280dd8fd8c7262d0c1d57aaac2ba40a450ed283f5e93443a51300c29`.
  Entire theorem, two lemmas, proof, and references read, pp.47–53.
  Source: https://www.impan.pl/shop/en/publication/transaction/download/product/85398
- Chau, *Plane Jacobian Conjecture for rational polynomials*,
  arXiv:0804.3172v3, dated 23 May 2010, six pages:
  `literature/chau-2014-two-rational-polynomials-0804.3172v3.pdf`:
  `1d7866640620f426e47c6ba151242edc74306c5475ac8a45b58b4d50ab9e5acd`.
  All six pages read. This is the final author version, not a claimed
  page-for-page comparison with the 2014 published article.
  Source: https://arxiv.org/pdf/0804.3172v3
  Publisher identifies the later title *Jacobian Pairs of Two Rational
  Polynomials are Automorphisms*, Vietnam J. Math. 42 (2014), 401–406,
  DOI10.1007/s10013-014-0088-9, and confirms the BOTH-generic-rational hypothesis:
  https://link.springer.com/article/10.1007/s10013-014-0088-9
- The supplied exact elliptic control, `sol-curve-control.md`:
  `d618b54dd3cf98b96c5996d7bbf67d61bbf2371107cf998e71d9463dcc43f230`.

## Exact source adapter and the meaning of canonical

Work over C with actual P,Q in C[x,y] and J(P,Q)=kappa nonzero.
For any nonzero (a,b), choose u,v with av-bu=1 and put
L=aP+bQ, M=uP+vQ. Then J(L,M)=kappa; L has no affine critical point.
On every connected component of L=c, the residue form

    eta_L = dx/L_y = -dy/L_x

patches to a regular nowhere-zero differential. These expressions are
interpreted on their respective charts, not by assuming L_y never vanishes.
The exact differential identity is

    dM = -kappa eta_L.

Thus its primitive is the restriction of the single polynomial -M/kappa,
valid uniformly across c. It is the affine plane residue/dualizing form.
On the smooth projective completion it is generally meromorphic, with
zeros and poles supported at the punctures. It is not necessarily a
holomorphic differential on that completion. A nonzero holomorphic form
on a complete curve cannot be an exact rational differential: a pole of a
primitive creates a pole of its derivative, and a pole-free primitive is
constant. That argument does not apply to meromorphic eta_L.

The supplied control proves the distinction sharply. For
F=x^5(1+x^3)y^2-1 and q=-x(1+x^3)y/3, every smooth F=c, c!=-1,
has genus one and six punctures, with eta_F=d(q/(c+1)). On F=0,
its divisor on the completion is 2A_+ + 2A_- - 4O.
It is therefore exact and nonzero on the affine curve, yet not holomorphic
on the completion. The control has J(F,q)=-(F+1); its exceptional fibre
F=-1 is reducible/nonreduced. It does not satisfy the Keller adapter.

## Chau2011: precise conditional consumer

Published Theorem1, p.47, assumes a polynomial map C^2->C^2 with finite
fibres AND irreducibility and rationality of EVERY curve aP+bQ=0 indexed
by P^1. Under those hypotheses the following are equivalent: the origin
is a regular value, the Jacobian is a nonzero constant, and invertibility.
The proof of the nonzero-Jacobian implication is on p.52.

For the actual Keller map, finite fibres follow from the invertible affine
differential: each fibre is zero-dimensional, hence finite. The Jacobian
condition is supplied. The all-member irreducible/rational hypotheses are
not supplied by the differential identity. Translating the target moves
the pencil centre but does not supply those hypotheses.

Lemma1, pp.49–50, already assumes a GENERIC irreducible rational pencil
curve. It gives sum_lambda(r_lambda-1)=h_infinity+sum_b h_b-2 on a
resolution of the ratio map (P:Q), with B=F^{-1}(0,0). Rationality gives
the compact generic fibre P^1 before the Euler calculation. With all
members irreducible, the sum is zero and h_G=2; Lemma2 then separates
horizontal components by their joint P,Q limits. This is a valid suffix
once the missing rationality/irreducibility input is supplied. It cannot
be run backwards as a rationality producer.

Here h_infinity counts horizontal DIVISOR COMPONENTS of the ratio map;
it is not the number of punctures of a fibre and is not a number of
mate-polar ends. The proof retains the distinction between joint limits
(infinity,infinity), (0,0), and nonconstant joint limit maps.

## Chauv3: BOTH-rational consumer and genuine surviving producer

Theorem2, author p.1, assumes a Keller pair and rationality of BOTH P and
Q, meaning irreducible genus-zero generic fibres. It concludes inversion.
Its proof is pp.4–5. Lemma1, pp.3–4, compares generic genera under a
DEGREE ORDER; in particular it carries already-known rationality of Q
to the relevant lower/equal-degree pencil members. It does not prove
that either arbitrary Keller component is rational.

With both rational hypotheses, the ratio pencil becomes a P^1-fibration;
a multiplicity-one component in its special fibre and its boundary tree
then force one polar branch. Constancy of the polar count propagates
this to all fibres, after which Razar's conditional consumer applies.
The p.5 two-polar claim for a map with only one rational component is
announced for future discussion, without a proof there. Earlier versions
are expressly acknowledged to contain serious mistakes; no earlier
stronger assertion is imported.

Theorem4, author pp.2–3, DOES supply an unconditional Keller-source input:
the germs Pol(P,c) of Q-polar branches in P=c form a locally analytically
trivial family over EVERY finite c. For fixed c0, choose a disc Delta and
R so that Delta x {|v|>R} misses the nonproper value curve. This is
possible because its components tend jointly to (infinity,infinity),
using Theorem3/p.2 (and the primary Chau2004 theorem).
The actual map over that strip is an unbranched analytic covering;
projection over the simply connected disc gives the branch-germ fibration.
Thus the number of Q-polar branches is independent of c, including
special fibres. Apply the same statement to each fixed GL2 pair (L,M).
This produces actual M-polar branch germs and preserves their carrier.
It does not cover punctures where M has a finite limit, compare different
GL2 frames, force rationality, or allocate BOTH-output marked divisors.

## Heitmann: exact fresh primary-text block

Canonical references: *On the Jacobian conjecture*, JPAA64 (1990),35–72,
DOI10.1016/0022-4049(90)90005-3; corrigendum JPAA90 (1993),199–200,
DOI10.1016/0022-4049(93)90130-L. Neither primary PDF was obtained here.
Their theorem quantifiers, original notation, and proof therefore have
NOT been freshly audited in this pass, and no PDF hash is invented.

The project-authoritative HEIT93-CORR record says that Theorem2.5's proof
is flawed and its replacement adds irreducibility of f-gamma for every
gamma. Its local adapter describes an EQUIVALENCE with JC2, not a proof
of the desired exactness-to-genus-zero assertion. The archived quote
locates the original flawed proof at pp.52–53; the corrected item is
pp.199–200. These are retrieval leads, not a fresh primary certification.
The registry adapter writes dx/f_x, whereas the requested plane residue
is dx/f_y; do not transfer that literal denominator without the original.

Retrieval evidence: the Unpaywall API identifies the original as publisher
open archive; Elsevier's own corrigendum metadata says openArchiveArticle
true. Its API returns bibliographic metadata only; view=FULL returns401;
the PDF endpoint/CDN return403. A normal publisher fetch yields an access
page; a headless browser yields a human captcha. No authenticated session
or captcha was bypassed. Source access, not mathematical computation,
blocks the requested fresh exact Heitmann audit.

## First unsupported bridge, surviving suffix, residual

The first mathematical gap is eta_L exact => generic genus zero (or the
stronger all-member rational/irreducible pencil admission). It is false
for arbitrary smooth affine plane curves and smooth polynomial families,
as the supplied named elliptic control demonstrates. The actual simultaneous
constant-J hypotheses may matter, but the audited Chau consumers do not
prove that missing implication. The corrected Heitmann equivalence is
not usable as an independent source producer on the available evidence.

Surviving source facts are the uniform polynomial primitive for each
fixed pencil pair, all-finite-fibre smoothness, joint-infinity geometry
of nonproper components, and analytic constancy of the actual mate-polar
branch germs for every finite fibre in a fixed frame. Rational-pencil
horizontal counts and the one-polar-branch suffix remain conditional.
No theorem here supplies the requested source-produced BOTH-output marked
infinity allocation, and no total-RH identity substitutes for it.
