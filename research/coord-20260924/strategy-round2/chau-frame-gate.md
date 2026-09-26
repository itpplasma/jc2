# Common-frame source admission from Chau's parametrization theorem

24 September 2026. **AUTHOR-PROOF / LITERATURE APPLICATION.** This is a
standalone application package for fresh independent review. It changes no
authoritative project status. The unrestricted target remains open.

## Claim and primary input

Let `F=(P,Q):A2_C -> A2_C` have nonzero constant Jacobian. Fix one ordered
target frame, and suppose its nonproper set contains irreducible curves
`D_i` with finite birational polynomial normalizations

```text
nu_i(z) = (p_i(z),q_i(z)),
r_i=deg p_i, s_i=deg q_i, a_i=lc(p_i), b_i=lc(q_i).
```

Then there are coprime positive integers `(d,e)` and `C!=0`, common to all
the components, such that

```text
(r_i,s_i) = n_i(d,e),  n_i a positive integer;
b_i^d/a_i^e = C.
```

In particular, any two components satisfy `r_i s_j = r_j s_i`. If each
component has coprime normalization degrees, every degree pair is exactly
`(d,e)`. For components of the same degree pair `(r,s)=n(d,e)`, their
weighted constants `b_i^r/a_i^s=C^n` are equal.

The only substantive imported theorem is Nguyen Van Chau, *Note on the
Jacobian condition and the non-proper value set*, Ann. Polon. Math. 84
(2004), 203–210, Theorem 1, printed pp. 203–204, equation (2). The canonical
local primary text is `literature/chau-2004.pdf`, SHA256
`68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`.
The [publisher's full text](https://www.impan.pl/shop/en/publication/transaction/download/product/85283)
was also checked. Read depth: theorem, the setup on pp. 203–205, and the
normalization application below; no claim to a fresh audit of Chau's proof.

Chau assumes `deg P=deg_y P=Kd`, `deg Q=deg_y Q=Ke`, `gcd(d,e)=1`, with
leading coefficients `A,B`. Every nonproper component has a polynomial
parametrization whose coordinate leading terms are `A xi^(m_i d)` and
`B xi^(m_i e)`, for some positive integer `m_i`.

## Normalization and coordinate proof

A generic invertible linear change of source variables puts both outputs
in Chau's displayed degree-in-y form: choose its y-direction outside the
zero loci of the two nonzero top homogeneous forms. This changes neither
the target coordinates, total output degrees nor nonproper set. It
multiplies the Jacobian by a nonzero constant, so the theorem applies.

Let `gamma_i:A1_xi -> D_i` be Chau's parametrization. Because `A1_xi` is
normal and `gamma_i` is dominant, it factors through the normalization by
`gamma_i=nu_i o h_i`. Algebraically, the image of every integral element of
the normalization is integral over `C[xi]` and lies in `C(xi)`, hence is in
`C[xi]`. Thus `h_i` is a nonconstant polynomial. Put `k_i=deg h_i` and
`c_i=lc(h_i)`. Composition gives

```text
k_i r_i=m_i d,     k_i s_i=m_i e,
a_i c_i^(r_i)=A,  b_i c_i^(s_i)=B.
```

The first line gives `e r_i=d s_i`. Coprimality of `d,e` gives
`r_i=n_i d`, `s_i=n_i e`, with `n_i` a positive integer. The second line
then gives, with all leading coefficients nonzero,

```text
B^d/A^e = (b_i^d/a_i^e)c_i^(d s_i-e r_i) = b_i^d/a_i^e.
```

This proves the claim, with `C=B^d/A^e`. No assumption that Chau's
parametrization was already birational is needed. An affine change of
normalization parameter also cancels out of this invariant.

The invariant is stated in a fixed common target frame. A common target
polynomial automorphism gives another Keller map, to which the same
argument applies with its new degrees and coefficient constant; the old
numbers are not asserted to survive that transformation. Independent
target transformations for different components do not produce one target
frame. Arbitrary topological deformations need a separate marked source
adapter before their equations can replace the original nonproper set.

The printed corollaries after Theorem 1 appear to interchange coefficient
powers relative to equation (2). This package derives the coefficient
identity directly from equation (2), so it does not use those displayed
corollary formulas or their transcription in the project registry.

## Literal applications to the current queue

1. **Distinct second degrees at common first degree.** The mixed-trigonal
   candidate assumes `(r_i,s_i)=(3,s_i)` with distinct `s_i`; the later
   common-r candidate assumes `(r,s_i)` with fixed `r>=4` and distinct
   `s_i`. If there are at least two such components of one Keller
   nonproper set in that common frame, `r s_i=r s_j` forces `s_i=s_j`, a
   contradiction. This requires neither complete support nor cusp-profile
   assumptions. The one-component case has no distinctness obstruction.

2. **Distinct weighted ends at the same type.** For coprime `(r,s)`, the
   invariant is `b_i^r/a_i^s`. Pairwise distinct such constants are
   impossible for two actual components of one source. If a source packet
   instead writes the reciprocal convention, equality remains equality.
   A statement about separately transformed or deformed curves needs its
   own simultaneous frame comparison before this application is made.

3. **The T04/G13 pair.** The exact cone pair has degree pairs `(3,4)` and
   `(4,5)` in its displayed common frame. Their cross-products are 15 and
   16. They cannot both be components of one Keller nonproper set in that
   frame, even with extra components. Its reviewed marked complement
   product remains a theorem about those curves.

4. **The literal R4 r=5 source carrier.** The reviewed source-coverage
   packet fixes one ordered output frame `(u,v)`, a component
   `D={v^2=u^3}`, and another component with
   `D'^nu=A1` and `deg(u|D'^nu)=5`. The cusp's birational normalization is
   `(u,v)=(t^2,t^3)`. Hence every component has ratio `2/3`; if `s` is the
   integer degree of `v|D'^nu`, then `2s=15`, impossible. The actual prime
   parametrization `(w^4,w^6)` in that packet is a degree-two cover of
   the cusp normalization and gives the same ratio. No residue degree,
   normal index, field degree, polar count or genus is being confused with
   this normalization degree. Both conditional `(g,k)=(0,4),(1,2)` forks
   therefore have empty literal Keller-source hypotheses.

5. **Residual cusp-frame restriction.** In that fixed cusp frame, any
   other component has normalization degrees `(2n,3n)`, with common
   coefficient invariant 1 if the cusp equation is exactly `v^2=u^3`.
   Its u-degree is even. The next arithmetically allowed u-degree after
   4 is 6; this does not admit an actual source, bound n, or justify a
   degree-by-degree research queue.

## Scope and surviving consumers

The new conclusions are applications of a known source theorem. They are
not novel restrictions discovered by the recent conditional covering or
S12 calculations. Their value here is to correct source admission before
allocating more work.

Existing topology products, contact transports, generic rational models,
cross-ratio identities and compatible elliptic-fibre controls remain valid
at their reviewed scopes. They may serve other geometry problems or a
future source-preserving degeneration, whose admission must be proved.
Their exact impossible original-source carriers cannot justify further
Keller-source lifting work.

This package proves no contradiction for arbitrary common-ratio,
common-leading-constant unions; no bound on the scales `n_i`; no exclusion
for general even-r R4; and no unrestricted JC2 theorem. It does not revisit
the valid reviewed exact `mu=11,f=2,r=4` closure.

Exact source files and review-input hashes are listed in
`chau-frame-gate-freeze.json`; the candidate is frozen by base commit and
its prescribed no-index patch digest.
