# R4 mu=11, r=4: the first surviving source mechanism

23 September 2026. AUTHOR-PROOF, a scoped reduction from reviewed results; no independent review and no exclusion are claimed.
Owner: `campaign_r4_f2_highr`. Frozen base: `7a64bc9b6f2e787069f13407053c52b011b05fa5` (`main` = `origin/main` after fetch).

## Exact proposal

**Carrier.** An actual noninvertible plane Keller map of field degree \(\mu=11\), in the reviewed target frame \(D=\{x^2=y^3\}\cup D'\), with complete nonproper support exactly these two curves and exactly two missing primes: \(E\) over \(D\) of \((e,f)=(3,2)\), and \(E'\) over \(D'\) of \((e',f')=(2,1)\). The normalization of \(D'\) is \(\mathbb A^1\), and the vertical projection degree is \(r=\deg(y|D'^\nu)=4\). These are the corrected reviewed R1/R2 hypotheses; no anonymous-cover or surrogate source is substituted.

**Claim proved here from reviewed inputs.** This actual carrier forces the generic source fibre of \(u=y\circ F\), with actual mate \(v=x\circ F\), to be a rational curve with exactly three \(v\)-poles. It therefore supplies the reviewed original-plane three-polar residue triad. A proof of the exact triad obstruction in Section 3 would exclude the r=4 carrier. The obstruction itself remains OPEN.

**Information beyond the nearest controls.** The r=3 local orbit control and the r<=2 orbit bound see only meridian action. Here both actual missing primes and the full degree-eleven source are used to compute \(R_y=12\), then the reviewed elliptic one-polar exclusion removes the alternative to the rational three-polar source. The three-polar adapter transfers that residual case to polynomial data on the unchanged source plane. The reviewed three-polar finite-family controls do not supply that original-plane triad condition.

**Consumer.** The first unresolved member of the actual R4 f=2 degree-eleven carrier, r=4. This does not address r>=5, mu>=12, or unrestricted JC2.

**First meaningful checkpoint.** Prove the nonsingular all-noncoordinate triad implication below, or give an exact polynomial counterexample to that implication. An abstract branch-cycle factorization cannot pass this checkpoint.

## Both missing primes and directional ramification

Use source variables \((a,b)\), and set \(u=y\circ F\), \(v=x\circ F\); this target coordinate swap is a polynomial target automorphism. The actual source remains \(X=\mathbb A^2_{a,b}\), and the full finite normalizer and complete nonproper support are unchanged. The reviewed R1/R2 carrier has no other missing prime. The degree of \(y\) on the cusp normalization \(t\mapsto(t^3,t^2)\) is 2, while its degree on \(D'^\nu\) is 4. Consequently the every-coordinate directional formula counts both ramification primes:

\[
R_y=(3-1)\,2\,2+(2-1)\,1\,4=8+4=12.
\]

Here the factors after \(e-1\) are residue degree and degree of the image normalization over \(y\). The five fixed sheets of each generic meridian remain among the \(\mu=11\) sheets; they are not discarded. For a generic \(y=c\), the finite normalizer curve is connected of degree 11 over the \(x\)-line. It has eight distinct finite points removed to recover the original source fibre: \(f\deg(y|D^\nu)=2\cdot2=4\) over \(D\), and \(f'\deg(y|D'^\nu)=1\cdot4=4\) over \(D'\). The local indices \(e=3,2\) determine the branching, not the count of these omitted points.

Let \(g\) be the genus of the smooth projective completion of this generic curve, and let \(k\) be the number of poles of its actual mate \(v\). Directional Riemann--Hurwitz gives

\[
R_y=\mu+2g+k-2,
\qquad 12=11+2g+k-2,
\qquad 2g+k=3.
\]

Since \(g\ge0\) and \(k\ge1\), the only possibilities are \((g,k)=(0,3)\) and \((1,1)\). The independently reviewed elliptic one-polar theorem applies to every polynomial target coordinate of an original plane Keller pair, including this \(u\); it excludes \((1,1)\). Thus \((g,k)=(0,3)\). In particular, the retained generic source fibre is \(\mathbb P^1\) minus the eight finite missing points and the three polar points. The current two-polar theorem is not being extended to this three-polar case.

## Original-plane residue triad

Apply the independently reviewed three-polar residue adapter to this same source, not to a model. With

\[
S=\mathbb C[a,b],\qquad \delta(h)=J_{a,b}(u,h),
\]

it produces polynomials \(A,B\in S\), and put \(C=B-A\). They satisfy

\[
A B C\ne0,\qquad (A,B)=S,
\]
\[
B\delta(A)-A\delta(B)=AB(B-A),\qquad
\mathbb C\!\left(u,\frac{B}{B-A}\right)=\mathbb C(a,b).
\]
The same actual source also has its polynomial mate with \(\delta(v)=J_{a,b}(u,v)\in\mathbb C^*\), and \(du\) is nowhere zero. The reviewed adapter proves that if any one of \(A,B,B-A\) is a polynomial coordinate, then \(u\) has a critical point. Hence every surviving r=4 source must have all three residue coefficients noncoordinates.

The exact source-independent triad theorem that would close r=4 is:

> For \(u,A,B\in\mathbb C[a,b]\), suppose \(ABC\ne0\), \((A,B)=\mathbb C[a,b]\), \(B\delta(A)-A\delta(B)=AB(B-A)\), and \(\mathbb C(u,B/(B-A))=\mathbb C(a,b)\), where \(\delta=J_{a,b}(u,\cdot)\). Then \(u\) has a critical point.

The coordinate cases are already reviewed. The unproved part is the case where \(A,B,B-A\) are all noncoordinates. The theorem needs no actual mate in its hypotheses; proving it would therefore contradict the actual-source submersion and exclude the carrier. Its exact cheap falsifier is a characteristic-zero polynomial triple satisfying the displayed identity, unit-ideal and birational conditions, with \(\nabla u\) nowhere zero and all three coefficients noncoordinates. Such a triple would refute this stronger triad-only bridge, but without the actual mate and complete carrier it would not realize an R4 source or refute JC2.

## Exact branch-cycle control: why the local count stops

There is an exact degree-eleven cover-of-a-line control compatible with the vertical meridian types, the cusp braid, transitivity, and the three polar ends. Extend by fixed labels 9, 10, 11 the reviewed cusp pair

\[
a=(1\ 2\ 3)(4\ 5\ 6),\qquad
b=(2\ 7\ 5)(3\ 4\ 8).
\]
Then \(a,b\) both have type \(3^2 1^5\), satisfy \(aba=bab\), and act transitively on \(\{1,\ldots,8\}\). Add four partner transpositions

\[
\tau_1=(1\ 9),\quad \tau_2=(1\ 10),\quad
\tau_3=(1\ 11),\quad \tau_4=(1\ 2).
\]
The generated action is transitive on eleven letters, and with right-to-left composition

\[
a b\tau_1\tau_2\tau_3\tau_4
=(1\ 7\ 6\ 4\ 8)(2\ 11\ 10\ 9)(3\ 5).
\]
Thus the inverse monodromy at infinity has three cycles. In labels, the product sends 1→7→6→4→8→1, 2→11→10→9→2, and 3↔5. The compact exact check in `check.py` independently reconstructs the permutations; its output is retained in `check.log`. Finite ramification is \(2\cdot4+4\cdot1=12\); infinity contributes \(11-3=8\). Riemann--Hurwitz gives \(2g-2=-22+12+8=-2\), so the connected cover has genus zero and three points over infinity. By the Riemann existence theorem, these data are realizable as a branched cover of a line.

This is only a vertical-line branch-cycle control. It is not a representation of the complete complement \(\mathbb A^2\setminus(D\cup D')\), does not provide the required global covering cocycle, and is not the finite normalization of an original-plane Keller map. It falsifies an exclusion based only on the local orbit count, the cusp braid and vertical Riemann--Hurwitz; it does not falsify the source triad theorem. Any global group attack must add a verified complementary-complement relation, while the cheaper source-algebra attack is the all-noncoordinate triad test above.

## Closest controls and limits

The fresh reviewed r=3 local-orbit control has the same cusp pair and three partner transpositions but no fourth one and no full complement representation. The reviewed three-polar controls construct (i) a non-Gorenstein triple-fibre finite model and (ii) a smooth three-polar model with non-torsion canonical class; neither retained etale open is an original plane. They prevent family-only Gorenstein or canonical-torsion shortcuts. The reviewed source adapter supplies the new information here: a polynomial unit ideal and logarithmic-residue identity on the actual \(\mathbb A^2\).

No class or status is promoted. The carrier \(r=4\) is not excluded or realized. The branches \(r\ge5\) and \(\mu\ge12\) are outside this packet.
