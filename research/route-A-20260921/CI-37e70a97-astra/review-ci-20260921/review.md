# Independent audit of CI/RL, weighted homogeneity, and legal descent

Date: 21 September 2026

Reviewer: clean-room reconstruction at current `main` `8d6556b92bca8ab010b893453d22106abfbe9347`.

The original requested freeze was `991ceef1`; the checkout advanced during
review through the affine-frame correction, weighted-homogeneous packet,
legal-descent packet, and executed-checker commit. I audited both the frozen
CI/RL text and the current four-file packet, with the changed scopes separated
below. No authoritative file, PLAN entry, graph entry, or packet source was
edited.

## VERDICT

**REPAIR.** The load-bearing CI and RL algebra passes at its exact restricted
scope. The added WH theorem also passes at its exact same-weight scope, and
the legal degree-descent lemma passes for the divisibility moves it states.
Two small repairs are required for an unqualified packet verdict:

1. The frozen `991ceef1` CI text gave the SEP coefficient
   `beta_1=(f'-alpha*f)/h`; direct differentiation gives `beta_1=f'/h`.
   Commit `4bb78264` corrected this, and the corrected formula is not used in
   the AD-to-integrality proof.
2. In CI packet 03's first concrete example, after the degree-6 shear the
   intermediate component has c-degree 4, so the leading-degree divisibility
   rule does not discover the subsequent `-2A` shear. That lower shear is a
   perfectly legal *known* target automorphism, but the text should say so;
   it is not supplied by the terminating degree algorithm. The executed
   checker makes this distinction explicitly for its control.

After those wording repairs, no unsupported load-bearing inference remains in
the reviewed restricted theorems. Universal chart coverage and JC2 remain
open.

## REVIEWED SCOPE AND FROZEN INPUTS

The field is `C`. CI assumes `A,B in C[c,u]`,

`J_(c,u)(A,B)=rho(u)`, with nonzero `rho in C[u]`,

and either `deg_c A <= 1` or the exact identity

`A_u=(alpha(u)c+beta_1(u))A_c+gamma(u)` with coefficients in `C(u)`.

RL consumes the literal Laurent substitution

`theta(c,u)=(u^(-q), u^n(c-beta(u^(-1))))`,

with `q,n>=1`, `beta in C[w]`, and both source pullbacks in `C[c,u]`.
The WH extension assumes both components are exactly weighted homogeneous for
the same integer weights `wt(c)=p`, `wt(u)=q>0`; it does not use initial forms.
Packet 03 only claims the legal target shear when one positive c-degree divides
the other.

Current source files and SHA-256 digests:

| file | git blob | SHA-256 |
|---|---|---|
| `01-chart-integrality-and-retained-line.md` | `8440220cc91ab131ff88349acad814d18cb38f63` | `486e04b83cd47c35c6952b87411b2bab36ada16822a9639a71647d2a7de78049` |
| `02-weighted-homogeneous-chart-exclusion.md` | `9e8d974208fc12c9e7c97d4646c83b592f9309f2` | `2fa3fd7dc4c56900544e9587953c2812a5a829c15daf4896af9b18d54b7c5df2` |
| `03-legal-target-descent-and-unresolved-coverage.md` | `11249362680f3d1f39f6d9e72ebe803080e11476` | `75ee521712c061bc3ac72de1fde7894dc5611754c7cf857067d6a9bf80ab35da` |
| `check_ci.py` | `9aef607e6d0596618a12e520ecd3decbb2908b94` | `bfdbe46c6c199a33cee0a6b7f52ebe8b2c58af9888cbc708d4eadb5d8ea5b10c` |

For the requested original freeze, the CI source SHA-256 was
`c44ed757b95d846d77fb8ea3fe2ff6f4c9e338e1a99ad80165a120bce182170d` at
`991ceef1`; the only material algebraic correction is the SEP coefficient
listed above.

## CI: INDEPENDENT RECONSTRUCTION

### AD centering and differential constants

Write `A=sum a_j(u)c^j`, with `d=deg_c A>=2`,

`b=-a_(d-1)/(d a_d)`, `g=A(b,u)`.

The top two AD coefficients give

`a_d'=d alpha a_d` and `b'=-alpha*b-beta_1`.

Adjoin `h` with `h^d=a_d` to `E=C(u)(h)`. Characteristic zero gives a unique
derivation extension and `h'/h=alpha`. With `Z=h(c-b)`,
`Z_u|_c=h(alpha*c+beta_1)`, hence `(partial_u A)|_Z=gamma` and `g'=gamma`.
The coefficients of `A-g` in `Z` are constants of `E`. If a nonconstant
constant existed, `E` would be finite over `C(z)` and the zero derivation on
`C(z)` would extend uniquely, contradicting `d(u)/du=1`; constants are thus
`C`. Therefore

`A=F(Z)+g(u)`

with `F in C[Z]`, monic, centered, and `F(0)=0`. This is an algebraic frame,
not a polynomial source change. No pole or rationality is silently discarded
at this step.

### Complete Jacobian, recurrence, and descent

Writing `B=sum q_j(u)Z^j` over `E` gives

`F'(Z) B_u-g' B_Z=rho/h`.

If `g'=0`, the left side is divisible by nonconstant `F'`, while the right
side is nonzero and independent of `Z`, so `g` is nonconstant.

For `F'=sum_(k=0)^(d-1) f_k Z^k`, the coefficient of `Z^(j+d-1)` is exactly

`f_(d-1)q_j' + sum_(k=0)^(d-2) f_k q_(j+d-1-k)' - (j+d)g'q_(j+d)=0`.

Every index besides `j` is larger. Starting at `q_N'=0` and descending, the
right side is `g'` times a polynomial in `g`; its polynomial antiderivative
differs from `q_j` by a differential constant, hence by an element of `C`.
Thus every `q_j` belongs to `C[g]`. The constant coefficient then gives
`rho/(h*g') in C[g]`; defining `L` by `-g'L(g)=rho/h` proves `L in C[T]`
and, because `rho,g,g' in C(u)`, also proves `h in C(u)`.

This is the key descent. It does not assume the algebraic root `h` was a
polynomial and does not confuse a finite jet with an exact identity.

### Legal target shear and integrality

After descent, `B=Qhat(g,Z)` for `Qhat in C[v,Z]`, and injectivity of
`C[v] -> C(u)`, `v -> g(u)`, gives

`F' Qhat_v-Qhat_Z=-L(v)`.

With `T=F(Z)+v`, the derivative at fixed `T` is
`partial_Z Qhat(T-F(Z),Z)=L(T-F(Z))`. Polynomial integration therefore gives

`Qhat(T-F(Z),Z)=H(T)+Phi(T,Z)`,

where `H in C[T]` and
`Phi(T,Z)=integral_0^Z L(T-F(s)) ds`. Thus `B -> B-H(A)` is an actual
polynomial target automorphism; no rational-in-`u` or approximate-root
subtraction is used.

If `k=deg L`, the coefficient of `Z^(dk+1)` in `Phi` is
`ell_k*(-f_d)^k/(dk+1)`, a nonzero constant. Hence the relation for `Z` is
monic after constant scaling. Since `Z in C(c,u)` and `C[c,u]` is normal,
`Z in C[c,u]`; its coefficients give `h,f in C[u]`. Then
`g=A-F(Z) in C[c,u] intersect C(u)=C[u]`, and the nonconstant polynomial
equation `g(u)=A-F(Z)` is monic in `u` over `C[A,B,Z]`. Transitivity gives
`u` integral over `C[A,B]` and finiteness of `C[u,Z]`.

The d=0 and d=1 arguments also pass: the former gives a direct monic
equation, and in the latter `a(u)(partial_u B)|_A=rho` forces all positive
`A` coefficients to be constants, with the remaining polynomial `g(u)`
nonconstant. Degree two is automatic because `cA_c`, `A_c`, and `1` span
the c-polynomials of degree at most two.

### RL and the q>1 subfield issue

The Laurent substitution is injective by the highest `c` coefficient. Its
image `B'=theta(C[x,y])` is normal because it is isomorphic to `C[x,y]`.
The field `Frac(B')` contains `u^q=theta(1/x)` even for `q>1`; it need not
contain `u`. CI makes `u`, hence `u^q`, integral over `B'`. Normality then
puts `u^q` in `B'`, which would put `1/x` in `C[x,y]`, contradiction.
This is branch-free and covers contracted charts. No global etaleness or
Euler data from the W16 cyclic cover is used.

## WH: INDEPENDENT SCOPE AUDIT

Weighted Euler identities yield

`E B A_c-D A B_c=q u J`,

and at `u=1`,
`E a'b-Dab'=q lambda`. Therefore `a,b` are coprime in `C[z]`.
Adjoining `s` with `s^q=u` and `z=c/s^p` gives
`A=s^D a(z)`, `B=s^E b(z)`, valid also for negative `p,D,E` in the field.

For `D,E>0`, if `u` were not integral, a maximal ideal of
`C[A,B,u^{-1}]` containing `u^{-1}` and a dominating valuation give
`v(u)<0`, hence `v(s)<0`. If `v(z)<0`, the highest z-term of `a` forces
`v(A)<0`; if `v(z)>=0`, both `a(z),b(z)` have strictly positive value, which
contradicts the Bezout identity `alpha*a+beta*b=1` in the valuation ring.
This is the standard valuation-domination criterion, with no discreteness or
numerical asymptotic parameter hidden.

The sign boundary cases also pass. `D=E=0` contradicts the Wronskian;
`D=0,E!=0` (and the symmetric case) forces one component to be a nonconstant
u-monomial; opposite signs force the transverse degrees to sum to one and
again give a nonconstant u-monomial; `D,E<0` forces `p<0` and every monomial
to contain `c`, so `a(0)=b(0)=0`, contradicting the Wronskian at zero.

The packet's family

`A=c^3+3c u^(2v)`,
`B=c^4+4c^2u^(2v)+2u^(4v)`

has `J=24v u^(6v-1)`, fails AD for both components, and satisfies the stated
monic relation. Under `q0=1,n=6v+1,beta=0`, the first pullback is polynomial,
the second has the exact `2*x^(-4v)` pole, and the rational source Jacobian is
`24v`. This is a control, not a Keller counterexample.

The packet correctly distinguishes the WH weight `q` from the independent
retained-chart integer `q0`, and does not claim leading-form or approximate
homogeneity suffices.

## PACKET 03: LEGAL DESCENT AND TERMINATION

The leading coefficient identity

`d*a*b'-N*a'*b=0`

is correct. If `N=md`, then `(b/a^m)'=0`, so `B-lambda*A^m` is a genuine
polynomial target shear with strictly smaller positive c-degree. The symmetric
case is identical. The sum of c-degrees is a natural-number ranking function;
the process terminates on the divisibility moves it actually knows. A c-degree
zero component is covered by CI (with components interchanged if necessary).

The gcd refinement `a=alpha*h^(d/g)`, `b=beta*h^(N/g)` follows from the
logarithmic derivative identity and unique factorization. It constrains only
leading coefficients, not full powers or exact roots. The packet correctly
leaves the residual `d,N>=3` with neither degree dividing the other as open;
it does not claim that all pairs reach AD or WH.

The two concrete controls are algebraically correct. For the `(3,6)` control,
the first leading-degree shear removes `A^2`; recovering `B0` additionally
uses the explicitly known lower shear `-2A`. For the `(3,9)` control, the
second leading-degree step does recover the quadratic after the `A^3` step.
The first should be worded as “one descent move plus one known legal lower
shear,” not as two shears certified by the divisibility algorithm.

## EXECUTED CONTROLS AND ORACLES

The author checker was run, but its agreement is not used as independent
proof evidence:

```text
python3 research/route-A-20260921/CI-37e70a97-astra/check_ci.py \
  --output research/route-A-20260921/CI-37e70a97-astra/review-ci-20260921/author-checks.json
```

It returned `PASS_FINITE_AUTHOR_CONTROLS_ONLY`, 421 assertions, 9 mutation
controls, Python 3.14.6/SymPy 1.14.0. The output explicitly records
`independent_review=NOT_RUN`, `repository_gate=NOT_RUN_PARTIAL_CHECKOUT`, and
`unrestricted_JC2=NOT_PROVED`. The checker source digest is
`bfdbe46c6c199a33cee0a6b7f52ebe8b2c58af9888cbc708d4eadb5d8ea5b10c` and the
output digest is `3dff8c7eda8eab4d5547107d4633ac77965d484a3247d37988754d32daa65dfc`.

Clean-room controls, written independently of `check_ci.py`, returned:

```text
python3 .../review-ci-20260921/independent_oracle.py
PASS: clean-room CI/RL exact controls
python3 .../review-ci-20260921/independent_wh_descent.py
PASS: clean-room weighted/descent exact controls
sage .../review-ci-20260921/sage_oracle.sage
PASS: independent Sage exact CI controls
```

The clean-room source digests are `b2a4e049a26402eef13bd5a09e99f05bf27a13095cb993426f1d34547b508dce`,
`5c009450737f0d46851af70562ac6b4f28d730121a4ea346eb3ec1d6547a52c4`, and
`82d249e9e8f9468cf1e217dd8df5b7d7874ebe8ab2e745ff25c8cac00650570f`.
The Sage-generated replay file was not used as an input. `python3 -m py_compile`
and `git diff --check` passed for the review artifacts. No Homebrew install or
`uv` environment was needed: the exact controls used already-installed
Python/SymPy and SageMath 10.9.

The controls include positive and negative/mutation cases for the Jacobian
sign, omitted `g'`, the corrected SEP coefficient, non-monomial rho, a single
critical point only at `u=0`, leading-form substitution, lost retained-source
polynomiality, q versus q0, the WH resultant constant, and the known lower
target shear. These are exact finite controls only.

## FIRST BAD BRIDGE

For the originally frozen 991ceef1 packet, the first false assertion is the
unused SEP coefficient; the exact repair is `beta_1=f'/h`. For the current
packet, CI/RL and WH have no bad load-bearing bridge. The first remaining
unsupported implication is source-global coverage: W16's geometric chart
adapter is not proved here, and packets 01--03 do not show that every actual
retained chart can be legally transformed into AD, exact WH, or a residual
that is otherwise excluded.

## CONDITIONAL SUFFIX THAT SURVIVES

* CI/RL excludes every exact AD or low-c-degree pair at the literal retained
  substitution, including contracted charts and `q0>1`.
* WH/RL excludes every exact same-weight weighted-homogeneous pair at that
  substitution, with no identification of WH `q` and retained `q0`.
* Packet 03 terminates only its divisibility shears and exposes a residual;
  it is not a universal reduction theorem.
* The R1 calibration, finite checks, and rational controls remain controls,
  not source constructions or JC2 certificates.

## UNNECESSARY DEPENDENCIES

The CI/RL algebra needs no global cyclic-cover etaleness, source Euler data,
W14/BGV chart-production theorem, trace regularity, or approximate-root
membership. WH needs only the elementary valuation-domination input. The W16
adapter is needed only when applying RL to an actual geometric chart, and its
global coverage remains author-level/open.

## NON-CLAIMS

No theorem here proves unrestricted JC2, a noninvertible polynomial Keller
pair, universal first-trace regularity, universal exact target descent, or
coverage of multiple-prime/singular-normalizer charts. A finite checker,
resultant, valuation control, or rational constant-Jacobian example does not
change those boundaries.

## REOPENING CONDITION

Reopen the remaining route only with (i) the two small text repairs above and
(ii) a source-faithful theorem forcing every surviving actual chart through
AD/WH or a new reviewed obstruction, including the contracted and
multiple/singular cases. A leading form, approximate root, finite jet, or
additional bounded numerical search is not that adapter.
