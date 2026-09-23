# Fresh Luna review: R5, arbitrary (H\ge3), at least one smooth cap

23 September 2026. Independent mathematical review; no authority edits.

## Freeze

Reviewed the candidate against the exact freeze at base commit
`666b06a1d2b84b54bdfa1777c71d510552dc25e9`.

- Candidate proof SHA256: `82f9695395d7e5f52dbe0efc953c5d5a74cf64d13b7192986a493406cdfed924`.
- Frozen patch SHA256: `5aef39275614b607569b44764200e7e02940fe869dd6b954a92a095aacb99178`.
- All twelve dependency-file digests in `freeze.json` match.
- The checkout HEAD is the frozen base. The shared worktree contains unrelated untracked research; I did not change or use it.
- No computation is used or claimed.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE. First bad bridge: none found.**

The proof excludes actual Keller sources with a complete irreducible
non-special marked (T(r,s)) end for coprime (2\le r<s), at least three
missing primes, at least one singular missing prime and at least one smooth
missing prime. It uses the reviewed residue-one conclusion, disjoint
(\mathbb A^1) missing primes, and the BGV/ADM quotient chart with at most
one cyclic quotient point on each singular prime. The quotient orders and
the number of singular primes have no upper bound. It does not address
all-singular sources, special or reducible ends, or unrestricted JC2.

## Actual source and simultaneous trace

I reconstructed the source transfer from the frozen Theorem R proof and
review, the reviewed two-prime mixed proof, CAP_hM and its review, and BB1
Lemma S/H2 and its scoped review. Theorem R applies to this actual finite
normalizer and supplies residue degree one and trivial action of the same
marked outer regular fibre (h) on every sheet. The once-around coefficient
in each corner is a unit. Thus, in every corner frame, the lifted loop is
closed and has class

```text
beta_i = a_i*m_i - g_i*h,       a_i*e_i = g_i*L - 1,       L=r+s.
```

Here (g_i=1) at smooth primes. At singular primes this is the reviewed
quotient-cap slope; the smooth adjunction formula is not used through a
quotient point. The finite quotient neighborhoods are disjoint because
the missing primes are disjoint and each has at most one quotient point.
Their minimal resolution chains are disjoint from the marked infinity
collars and from the chosen regular-point handle attachments. The
boundary-only compactification retains the complete complement of the
original (X=\mathbb A^2); its plumbing boundary is the actual
\(S^3=\partial B^4\). Cutting the finitely many disjoint missing-prime
patches therefore gives one decomposition of that same sphere, with all
retained fillings in (V_0), not a collection of independently selected
surgery boundaries.

At each prime the normal handle is attached to this same (B^4). Its
attaching curve (m_i) winds (g_i) times around the core of (P_i).
For the chosen smooth prime (j), the capped surface Σ_j has

```text
<c1,Σ_j> = 1-e_j,       e_j=(L-1)/a_j.
```

The (H\)-corner adapter uses only finitely many disjoint patches. The
common target isotopy and collar flow can be chosen on their union, and
one common collar leaves every handle and the source ball in place. The
argument is the same finite-family construction in the reviewed CAP_hM
producer, together with the quotient-point changes localized to their
disjoint finite neighborhoods.

Resolving all quotient points minimally gives disjoint negative cyclic
chains. A slightly larger resolved normalizer core contains the entire
inner trace and a collar margin. Every compact analytic curve in it maps
to a point in affine (Y), hence is one of those exceptional curves; no
chain contains a −1 curve. The Bogomolov--de Oliveira theorem applies to
this possibly disconnected finite exceptional set: its proof explicitly
reduces the general case to the one-component case. Its differentiably
trivial deformation puts the whole trace in one open Stein surface, with
the Chern pairings preserved. This verifies the carrier needed for
Forstnerič adjunction; it does not infer a Stein filling from an outgoing
boundary. I checked the stated source results: [Bogomolov--de Oliveira,
Theorem (2′) and Proposition (2)](https://www.math.miami.edu/~bdeolive/amss.pdf)
and [Forstnerič, Appendix Theorem II](https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf).

## Signed all-ᴴ equations

Let (A_1,\ldots,A_t\ge2) be the genuine cone orders of (V_0),
\(D=\prod A_\ell\), and \(\Pi=D\prod_i a_i\). With residue degree one,
\(d=\mu-\sum_i e_i\). The base orbifold equation gives

```text
mu*L/(rs) = 2-H-t + sum_l(1/A_l) + sum_i(e_i).
```

For the filled Euler number \(E=\mu/(rs)-\sum_i g_i/a_i\), multiplying
by (L) and using (a_i e_i=g_iL-1) yields

```text
L*E = 2-H-t + sum_l(1/A_l) - sum_i(1/a_i).
```

The cancellation is exact for every (g_i); it leaves the (H-2) term
in the S3 order equation

```text
L = Pi*(H-2+t-sum_l(1/A_l)+sum_i(1/a_i)).
```

The sign is (E<0) for (H\ge3), so no absolute-value sign is lost.
The transfer equation on the common link exterior gives

```text
h = -Pi*sum_i(beta_i/a_i).
```

For a fixed smooth prime (j), comparing its meridian coefficients gives
\(n_j=(1-\Pi/a_j)/a_j\), where \(m_j=\lambda_j+n_j\beta_j\), and
\(<c_1,\Sigma_j>=1-e_j\). The core linking is
\(-\Pi/(a_i a_j)\). The actual (i)-th attaching curve has winding
\(g_i\), while the chosen smooth (j)-curve has winding one, hence
\(\Sigma_i\cdot\Sigma_j=-g_i\Pi/(a_i a_j)\ne0\). This proves
\(\Sigma_j\) is nonzero in the ambient Stein surface even when its own
square is zero. No nonsingularity or injectivity assertion for the whole
trace form is needed.

## Smooth-cap knot and adjunction

The core of a smooth (P_j) with (a_j>1) is an exceptional fibre in
the S3 Seifert fibration and is an unknot. For (a_j=1), it is a regular
fibre of the genus-one splitting, of type (T(p,\pm q)), inserting 1
for an absent order. When both orders occur they are coprime, since the
total manifold is S3. These descriptions remain valid when either
torus-knot parameter is 1. The cap framing and Chern pairing are the
actual source-handle data above, so the capped smooth surface is embedded
in the open Stein surface and Forstnerič's inequality applies.

For (a_j=1), (4) gives \(L/\Pi>H-1\ge2\). The left side of
adjunction minus its right side equals

```text
L - 2*Pi + p + q > 0.
```

For (a_j>1), put (b=\Pi/a_j\). Since (H-2\ge1) and all cap
reciprocals are positive, (4) gives (L>\Pi\ge b). Then

```text
(n_j+e_j-1)-(-2) = (L-b)/a_j + 1 > 0.
```

The smooth attaching knot is an unknot here, so the comparison is with
the sphere bound −2. Both cases contradict Stein adjunction. The
zero-square possibility in the first case is covered by the nonzero
off-diagonal pairing already checked.

## Evidence boundary

The conclusion is scoped to the displayed actual-source contract. Its
conditional consumer is the all-ᴴ marked trace assembled on the original
S3, with any allowed pattern of quotient and smooth caps; it does not
assert a closure for all-singular multi-prime sources or unrestricted
JC2. The three-dimensional control supplies neither this B4 handle trace
nor surface adjunction, so it is not an overgeneralization of a
dimension-free argument.
