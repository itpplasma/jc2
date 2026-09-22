# Bounded independent audit: prime-degree descent in Corollary 4.2

Date: 22 September 2026. Review mode: narrow proof audit. No author,
authoritative-status, PLAN, proof-graph or route-ledger file was edited.

## Freeze and exact dependencies

The assertion audited is the new extension in the Fable review at
`e72706866e4abc5ce80092b603db914392b97683`:

```text
for every prime p and every N>=1, the legal divisibility descent extends
the coprime theorem to the chart degree pairs (p,N) and (N,p), with arbitrary
leading coefficients, under J in C[u]\{0}.
```

The current repaired candidate is at `main@39274b472d3259abee7afa698358932d9a0c4ce3`.
The descent argument itself is unchanged by the three repairs in that commit;
the reviewed candidate file has SHA-256

```text
CHART-nonconstant-leading/02-result.md
3c952f0fd5f0179b8030397ced9d889fe79508644ff6bb1e406f91abcccfd3f
```

The exact consumed dependencies are:

```text
Theorem 2/3 candidate:       blob 3bf77c81c030d8e32e0a8ea8a58c8958698c56cf
packet-03 legal descent:     blob c0854fe291e3710bd4e21c18f75c244a92740d30
packet-03 SHA-256:            9fb685a5644f8252d0624e1028182dafbd3da775304e00b5e6bb2ace5f817027
CUBIC-cascade Theorem 2:     blob 216738e50b2eb4e73ccf71d00709025d96f24fac
CUBIC final review:           blob ab6918ee2dfa3cd414851f0d82e944f1f51e2db5
CI/RL review:                 blob a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d
Fable review under audit:     SHA-256 af7c4e1c55e19acb80d8d948262ad7a384c2b438ea1e38b9af31e1484fdefb41
```

I use Theorem 3 only at its repaired, independently reviewed scope: positive
coprime `Z`-degrees, arbitrary polynomial leading factor, and
`J in C[u]\{0}`. I use packet 03 only for the literal polynomial target shear
and its preservation of the generated ring and Jacobian. The CI/RL dependency
is downstream of integrality; it is not needed to prove the prime descent
itself. The CUBIC-cascade review supplies the all-coprime integrality theorem,
including `d=1`.

## Verdict

**PASS-WITH-SCOPE.** The prime extension is a genuine consequence of the
reviewed coprime Theorem 3 and the legal shear, for every prime `p>=2` and
every positive `N`. All zero-degree and termination branches are controlled.
The current candidate text explicitly names only `(3,N)` and `(N,3)`, so the
all-prime wording is a derived extension that should be stated explicitly in
any later authoritative integration. That is a packaging omission, not a
mathematical gap in the claimed extension.

## 1. The legal shear, including arbitrary leading coefficients

Let `A,B in C[Z,u]` have positive `Z`-degrees `d,N` and

```text
J(A,B)=rho(u) != 0.
```

Write `a_d(u)=lc_Z(A)` and `b_N(u)=lc_Z(B)`. The coefficient of
`Z^(d+N-1)` in the Jacobian is

```text
d a_d b_N' - N a_d' b_N = 0.
```

If `N=m d`, then

```text
(b_N/a_d^m)' = 0,
```

so `b_N=lambda a_d^m` for a constant `lambda in C^*`. The operation

```text
B_1 = B - lambda A^m
```

is polynomial, has strictly smaller `Z`-degree than `B`, and satisfies

```text
J(A,B_1)=J(A,B),       C[A,B_1]=C[A,B].
```

The last equality is literal: `B=B_1+lambda A^m`. No property of the old
leading factor `h` is transported through the shear. The next step recomputes
the leading-coefficient equation for the new pair. Thus a nonconstant leading
coefficient creates no additional obstruction to the descent.

The symmetric operation applies when `d=mN`; alternatively one may exchange
the two components, changing `J` only by a harmless sign.

## 2. Prime pair `(p,N)`: a complete termination proof

Fix a prime `p>=2`, let `d=p`, and assume `N>=1`.

If `p` does not divide `N`, then `gcd(p,N)=1` and Theorem 3 applies
immediately, with no shear.

If `p` divides `N`, use the preceding operation with
`m=N/p` and keep `A` fixed. Let `N_1=deg_Z(B_1)`. Then

```text
0 <= N_1 < N,
J(A,B_1)=rho(u) != 0,
C[A,B_1]=C[A,B].
```

The zero-degree branch cannot occur for `p>=2`. Indeed, if `N_1=0`, then
`B_1=b(u)`. If `b'(u)=0`, the Jacobian is zero, contrary to the hypothesis.
If `b'(u)!=0`, then

```text
J(A,B_1)=A_Z b'(u)
```

has `Z`-degree `p-1>=1`, so it cannot equal the `Z`-free polynomial
`rho(u)`. Hence `N_1>=1`.

Now repeat only if `p` divides `N_1`. The positive integer `N` strictly
decreases, so after finitely many legal shears one reaches a positive
`N_r` with `p` not dividing `N_r`. Since `p` is prime,

```text
gcd(p,N_r)=1.
```

Theorem 3 applies to `(A,B_r)`, yielding that `u` is integral over
`C[A,B_r]`. The repeated ring equalities identify this ring with the original
`C[A,B]`, so the integrality conclusion is also over the original chart
ring. If the pair is a literal W16 pullback, the reviewed RL normality
argument then supplies the downstream contradiction.

This proof includes `N=p`: the first legal shear uses `m=1` and strictly
lowers the degree of `B`; if the new degree is still divisible by `p`, the
same step repeats.

## 3. Symmetric pair `(N,p)`

For `deg_Z(B)=p` and `deg_Z(A)=N`, either `p` does not divide `N`, in which
case the pair is already coprime, or `p` divides `N` and the symmetric shear

```text
A_1=A-lambda B^(N/p)
```

strictly lowers the degree of `A`, preserves `J` and the generated ring, and
leaves the degree of `B` equal to `p`. The same decreasing-degree argument
reaches a positive degree not divisible by `p`, hence a coprime pair. The
zero-degree branch is ruled out by the identical calculation after exchanging
`A` and `B` (or by replacing `J` with `-J`). Theorem 3 and then RL apply as
above.

## 4. All zero-degree and boundary cases

The advertised prime statement normally has `N>=1`; under that scope the
fixed degree `p` is always positive and the argument above shows that an
intermediate zero degree is impossible. For completeness:

* If a general descent reaches `d=0` or `N=0` while the other degree is at
  least two, the nonzero Jacobian equation is impossible. For example, if
  `B=b(u)` and `d>=2`, then `J=A_Z b'(u)` is either zero or has positive
  `Z`-degree.
* If the other degree is one, say `A` has `Z`-degree one and `B=b(u)` is
  nonconstant, then `u` is directly integral over `C[B]`: after scalar
  normalization, `b(T)-b(u)=0` is monic in `T`. If `b` is constant, `J=0`.
* If both components have `Z`-degree zero, their Jacobian is zero.
* No shear can produce the zero polynomial itself, because the Jacobian is
  preserved and the zero polynomial would force `J=0`.

Thus the general descent's zero-degree branch is correctly separated from the
positive coprime Theorem 3 branch. In the prime case `p>=2`, only the first
impossibility bullet is needed.

The case `p=2` is not exceptional. For odd `N`, Theorem 3 applies directly;
for even `N`, the repeated `B-lambda A^(N/2)` shears terminate at a positive
odd degree, or would hit the already-impossible zero branch. No appeal to a
special cubic theorem is needed.

## 5. What is and is not proved by the extension

The mathematical extension is therefore:

```text
Theorem 3 for positive coprime degrees
+ legal divisibility shear
=> integrality for every (p,N) and (N,p), p prime, N>=1,
   with arbitrary polynomial leading coefficients.
```

The extension does not say that every degree pair reaches a coprime pair. For
composite `d`, a common divisor can remain while neither degree divides the
other; this is the recorded `gcd(d,N)>=2` residual. The prime argument works
only because `gcd(p,N)>1` is equivalent to `p|N`, exactly the divisibility
condition needed for a legal shear.

It also does not prove source-to-chart entrance. To turn the algebraic result
into a Keller exclusion one still needs the literal W16 pullback hypotheses
and the reviewed RL normality argument. Multiple primes, singular
normalizers, nondividing composite gcd, and unrestricted JC2 remain open.

## Review output

```text
VERDICT: PASS-WITH-SCOPE
REVIEWED SCOPE: legal target descent, all (p,N)/(N,p) with p prime>=2,
                N>=1, and all zero-degree/termination branches
FIRST BAD BRIDGE: none in this scope
CONDITIONAL SUFFIX: Theorem 3 -> repeated legal shears -> same-ring
                    integrality -> reviewed RL, under the literal chart
                    entrance
UNNECESSARY DEPENDENCIES: CI low-degree exclusions are not needed for p>=2;
                          CUBIC-cascade is used only through Theorem 3
NON-CLAIMS: composite nondividing gcd, source/chart coverage, JC2, novelty
INTEGRATION NOTE: add the all-prime sentence and the fixed-p orientation to
                  Corollary 4.2; current text explicitly records only p=3
REOPENING CONDITION: a legal-shear failure, a prime-degree zero branch with
                     nonzero J, or retraction of Theorem 3/legal descent
```
