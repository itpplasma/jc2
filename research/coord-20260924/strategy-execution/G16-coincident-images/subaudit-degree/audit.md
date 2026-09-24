# G16 downstream degree filter: source-pinned audit

**Finding:** The proposed conditional filter is valid, provided the G16
four-orbit conclusion and the R25 entire-boundary support theorem are used at
their stated actual-source hypotheses. It forces (K\ge3). I found no bad
bridge in the degree argument. The R25 branch-locus consumer remains
AUTHOR-PROOF / hostile-rechecked rather than independently promoted, so this
does not change authoritative status.

## Frozen source state

Repository base read: `061ec7d2c27abf19288bc585be142a29ab13d451`.
No repository files outside this subaudit directory were changed. The
checkout already contained unrelated untracked research files.

Primary PDFs (SHA-256):

- `literature/chau-2004.pdf`: `68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`
- `literature/jelonek-1993-nonproper.pdf`: `30b497466c1c27923a918db1c7277e90485667647fb3f2d6505f3f2c26ef420e`

Relevant source files (SHA-256):

- G16 four-orbit derivation: `research/coord-20260924/strategy-execution/G16-coincident-images/subaudit/four-orbit-audit.md` — `64dabb13635ad111c0c3866f480bfb873d1f3755dae76f7547479424a82a5b43`
- S14 source producer: `research/autonomous-20260923/row8c-index-placement-max/application.md` — `97b0d5a1cd44ed1f49b8e9a5e5b3269c9516c217fa0a4458851af82f388e67fe`
- S14 scoped review: `.../review-astra/review.md` — `c205c13595965f79f01a1900b01d6bf2b8996348b98ad07d503527137a94d13d`
- Same-image curve normal form: `research/coord-20260924/row8c-actual-adapter/proof.md` — `b73bff236fad6c62a93b28368d78ee54ba7eb2a7c21c1582d0e7aed609e7a87e`
- R25 nodal branch consumer: `research/r25-terminal-algebraization/14-nodal-complement-branch-forcing.md` — `b4efc9028f8bc6517c5028f37f4f412e5ce51e71c5ad59219ac407a2409190e6`
- R25 support-budget input: `research/r25-terminal-algebraization/15-local-jet-saturation-and-global-monodromy.md` — `7b84acb8799d7197c08c77d27c4ff449dc120ac59f23f51825769a8109fee635`
- R25 review note: `research/r25-terminal-algebraization/reviews/20260920-global-branch-monodromy-consumer-review.md` — `6915b71a99f71fcbe8d1921bb085e731e6aa4cf616cfa831a2a690dc9174bbb6`
- Actual-source interface cited by the support result: `research/frontier-global-20260920/C/201-actual-keller-source-interface.md` — `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`

## Chau Theorem 1 applies in the fixed output frame

The canonical 2004 PDF, printed pp. 203–204, Theorem 1, assumes a Keller pair
with

\[
\deg P=\deg_yP=Kd,\qquad \deg Q=\deg_yQ=Ke,\qquad (d,e)=1.
\]

It states that every irreducible component of the nonproper-value set (A_f)
has a polynomial parametrization with coordinate degrees exactly
\((md,me)\) for an integer (m\ge1). Chau's proof text immediately allows
choosing source coordinates so that the (y)-degrees equal total degrees;
a generic **linear** source change preserves the total degrees and leaves
the output coordinates and (A_f) fixed. No target change is used.

For the actual common image (W), the adapter gives a finite birational
normalization parametrization of coordinate degrees \((2,3)\), with reduced
irreducible cubic image. Any polynomial parametrization from Chau factors
through (W^\nu\cong\mathbb A^1\). If the factor has degree (n\), composition
with the normalization parametrization has coordinate degrees \((2n,3n)\).
Thus \((md,me)=(2n,3n)\), so \(d:e=2:3\). Consequently, in this fixed
output frame,

\[
\deg P=2K,\qquad \deg Q=3K
\]

for a positive integer (K). This uses the prime-image residue-one/birational
normalization hypothesis in G16; degrees \((2,3)\) of one nonbirational map
would not suffice. The registry's `CHAU04-T1` statement has exactly the same
hypotheses and scope.

## Jelonek Theorem 15 and arithmetic

The canonical 1993 PDF's Theorem 15 states for a dominant polynomial
\(f:\mathbb C^n\to\mathbb C^n\) that its nonproper set (S) is empty or a
uniruled hypersurface of degree at most

\[
\frac{\prod_i\deg f_i-\mu(f)}{\min_i\deg f_i}.
\]

For a Keller map the generic fibre is reduced and has size \(\mu(f)=\mu\),
the sheet degree used by the source-normalizer packet. Here (W\subset S=A_f),
so (S\ne\varnothing), and \(\deg S\ge\deg W=3\). Combining with
\(\mu\ge12\):

| (K) | global degrees | Jelonek upper bound | consequence |
|---:|---:|---:|---|
| 1 | (2,3) | \((6-\mu)/2\le-3\) | Impossible since \(S\) contains a cubic. |
| 2 | (4,6) | \((24-\mu)/4\le3\) | \(\deg S=3\); the reduced nonproper set has no component beyond (W), hence (S=W). |
| \(\ge3\) | (2K,3K) | \((6K^2-\mu)/(2K)\) | No contradiction follows from this bound alone. |

Equivalently, Jelonek Corollary 17 in the same PDF gives
\(\mu\le6K^2-2K\deg S\). Since \(\deg S\ge3\), K=1 forces \(\mu\le0\),
and K=2 forces \(\mu\le12\). Combined with \(\mu\ge12\), the K=2 case has
\(\mu=12\) and \(\deg S=3\) exactly.

The degree here is the degree of the whole hypersurface, not just a selected
component. Since (W) is an irreducible cubic, any additional reduced
component would raise the total degree above three. Thus the K=2 inference
that the *whole* nonproper set equals (W) is valid.

## Does R25 apply when (S=W)?

Yes, conditionally on the actual-source G16 and support-budget inputs. The
adapter writes each image as

\[
g=(Y-C(X-B)-E)^2-\lambda^2(X-B)(X-B+\delta)^2.
\]

The nodal case is \(\delta\ne0\). After affine target rescaling and
translation this is \(y^2=x(x-1)^2\), precisely the R25 curve
\(Y^2-X(\beta X+b)^2\) with \(\beta b\ne0\). The two source primes have
normal ramification index three, so (W) is a branch component of the
finite normalization. Every branch curve is contained in (S=A_f); if
\(S=W\), the branch locus is therefore exactly (W).

R25 then uses only:

1. \(\pi_1(\mathbb A^2-W)\cong\mathbb Z\) generated by a meridian;
2. connectedness of the finite-etale cover over the branch complement, giving
   transitive degree-\(\mu\) monodromy and hence a \(\mu\)-cycle;
3. the actual whole-boundary support budget, for that meridian,
   \(w_W\le\sum_j e_jf_j\le\mu-1\).

These statements contradict each other. The budget is over the **complete**
source boundary/missing-prime set, not merely the two G16 primes. The G16
four-orbit derivation alone does not establish that budget; it must be supplied
by the reviewed actual-source interface cited in R25. No assumption that the
two primes give two distinct target components is needed here: they provide
ramification on the single common component (W).

### Evidence-status qualification

The R25 note labels the argument AUTHOR-PROOF and the proof graph records its
branch-forcing producer as `AUTHOR-PROOF-HOSTILE-RECHECKED`; the 20 September
review audited a related global consumer at a frozen earlier base and calls
that consumer a scope repair. I found no fresh independent review specifically
of applying the R25 branch-forcing argument to this G16 same-image source.
Therefore the valid conditional conclusion is: **if** the cited actual-source
support theorem and R25 nodal-complement proof are accepted at their recorded
scope, then (K=1,2) are excluded and (K\ge3). This is not an unconditional
promotion of either source application.
