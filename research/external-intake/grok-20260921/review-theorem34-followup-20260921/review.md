# Follow-up review of the repaired Theorem 34 bytes

Date: 21 September 2026. This is a fresh exact-byte review after the repair
described in `implementation-note-20260921.md`. Only this follow-up directory
was written; no author file, PLAN, proof graph, route ledger, commit, or
promotion record was changed.

## Freeze

Current `HEAD` at the start of this review was
`9bd39d2f2a72c5efe857b325cf759927806ebc99`. The tracked repaired packet was
uncommitted relative to that commit. The relevant worktree Git blobs and
SHA-256 digests were:

| file | worktree blob | SHA-256 |
|---|---|---|
| `01-theorem34-constant-leading-34-chart.md` | `1b78124c35ad3f9df567e3b6a451770f36c10e2a` | `3e62076c4c846cb746bf2eb8b9d55d347b3d6c33eb61f506faa364721384bcc5` |
| `check_theorem34.py` | `fa5edda33f12fb89c5e4168adcbebc59a8a249b1` | `902db11bbf1af32658daf00b30a6e8a01a1a40fd7a67be60bdc53f0f68de3c04` |
| `check_theorem34.receipt.txt` | `89c37a82da6b279ace2eebc65ceed440794b1189` | `7f2f7d6334c638d3b84762ea8ba77d0096c944f00a8f65053d54f0912a60d07e` |
| `implementation-note-20260921.md` | `0a73138f3e306d3093ed131fd5129f639c2d26e0` | `8b790572a12790bc242fe7a16ed751fb6ea7da31bdf47c56c30405af56baad25` |
| Route-A CI/Theorem RL source | `8440220cc91ab131ff88349acad814d18cb38f63` | `486e04b83cd47c35c6952b87411b2bab36ada16822a9639a71647d2a7de78049` |
| reviewed CI/RL audit | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` | `84b2e156d0dd546e9f007d8efe5d76089971a83086fa2f97a99b283a45e38e19` |

The tracked repaired-input patch digest against `HEAD` is
`7ef2533da399e0d74f9958083e00528491695a13339656e0c5723a851b9a9dce`.
The implementation note is untracked and is frozen by its worktree digest
above. `proof_context.py` was rerun for
`A_20260921_CHART_RETAINED_RECIPROCAL_EXCLUSION --all-deps`; its relevant
slice is the CI chart source, reviewed CI/RL audit, and the reviewed retained-
reciprocal consumer.

## Verdict

**VERDICT: PASS (scoped).** The repaired bytes close both previously reported
bridges: the normalization now proves `gamma in C` from the `Z^5` row, and the
inverse triangular automorphism explicitly transfers integrality back to the
literal pullbacks before the RL normality argument. No unsupported load-bearing
inference remains in the reviewed constant-leading `(3,4)` scope.

**FIRST BAD BRIDGE:** none in the repaired packet.

## Exact reconstruction

After constant target scalings, write the literal pullbacks as monic in `c`
with degrees 3 and 4. The packet defines

```text
sigma(c)=c-a2(u)/3, sigma(u)=u,
```

so `A=sigma(A0)=Z^3+fZ+g` and
`B=sigma(B0)=Z^4+gamma(u)Z^3+pZ^2+qZ+r`. This is a polynomial triangular
automorphism with determinant one. Before assuming anything about `gamma`,

```text
[Z^5](A_Z B_u-A_u B_Z)=3 gamma'(u).
```

The univariate-Jacobian hypothesis gives `gamma'=0`, hence `gamma in C`.
The repaired checker prints this residual as zero. The remaining rows are

```text
Z^4: 3p' - 4f'
Z^3: 3q' - 4g' - 3gamma f'
Z^2: 3r' + f p' - 2p f' - 3gamma g'
Z^1: f q' - 2p g' - q f'
Z^0: f r' - q g'.
```

Integrating the first three gives the displayed `p,q,r` with constants
`kappa,mu,nu`. Substitution yields exactly

```text
Z^1 row = -(2/3) (2fg+kappa*g+(mu/2)f)'.
```

The repaired checker now tests the correct residual
`c1+(2/3)D=0`, and its receipt records zero.

For constant `f`, the resulting equation splits into `2f+kappa=0`, which is
the reviewed CI affine-deformation hypothesis (and nonzero `J` forces `g`
nonconstant), or `g` constant, which makes both coefficients constant and
forces `J=0`. For nonconstant `f`, degree comparison makes `g=g0` constant;
coefficient comparison gives `mu=-4g0` and `delta=g0*kappa`. The constant
target shear `B -> B-gamma A` is legal and yields the stated family

```text
A=Z^3+sZ+g0,
B=Z^4+((4s+kappa)/3)Z^2+(2/9)s^2+(2kappa/9)s+nu.
```

Its Jacobian is `s' * 2s(2s+kappa)/9`, nonzero for nonconstant `s`.

For `R=Res_Z(A-X,B-Y)`, the exact resultant has degree 6 in `s` and constant
leading coefficient `2/729`. At the common root `Z`, `R(A,B,s)=0`; scaling
by `729/2` gives a monic equation for `s` over `C[A,B]`. The nonconstant
polynomial relation `f(u)-s=0` is monic in `u` after constant scaling, so
transitivity gives `u` integral over `C[A,B]`.

The repaired transfer is valid: applying `sigma^(-1)` to that monic equation
fixes `u` and `s=f(u)` and places every coefficient in `C[A0,B0]` (after the
legal target shear). Thus the normalized calculation proves integrality for
the original literal pullbacks, even though the normalized pair need not
itself have the displayed theta form.

## RL source application

For `S_theta=theta(C[x,y])`, the literal substitution is injective and
`S_theta` is normal, isomorphic to `C[x,y]`. Its fraction field contains
`u^(q0)=theta(1/x)`. Integrality of `u` over `C[A0,B0]` implies integrality of
`u^(q0)` over `S_theta`; normality would put this element in `S_theta`, and
injectivity would put `1/x` in `C[x,y]`, impossible. This is exactly the
reviewed RL argument, including `q0>1` and contracted charts. No cyclic-cover
etaleness or universal source-to-chart assertion is imported.

## Independent exact oracle

The fresh clean-room oracle is
`independent_oracle.py`, SHA-256
`e8f10621e49c132d44860e3aa67361278138060288062ca47d1634082579bcf4`. It was
run in two fresh processes:

```text
PASS: fresh exact repaired Theorem 34 oracle
assertions=23
python=3.14.6 sympy=1.14.0
```

It independently checks the repaired `Z^5` row, all five lower rows, the
signed `Z^1` identity, both branches, the non-monomial control `s=u^2+u`,
the resultant degree and `2/729`, monic transitivity, an explicit inverse
triangular transfer, and negative mutations of `gamma`, `p`, and the leading
coefficient. The repaired author checker was also run and exited zero with
the same normalization residual, signed residual, resultant degree, and
leading coefficient; that run is not counted as independent evidence.

## Scope preserved

This PASS is only the algebraic constant-leading `(3,4)` theorem and its
literal retained-line consequence. Packet 03's residual with
`a=alpha*h^(d/g)`, `b=beta*h^(N/g)` and possibly nonconstant `h in C[u]`
remains open: no polynomial coordinate `w=h c` is asserted, and no result is
claimed for `(3,5),(3,7),(3,8),(4,5),(4,6)`, arbitrary terminal charts, or
universal Route-A coverage. The cubic cascade and unrestricted JC2 remain
outside this review.

**CONDITIONAL SUFFIX THAT SURVIVES:** the reviewed CI branch, exact resultant
branch, inverse-sigma transfer, and RL contradiction all compose at the
stated literal source scope.

**NON-CLAIMS:** no promotion, no source-global chart classification, no
nonconstant-leading exclusion, and no unrestricted Keller inversion proof.
