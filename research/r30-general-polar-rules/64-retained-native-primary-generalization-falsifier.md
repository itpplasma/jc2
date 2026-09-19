# R30 retained-native primary formula — exact nonprimitive falsifier

19 September 2026. **REFUTED at the stated all-positive-parameter scope;
EXACT-COMPUTATION-SCOPED.** Companion checker:
`check_retained_native_primary_generalization.py`.

This note tests the proposed extension of the q=3 retained-prefix primary
order to the full native-band family associated with
`H=y^k*(x^a*y^b-1)`. It supplies an exact P-only counterexample to the
unqualified positive-integer formula

```text
I_primary = M*(D-k-1)-b,
M=a*r, N=(k+b)*r, D=M+N.
```

No source-to-chart bridge, Keller mate, or JC2 conclusion is asserted.

## Precisely defined native low-jet family

Fix positive integers `a,b,k` and `r>=2`, and put

```text
M=a*r,  N=(k+b)*r,  D=M+N,
H=y^k*(x^a*y^b-1),  P_*=H^r+x.
```

Let `V` be the coefficient space of polynomials supported in the literal
rectangle `0<=i<=M`, `0<=j<=N`. Define the truncated toric-jet map by

```text
T(R)(t,w) = R(t^b, t^(-a)+t^(a*(k-1))*w),
```

and let `K` be the subspace of `R` for which every coefficient of
`t^e*w^h` with `e<=b` vanishes. Equivalently, for the monomial `x^i*y^j`
the row `(e,h)` of the exact jet matrix has entry

```text
binomial(j,h)  if e=b*i-a*j+a*k*h,
0              otherwise.
```

Thus `P=P_*+Delta`, `Delta in K`, is the complete native coefficient band
that preserves the canonical retained-prefix rows through order `t^b`; no
kernel direction is set to zero. When `a*k>b`, the base has

```text
T(P_*) = b^r*w^r + t^b + O(t^(b+1)),
```

so every member of this slice has the normalized residual `lambda=1`.
Translated nonconstant-prefix slices require a separate affine jet map; they
are not silently identified with this canonical slice.

## Exact counterexample

Take

```text
(a,b,k,r)=(2,2,2,2),   (M,N,D)=(4,8,12).
```

The following member is `P_*+Delta` with
`Delta=(x*y-1)*(x*y^2-y-1)`:

```text
P = x^4*y^8 - 2*x^2*y^6 + y^4 + x
    + x^2*y^3 - 2*x*y^2 - x*y + y + 1.
```

It is in the exact kernel family: direct substitution gives

```text
P(t^2,t^(-2)+t^2*w)
 = 4*w^2 + t^2
   + t^4*(20*w^3-w) + t^6*w^2 + t^8*41*w^4 + t^10*w^3
   + 44*t^12*w^5 + 26*t^16*w^6 + 8*t^20*w^7 + t^24*w^8.
```

Hence the retained-prefix residual is exactly `lambda=1 != 0`, and the
support rectangle and top coefficient `[x^4*y^8]P=1` are unchanged. The
homogenized primary chart is

```text
Phi(X,sigma) = (X^2-sigma^4)^2 + X*sigma^11
              + sigma^7*(X-sigma^2)*(X-sigma^2-sigma^3),
F=Phi_X,
G=12*Phi-sigma*Phi_sigma-X*Phi_X.
```

Exact differentiation gives `deg_X(F)=3`, `deg_X(G)=4`, with leading
coefficients `4` and `8` at `sigma=0`. The exact resultant is

```text
Res_X(F,G) = 16*sigma^32 * (
      32*sigma^12 - 77*sigma^11 + 4*sigma^10 + 65*sigma^9
    + 24*sigma^8 - 72*sigma^7 - 28*sigma^6 + 208*sigma^5
    - 256*sigma^4 - 128*sigma^3 - 64*sigma^2 - 256).
```

Therefore the primary projective gradient-polar order at `[0:1:0]` is
exactly `32`, with leading coefficient `-4096`. The proposed formula gives

```text
M*(D-k-1)-b = 4*(12-2-1)-2 = 34,
```

so the difference is exact and nonzero. This is not a degree-drop artifact:
the displayed polar degrees are stable. It is not a common-component
artifact either: the checker finds gcd `1` for both the affine gradients and
the two homogeneous projective polars, and the resultant is nonzero.

The obstruction is the nonprimitive toric pair `gcd(a,b)=2`. The old sparse
formula is independently valid for its sparse seed, but it does not persist
under the complete low-jet native-band deformation at this nonprimitive
weight. Any repaired theorem must either include the ramification index in
the formula or impose a primitive-weight hypothesis plus a new proof.

## Controls and surviving scope

The checker also constructs the same exact kernel family for primitive
weights and replays the predicted orders on the controls

```text
(a,b,k,r)=(2,1,2,2),(2,1,2,3),(2,1,2,4),
           (3,2,2,2),(2,9,10,2),
```

obtaining respectively `27,71,135,64,115`. These are controls only; they do
not prove the primitive all-parameter assertion. The `lambda=0` sparse
boundary has a gradient common component and is outside the hypothesis.

The first unsupported implication after this falsifier is:

```text
primitive (gcd(a,b)=1) + arbitrary translated retained prefixes
  => I_primary=M*(D-k-1)-b for every legal native specialization.
```

The q=3 translated family in notes 60/61 proves this only at its stated
q=3 scope. Lower-degree/rank-drop strata and the source/Keller bridge remain
open. No PLAN or proof-graph edit is made here.

## Exact replay

```text
python3 research/r30-general-polar-rules/check_retained_native_primary_generalization.py
```

Fresh independent Luna review is required for the counterexample's family
membership, homogenization, resultant, and common-component checks.
