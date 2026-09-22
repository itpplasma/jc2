# Independent audit: common odd centre and marked ambient descent

22 September 2026. Completion of the interrupted independent review. The
prior reviewer's matching recovery entry was read; its reported tests were
rerun, and its conclusions were reconstructed rather than assumed.

VERDICT: PASS with scope (INDEPENDENT-PASS-WITH-SCOPE).

REVIEWED SCOPE: The algebraic marked-presentation theorem, including constant
h, arbitrary odd degrees and arbitrary embedding-partner degrees; and its
application to the unchanged reviewed immersed nodal degree-six profile.
The common-centre hypothesis remains an additional assumption.

FIRST BAD BRIDGE: none within this scope. The first missing input for a
universal application is a producer of the common odd centre (or a different
argument for asymmetric branch polynomials).

## Frozen inputs

Base: `4bf6992e6c5577dfd34301ce336bffeda775a045`.
Observed checkout HEAD: `f43084fb6918dff2ad4623461d145d5da48d1c9d`.
The candidate files are untracked additions relative to the base.
`candidate.patch` is the concatenation, in proof/check order, of
`git diff --no-index --binary -- /dev/null PATH`; it includes both full files.
Its SHA256 is `faa73769b814892865e91c81d289b1e404a93ef46ec99a7f3bb7008fed9ec660`.

SHA256 inputs:

```text
proof.md 2c32fc1093748b44d415c0de05bd98b86148284df69c2383d6f7b0599560a36f
check.py eec05bef92431ed20d43d14bd05abfc9f96d2097b767a17f40490e9e2fb63bd8
review-astra/independent_oracle.py d0fa398b273b25c9eab045cb6ef396234f4dc305333b182fcf5c924ccdf02f7b
../mu6-joint-quadratic/proof.md a5a660541fbb4f13fbc3ae3cb150dd15429bedff8af919e7b2760b28abd1c0f1
../mu6-joint-quadratic/review-astra/review.md b2712796ae3b3dc56eee68e2316915a395e26cac581f9cc8662032b8f94acb15
../mu6-hyperelliptic-sections/proof.md 4c88514a96c92f8c37b5493c41a98c6bf9f18ec733dd6bdb9d6ba4de8b6d32cf
../mu6-hyperelliptic-sections/review-luna/review.md 599fcffda1de2a6c5c837197bd310f65b6bb743a1ed34bf4c1adf1748aff311c
```

The unchanged joint-quadratic and section reviews are reused at their exact
scope, including the profile-specific Lemma T and the section review's
restriction of divisor generation to polynomial points. Their foundational
source results are not newly audited here.

## Reconstructed argument

1. Coprimality prevents both central values being zero. For a selected
nonzero value c, reflection of the almost-square factorization has the sign
shown in the proof: A-c=lambda(z+a)h(-z)^2. The simple root a is nonzero.
The resulting quadratic norm has constant nonzero value c^2. Substitution
z=a(u+u^-1)/2 and w=a(u-u^-1)/2 identifies its algebra with a Laurent ring.
A unit there is eta*u^N, its conjugate is eta*u^-N, and eta^2=c^2.
Nonconstancy excludes N=0. Thus A is a scaled Chebyshev polynomial; its
oddness gives odd degree. This includes degree one and constant h.

2. The exact degree-division input was checked directly in
[García Barroso–Płoski, arXiv:1208.0913v1, Theorem 6.9](https://arxiv.org/pdf/1208.0913v1),
printed page 24 (PDF index 23), including its short proof and definition of
polynomial embedding. Ring generation provides its polynomial left inverse;
characteristic zero satisfies its characteristic condition. Every leading
cancellation preserves that ring equality, so it may be applied again.
For a partner of degree d<n, it gives d|n and the approximate-root bound.
The difference of kth powers of two monic degree-d candidates has degree
(k-1)d+e if their difference has degree e>0. This proves uniqueness modulo
constants. Chebyshev composition supplies the candidate T_d/L_d, forcing
both generators into C[T_d]; generation then forces d=1. Canceling a
partner of degree at least n reduces to this case. A constant remainder
would contradict generation for n>1. For n=1 explicitly choose Q so that
q-Q(T) is any prescribed nonconstant affine polynomial. No prime-degree
assumption or search cutoff enters.

3. The triangular operations producing (U,V) are quotient automorphisms,
but the proof does not assume they individually lift. Instead V vanishes
on v=0 and is an irreducible coordinate in C[x,v]; hence V=gamma*v with
gamma nonzero. The constant Jacobian now forces U_x to be a nonzero
constant, so U=alpha*x+E(v). The displayed lift (U(x,y^2),sqrt(gamma)y)
has an explicit polynomial inverse. It retains the selected original
polynomial c_i=H0(X)+Y^2, including its component label. Translating the
unique simple root of H0 and scaling Y gives Y^2=XH(X)^2. Squarefreeness
and H(0) nonzero survive. Its normalization X=t^2,Y=tH(t^2) makes the
restriction degree exactly two, also when H is constant.

4. The actual-source entrance is a literal ring equality in the target
plane supplied by the frozen joint-quadratic theorem. Postcomposition with
the displayed target automorphism preserves the same Keller source, degree
and labelled component data. It requires no lift of the reflection to the
source field. If the selected component is C1, the unchanged reviewed
projection bound excludes degree two. If it is C2, its positive intrinsic
node count supplies the positive genus hypothesis of the unchanged section
consumer, now with the required actual ambient equation. Projection data
must be recomputed after the target change, as in the reused review. An
abstract curve-ring identification alone would not suffice.

## Exact evidence

Both commands were rerun successfully with exit code zero:

```text
python3 research/autonomous-20260922/c-joint-embedding-max/check.py
python3 research/autonomous-20260922/c-joint-embedding-max/review-astra/independent_oracle.py
```

`author-replay.log` records 20 author controls; `oracle.log` records 64
independent controls. The existing independent oracle was preserved byte
for byte. Its tests use exact rational/algebraic arithmetic: inverse
composition, Laurent-unit recovery, composite-degree approximate roots,
a shifted-centre nonlinear lift, and explicit collisions. Mutations expose
the loss of embedding, the zero-central-value exception, loss of the
coordinate condition, and a quotient automorphism that does not preserve
the branch. The original (6,9) ambient control is compatible: the theorem
selects its companion cubic, not its nonstandard C1. These behavioral
checks support examples and boundaries; the preceding proof supplies the
universal algebraic statement.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: the entire common-centre exclusion for the
specified actual degree-six profile, at the reused source reviews' scope.

UNNECESSARY DEPENDENCIES: only the selected branch needs oddness and nonzero
central value. The second parity condition and coprimality serve to select
such a branch; branch-line generation already follows from the literal
quotient coordinate equality. No bounded Pell enumeration, general nodal
rectification theorem, or source reflection lift is needed.

NON-CLAIMS: no symmetry producer, no exclusion of asymmetric joint pairs,
no full degree-six exclusion, no unrestricted JC2 result, and no novelty
assessment. No authoritative files, author inputs, index or Git history
were changed by this review.

REOPENING CONDITION: a changed decisive map, hypothesis or source dependency,
or a concrete defect in one of these implications. An asymmetric extension
needs its own theorem and review.
