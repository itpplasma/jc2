# Luna Max review — retained-native primary formula falsifier

19 September 2026. **PASS WITH SCOPE.** This independent review audits the
exact nonprimitive counterexample in note 64 and its checker. The counterexample
does refute the displayed all-positive-parameter extension; the primitive
controls remain controls only. No PLAN or proof-graph promotion is made.

## Frozen packet and base

The reviewed input bytes were frozen at

```text
b4a6029d63625b9309390851aba57ba5fcbbdbe3
```

The current branch advanced to `8121cc2a` during the audit; those later
cross-model review commits were not used as mathematical premises. The
untracked candidate/checker hashes at the freeze are exactly:

```text
4482a4b03835566cec22b96b2e61503f7d4bc63bf7d35b19d07bc4e8caed99bd  64-retained-native-primary-generalization-falsifier.md
02344e580f527e5c43233147b0af145ca0f524950c7d56595e474ab1739915b6  check_retained_native_primary_generalization.py
```

Their `/dev/null` binary-patch digests are

```text
c4f315f529b686f3603708c7a1c0e18e90d84d89c3ae59ccb624472f42717004  candidate
a47eb467213b466c15d765bc15e8542b3a57487d5a481899cc7ff0060e166cec  checker
```

## Kernel/support audit

For `(a,b,k,r)=(2,2,2,2)`, the declared rectangle is
`0<=i<=4, 0<=j<=8`, with `(M,N,D)=(4,8,12)`. Under

```text
x=t^2,  y=t^(-2)+t^2*w,
```

the monomial exponent is exactly `e=2*i-2*j+4*h`; the checker constructs all
rows with `e<=2` and binomial coefficient `binomial(j,h)`. It finds rank `22`
on the `45` monomial columns and nullity `23`, so this is the literal kernel
of the stated truncated jet map, not an informal list of allowed terms.

The proposed

```text
Delta=(x*y-1)*(x*y^2-y-1)
```

expands to `x^2*y^3-2*x*y^2-x*y+y+1`, lies in that exact kernel, and preserves
the top coefficient. Direct substitution gives

```text
P(t^2,t^(-2)+t^2*w)
 =4*w^2+t^2+t^4*(20*w^3-w)+t^6*w^2+t^8*41*w^4
  +t^10*w^3+t^12*44*w^5+t^16*26*w^6
  +t^20*8*w^7+t^24*w^8.
```

Thus the retained coefficient is `lambda=1`, and the support/kernel claim is
literal. No coefficient-zero or residual division is hidden in this step.

## Homogenization, degree stability, and resultant

The checker and an independent Sage resultant replay agree on

```text
Phi=(X^2-sigma^4)^2+X*sigma^11
    +sigma^7*(X-sigma^2)*(X-sigma^2-sigma^3),
F=Phi_X,
G=12*Phi-sigma*Phi_sigma-X*F.
```

`deg_X(F)=3`, `deg_X(G)=4`, with leading coefficients `4` and `8`; hence the
order is not caused by a degree drop. Exact elimination gives

```text
Res_X(F,G)=16*sigma^32 * (
  32*sigma^12-77*sigma^11+4*sigma^10+65*sigma^9
  +24*sigma^8-72*sigma^7-28*sigma^6+208*sigma^5
  -256*sigma^4-128*sigma^3-64*sigma^2-256).
```

The bracket has nonzero constant `-256`, so the selected primary order at
`[0:1:0]` is exactly `32`, with leading coefficient `-4096`. The proposed
unqualified formula gives

```text
M*(D-k-1)-b=4*(12-2-1)-2=34,
```

which differs by two. The counterexample is therefore an exact falsifier of
that all-positive-parameter formula, not merely a timeout or numerical
experiment.

The checker also obtains gcd `1` for `(P_x,P_y)` and gcd `1` for the two
homogeneous gradient polars. Together with the nonzero resultant, this rules
out explaining the order-32 discrepancy by a common component. The
lambda-zero sparse boundary is separately identified as a common-component
case and is not used in the falsifier.

## Primitive controls and replay

The exact replay returned:

```text
PASS exact retained-native nonprimitive falsifier
counterexample parameters: (a,b,k,r)=(2,2,2,2), lambda=1
counterexample primary order: 32
proposed M*(D-k-1)-b: 34
primitive kernel controls:
 (2,1,2,2)->27, (2,1,2,3)->71, (2,1,2,4)->135,
 (3,2,2,2)->64, (2,9,10,2)->115
primitive all-parameter theorem and source/Keller bridge: OPEN
```

These are exact kernel samples and finite controls, not a proof of the
primitive formula. The independent sparse-seed replay separately confirms
the `(2,9,10,2)` value `115` for the undeformed seed; that does not transfer
the formula to arbitrary native kernel directions.

## Verdict and scope

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact truncated-jet kernel definition, the `(2,2,2,2)`
  member, support and retained lambda, stable polar degrees, affine and
  homogeneous gcd controls, exact resultant order 32, and the arithmetic
  mismatch with the proposed order 34.
FIRST UNSUPPORTED IMPLICATION: none inside the stated nonprimitive
  counterexample. The next open implication is primitive gcd(a,b)=1 plus
  arbitrary translated/native retained-prefix data => the old order formula;
  the finite primitive controls do not establish it.
SCOPED REPAIR: none. The note correctly labels the all-positive formula
  refuted and preserves the primitive/source/Keller questions as OPEN.
CONDITIONAL SUFFIX: the exact counterexample can be used to retire the
  unqualified formula and motivate a ramification-index or primitive-weight
  repair, subject to a separate review of any repaired theorem.
NON-CLAIMS: no primitive all-parameter theorem, no source-to-chart bridge,
  no Keller mate, no global q=3 closure, and no JC2 conclusion.
```
