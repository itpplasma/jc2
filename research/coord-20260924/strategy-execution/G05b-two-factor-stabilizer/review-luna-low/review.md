# Independent Luna Low review: G05b two-factor stabilizer

**VERDICT: PASS WITH SCOPE.** The two exact factorizations and the D0
valuation obstruction are correct for the stated degrees, coefficients, and
chart. No E/M computation is needed. This is a marking calculation, not an
actual Keller-source construction or a classification of the full stabilizer.

## Frozen packet and source pins

The freeze names base commit
`de4c2a107186eeec260021c83740fa3a409a2290`, candidate SHA-256
`87b47ac90aa973cd3ebc86cfb8d8e8df1eee8f5ea21e62e091484d6b3b73984b`,
and patch SHA-256
`c3337f538a5a7a39d417494f3520d95fe5d2ef0b9dc137acb2fdbd769a500f31`.
The base resolves in Git, and the candidate and patch hashes match. All 15
listed input hashes also match, including the frontier, PLAN, mathematical
contract, G05 result/review/freeze, and original marked-shear proof/review.

I read the frontier and live-plan opening, the marked-shear theorem and its
review, the G05 proof and scoped review, and the triggered exact-computation
contract. `proof_context.py` indexes the authoritative graph rather than
these not-yet-integrated G05 packets; `--node G05b` is consequently unknown.
The graph is not evidence for or against this local claim. The exact local
proof and its frozen dependencies were audited directly.

## Independent D0 reconstruction

Work over `C((t))` with coefficient residue field containing the generic
unit `B0`, and write `B=B0+O(t)`, `B0!=0`. Thus any expression `1+O(t^k)`
with `k>0` is a unit of residue one. This gives a nonzero leading coefficient
whenever it is a nonzero product of powers of `a`, `b`, and `B0`.

For `U_n o L_m` (rightmost factor first),

```text
Y = y+b*x^m = b*B^m*t^(-2m)*(1+beta),
beta = t^(2m+3)/(b*B^(m+1)),
gamma = B^(1-m*n)*t^(2*m*n-2)/(a*b^n),
D = (1+beta)^n+gamma.
```

Indeed `x/(aY^n)=gamma/(1+beta)^n`, so factoring `aY^n` gives exactly
`X=a*b^n*B^(mn)*t^(-2mn)*D`. The correction orders are
`ord(beta)=2m+3>=7` and `ord(gamma)=2mn-2>=6`; hence `1+beta` and `D`
both have residue one. Multiplication gives

```text
t' = a*b^(n+1)*B^(mn+m)*t^(-2mn-2m)*D*(1+beta),
B' = a^3*b^(3n+2)*B^(3mn+2m)*t^(-6mn-4m)*D^3*(1+beta)^2.
```

Therefore `ord_D0(t')=-2m(n+1)` and `ord_D0(B')=-6mn-4m`. Both leading
coefficients are nonzero for every allowed `a,b,B0`; the unit factors
preclude cancellation.

For `L_m o U_n`,

```text
X = x+a*y^n = B*t^(-2)*(1+alpha),
alpha = a*t^(3n+2)/B^(n+1),
beta = t^(2m+3)/(b*B^(m+1)),
C = (1+alpha)^m+beta.
```

Here `ord(alpha)=3n+2>=8` and `ord(beta)=2m+3>=7`. Since
`y=b*B^m*t^(-2m)*beta`, the exact sum `Y=y+bX^m` is
`b*B^m*t^(-2m)*C`; `C` has residue one. Hence

```text
t' = b*B^(m+1)*t^(-2m-2)*(1+alpha)*C,
B' = b^2*B^(2m+3)*t^(-4m-6)*(1+alpha)^3*C^2.
```

Thus `ord_D0(t')=-2(m+1)` and `ord_D0(B')=-4m-6`, with nonzero leading
coefficients `b*B0^(m+1)` and `b^2*B0^(2m+3)`. Again no allowed
coefficient choice cancels the leading term.

Both transformed `t'` orders are negative, whereas the ordered D0 marking
requires `ord_D0(t)=1`. This alone excludes these two families from that
marked stabilizer. The exponent formulas hold for every `m,n>=2`, with all
correction orders strictly positive; no exceptional degree or nonzero
coefficient case is omitted.

## Scope, first open word class, and surviving evidence

G05's reviewed `U L U` result is a separate three-factor input. Together the
two packets exclude the displayed `U L`, `L U`, and `U L U` nonlinear shapes
at D0. They do not imply an all-word result. By length, the first alternating
three-factor shape still untested is `L U L`; longer alternating words,
including length four, also remain open. Affine factors and affine endpoint
factors remain outside this calculation.

The surviving established marked subgroup is the high-tail upper-shear
subgroup from the marked-shear proof: `x -> x+h(y)` with `h` in
`y^N C[y]` for a sufficiently large cutoff protecting the specified finite
jets. The separate affine result has only its stated residue-only affine
scope; neither result identifies the full marked stabilizer.

**FIRST BAD BRIDGE:** none within the claim. The first unsupported extension
would be from these individual word exclusions to exclusion of every
lower-containing reduced word; in particular, no argument here controls
`L U L` or cancellation through longer alternation.

**CONDITIONAL SUFFIX THAT SURVIVES:** none is required. Each asserted
two-factor exclusion follows directly from the exact local calculation.

**NON-CLAIMS:** no E/M calculation; no affine endpoint factors; no longer
words; no full-stabilizer theorem or width bound; no Keller-source
construction; no JC2 conclusion. G05 remains only its separate `U L U`
scope.

**REOPENING CONDITION:** an exact D0 valuation argument for the next word
class `L U L`, or a justified all-word invariant handling leading-term
cancellation, is needed to extend beyond the audited families.
