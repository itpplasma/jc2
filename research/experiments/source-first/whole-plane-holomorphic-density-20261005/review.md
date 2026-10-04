# Independent audit of the whole-plane density countercontrol

VERDICT: PASS (final author inputs)

REVIEWED SCOPE: The four conclusions of `result.md`, for every fixed real
`lambda>0`, on the entire original source `C^2`. This is a countercontrol
under a uniformly positive Levi determinant, not a Keller counterexample.

FIRST BAD BRIDGE: none in the stated theorem or its analytic proof.

## Frozen inputs and evidence

Audit date: 2026-10-05. Fresh independent reconstruction; no author inputs,
shared authority, or Git state were modified. The only audit output is this file.

Frozen base: `ab97b324e4a34c926708f6aa3fa5cbf4dfc32972` exists as a commit.
The initial SHA-256 file hashes agreed with the initial `freeze.json`:

- `result.md`: `a61fd09366e12d1a7e49252d1747f2389dcdd9b75b67c926ef96fcf9d85c5a16`
- `verify.py`: `9d720f95aa4d7de620dd8f57d5db4d1a12ab641c5622b24210f0c98e6ddeda28`

The ordered binary no-index diffs against `/dev/null`, run from the repository
root using repository-relative paths for `result.md` followed by `verify.py`,
have SHA-256
`e92557c2db855619ef13252d962b952866743d640ff8c3097ecbd7c10c350c77`.
Diff header paths matter: running the same command inside the packet with bare
filenames produces a different digest, without any change to file contents.
The frozen digest is reproducible with the repository-root convention.

Final-input follow-up: the author changed exactly one occurrence of
“only constant global source units” to “only constant polynomial source units”.
Reversing this one replacement in the final file recovers the initial result
hash above, proving that there are no other byte differences. The verifier is
unchanged. Final `result.md` SHA-256:
`01a1ee68b312d82824c9a3ed079e4588d66aa3c6594be11c039a70eb65cefebe`.
Final ordered patch SHA-256, independently recomputed with the same convention:
`7566b220094d7cbbe9ba0ff292c41e6f3cdb81042f0df7c2cb952ed202d3265a`.
The clarification resolves the terminology caution below; PASS applies to these
final inputs without a mathematical change or need for a substantive reaudit.

`verify.py` returned PASS with 23 exact checks. This supports the algebra;
it is not the oracle for the analytic conclusions, reconstructed below.
No earlier normalizer theorem is used in this audit.

## Independent reconstruction

### 1. Levi positivity

The derivative rows are

    p: (1+3*x^2*y, x^3), q: (0,1),
    a: (y,x), b: (2*x*y,x^2).

Their six two-by-two minors are respectively

    1+3*x^2*y, x+2*x^3*y, x^2+x^4*y,
    -y, -2*x*y, -x^2*y.

These agree with the packet's bracket formulas. The first plus three times
the last equals one identically. Cauchy--Binet and Cauchy--Schwarz therefore
give `det(L_Phi)>=1/10`. The Hermitian Gram matrix is positive semidefinite;
positive determinant makes it positive definite. There is no exceptional
point, compactness assumption, or inference from a generic immersion.

The determinant is not constant: it is 1 at `(0,0)` and 3 at `(1,0)`.
This directly verifies the stated separation from the Keller determinant.

### 2. Exact source moments

For arbitrary complex `x`, complete the square with
`A=1+|x|^6` and center `y_0=-|x|^2*conj(x)^2/A`:

    |x+x^3*y|^2+|y|^2 = A*|y-y_0|^2+|x|^2/A.

The complex Gaussian integral is exactly formula (2). Its radial majorant
has behavior `r^(2*s+1)` at zero and `r^(2*s-5)` at infinity.
For `s>=0` it converges precisely on the asserted finite side `s<2`.
This upper bound alone makes no claim of divergence.

For the lower bound the chart is genuinely biholomorphic onto `{x!=0}`:
`(t,z)=(1/x,p)` is an inverse, and its complex Jacobian is `-t`.
Thus its real four-dimensional Jacobian factor is `|t|^2`.
The omitted hyperplane `{x=0}` has source volume zero, and no source point
has been removed from the definition of the Hilbert space.

On `0<|t|<epsilon`, `|z|<1`, all four chart components extend continuously
to the closed product including `t=0` and remain uniformly bounded.
The Gaussian has a positive lower bound there for each fixed lambda.
The moment is bounded below by a positive multiple of
`integral_0^epsilon r^(3-2*s) dr`. This diverges for every real `s>=2`,
including the logarithmic endpoint `s=2`. There is no exceptional z.

Polynomial functions of G are controlled by a polynomial in `Phi`;
absorbing this into half of the Gaussian gives their integrability from
finite mass at `lambda/2`. In particular, finite mass and the `s=1` estimate
put both 1 and x in the space, while `s=2` excludes x squared.

### 3. Full-space functional and nondensity

For every entire source function, `h_f` is holomorphic on `C^* x C`.
Its Laurent coefficient `c_f(z)` at exponent -1 is defined on any circle
of positive radius and is independent of radius. A contour integral over
a fixed circle makes its holomorphic dependence on every z explicit.
No extension of `h_f` to `t=0` is assumed or needed; essential singularities
are allowed.

Parametrizing the contour gives

    |c_f(z)|^2 <= r^2 * mean_theta |h_f(r*exp(i*theta),z)|^2.

Integrating in `dr/r` on a fixed annulus gives exactly the unweighted
`t` area integral on the right of (5). On the compact annulus times closed
z disk, the transformed norm density `|t|^2*exp(-lambda*Phi)` has a positive
minimum. Consequently `integral_disk |c_f|^2 <= C*||f||_lambda^2`.
Cauchy--Schwarz on the disk makes ell bounded and complex linear.
Indeed the holomorphic mean-value identity also identifies `ell(f)=c_f(0)`.
For x its value is one. The constants may depend on lambda and the annulus;
no uniformity in lambda is asserted.

If `xf` is square integrable, the Laurent coefficient at exponent -2 of
`h_(xf)` is `c_f`. Fourier coefficient Cauchy--Schwarz on each circle,
valid without any finite Laurent-series assumption, bounds its angular
mean square below by `|c_f(z)|^2*r^-4`. Multiplying by the chart volume
factor and integrating radially yields the divergent factor `dr/r`.
A fully finite-integral formulation is to integrate only over
`delta<|t|<epsilon`: the norm is at least

    K*log(epsilon/delta)*integral_disk |c_f(z)|^2 d^2z.

Here K is positive and independent of delta. Sending delta to zero forces
the disk integral to vanish. Holomorphy then gives `c_f=0` on the disk
(and, in fact, on all of C). This avoids any product-of-infinities shorthand
and shows directly that almost-everywhere slice issues cannot invalidate
the conclusion. Tonelli applies throughout to nonnegative integrands.

Thus `Dom(M_x)` lies in the closed kernel of a nonzero bounded functional
on the ENTIRE Hilbert space and is not dense. The same functional restricts
to the polynomial closure and remains nonzero because x belongs to it.
The polynomial multiplication domain is a subset of the full domain, so it
is also not dense in that closure. No polynomial density assumption enters.

For precision, the source polynomials used to form `H_poly` necessarily mean
`C[x,y] intersect H_lambda`; nonintegrable polynomials are not elements of
a space in which one can take a closure. The theorem's displayed restricted
domain makes this intended interpretation explicit.

### 4. Division obstruction

The exact identity `b-x*a=1` gives a polynomial Bezout solution `(-x,1)`.
On the escape chart, `a=t*(t*z-1)` and `b=t*z`; hence uniformly on the disk
`|a|^2+|b|^2 <= C*|t|^2`. The sum never vanishes for `t!=0`, consistently
with the Bezout identity. For any proposed solution the pointwise identity
and Cauchy--Schwarz imply

    |u|^2+|v|^2 >= C^-1*|t|^-2,
    |u|^4+|v|^4 >= (2*C^2)^-1*|t|^-4.

The Gaussian lower bound and chart volume give the logarithmic divergence
`integral dr/r`. This is independent of holomorphy and holds even for
measurable pointwise solutions; no isolated exceptional z is relevant.
The stated solution has finite second moments because 1 and x are in H.
The claimed fourth-moment obstruction and the exhibited second-moment
solution therefore both hold under the original hypotheses.

## Scope, dependencies, and residual

REPLACEMENT ARGUMENT: none required. The truncated-annulus argument above
is an explicit version of the packet's correct divergent-norm inference.

CONDITIONAL SUFFIX THAT SURVIVES: the whole stated countercontrol holds
unconditionally for this explicit G and every positive lambda.

UNNECESSARY DEPENDENCIES: earlier normalizer, Dirichlet, and compactness
packets; polynomial density in H; any finite Laurent principal part;
Keller theory or a normalization theorem. Only elementary complex Gaussian
integration, contour/Fourier estimates, and finite-dimensional Gram algebra
are needed.

NON-CLAIMS: this does not establish a failure of any assertion requiring
a two-component Keller pair, constant determinant, or flat pulled-back
metric. It proves no Jacobian-conjecture counterexample or inverse theorem.
The residual for the intended JC2 approach is precisely a domain/division
result that uses the simultaneous pointwise Keller hypotheses.

Initial terminology caution, now resolved in the final inputs: polynomial units
in `C[x,y]` are constant, whereas the ring of entire functions also has
nonconstant units such as `exp(x)`. The final wording expressly says polynomial
source units and introduces no mathematical strengthening.

REOPENING CONDITION: a modified theorem or use that silently supplies
polynomial density, uniformity in lambda, a Keller pair, or constant Levi
determinant requires a new audit. No such strengthening is licensed here.
