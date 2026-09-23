# Independent review: odd full-product cusp obstruction

VERDICT: PASS-WITH-SCOPE

## Frozen input

I reviewed the exact candidate at commit
`b338b30b143a5c81d095a123ca70257e2da986ad`, whose parent is the stated
author base `612b3d6b92735ffec6d5ba4c898695a4e0d53cf2`.  The frozen SHA256
digests are:

- `proof.md`: `0b8778935b1730e25f5df5ba8c79ba1d46aff1ee34f040fd25a0ce10a1b46a5b`;
- `check.py`: `019820b120c9e974c7bc1c18cd658e1f49b85a6b5d0e5ff6f49fb54e2506b9a1`;
- `verification.json`: `5c045e392e06377c1fde0ad5e9a7f6e80b9312cf914bd5f8ab23cc414e3cd24b`.

## REVIEWED SCOPE

Under the displayed hypotheses (odd $N,n$, two single $e$-cycles, full
cycle $c=ab$, and $c^n=1$), the connected branched cover obtained by
filling every meridian-cycle boundary has

\[
 r+4g=2e-N,\qquad \dim_{\mathbf F_2}H_1(M;\mathbf F_2)=2g+r-1,
\]

where $r$ is the number of fixed points of
$x=c^{(n-1)/2}a$.  Hence $2e-N>1$ forces noncyclic
$H_1(M;\mathbf Z)$.
The plane-normalizer conclusion is valid only for the explicitly stated
single full $(2,n)$-cusp divisor and connected local sheet orbit.

## FIRST BAD BRIDGE

None in Theorem F or its stated actual-source adapter.

## EVIDENCE

1. Put $k=(n-1)/2$, $c=ab$, and $x=c^ka$.  The meridian relation is
   $c^ka=bc^k$, so $x^2=c^{2k+1}=c^n$.  Conversely
   $a=c^{-k}x$ and $b=xc^{-k}$ give $ab=c$, so this really gives the
   full group isomorphism $G_n=\langle x,c\mid x^2=c^n\rangle$, not just a
   quotient.  The common element $h=x^2=c^n$ is central.

2. Since $h$ acts trivially, the connected cover factors through the
   base orbifold $D^2(2,n)$ with fibre degree one and base degree $N$.
   The cone generators can be ordered as $c^{-k},x$, whose product is the
   actual boundary meridian $a$.  As $c$ is an $N$-cycle and $N\mid n$,
   $c^{-k}$ is also one $N$-cycle.  The $x$-monodromy has $r$ fixed
   points and $(N-r)/2$ transpositions, with $r\ge1$ odd.  The resulting
   base-cover Riemann--Hurwitz calculation gives
   \(\chi(B)=(r+2-N)/2\).  The (a)-boundary has (N-e+1) cycles, hence
   comparison with \(\chi(B)=2-2g-(N-e+1)\) gives
   \(r+4g=2e-N\).

3. The filling argument uses the right peripheral slope.  On a boundary
   orbit of $a$-length $\ell$, the lifted peripheral subgroup has the
   basis $(a^\ell,h)$; the branched filling is by the actual slope
   $a^\ell$.  Its intersection with the lifted regular fibre $h$ is one,
   so it caps the base boundary by a disk and creates no extra exceptional
   fibre.  The closed cover therefore has exactly the $r$ order-two fibres
   and, when $n/N>1$, one odd-order fibre $n/N$.

4. In the standard section/fibre abelianization,
   \(\alpha_iq_i+\beta_ih=0\) and \(\sum q_i+bh=0\).  Every order-two
   fibre has odd $\beta_i$, so one such relation kills $h$ over
   $\mathbf F_2$.  The possible odd-order fibre kills its own $q_i$, and
   the remaining $r$ order-two generators have just the one sum relation.
   The $2g$ surface generators are free.  This proves the displayed
   dimension formula without assuming an Euler number or a framing.  Since
   $r$ is odd, the dimension is even; it can be zero only when
   $g=0,r=1$, which gives $2e-N=1$.  Thus $s>1$ gives dimension at
   least two, incompatible with finite cyclic link homology.

5. The reviewed Theorem A supplies rational-homology-sphere links for an
   actual irreducible normalizer, and the reviewed componentwise MLAT theorem
   makes each such finite local link group cyclic.  With one full ramified
   cusp divisor, the local orbit cover constructed above is exactly the link
   of the corresponding normalizer point; the proof does not silently delete
   another active branch or substitute an abstract neighbourhood.  The
   dimension-three control has no applicable surface boundary lattice or
   cusp-link hypothesis.

6. Reproduction of the finite regression succeeded under `timeout 120`:
   `python3 check.py --output /tmp/odd-cycle-verification.json` reports PASS,
   4,266 formula comparisons over 1,422 enumerated pairs.  This is a
   corroborating finite check; the universal conclusion comes from items
   1--4, not from extrapolating the computation.

## SCOPE CORRECTION

The final sentence of §4 says the strict prime subcase includes “the
five-/seven-sheet profiles.”  The strict condition
$(N+1)/2<e<N$ excludes the threshold cases $(N,e)=(5,3)$ and
$(7,4)$; it includes, for example, the seven-sheet $(7,5)$ profile.
This is a wording error only and does not affect Theorem F or its
prime-subcase proof.  Replace that sentence with the exact profile list if
the automatic-fibre corollary is promoted.

## CONDITIONAL SUFFIX THAT SURVIVES

The theorem does not assert that any such permutation datum is realized by a
global Keller map.  It gives a source-conditional local obstruction.  Cases
with $s=1$, nontrivial fibre monodromy, additional active target branches,
or a disconnected/local orbit outside the stated adapter remain untouched.

## UNNECESSARY DEPENDENCIES

The predecessor seven-sheet computation and the finite checker are not
needed for the abstract proof.  The checker is useful as a regression, but
it is not an independent oracle for the Seifert calculation.  No global
passport census is needed for Theorem F.

## NON-CLAIMS

This does not close arbitrary R7 supports, establish admission of the local
profile, or prove JC2.  The automatic-triviality argument does not cover
composite $N$ when $\gcd(N,N-e)>1$, nor $e=N$.

## REOPENING CONDITION

Reopen only if an exact peripheral calculation shows that $h$ is not a
primitive regular-fibre slope, the filled lift is not (a^\ell), or a full
single-cusp local normalizer link has extra branch data not represented by
the two-meridian action.  Otherwise the theorem is sound at the stated
scope.
