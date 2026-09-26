# Independent review: Q-content endpoint at s=1

## Disposition

**Accept the scoped exclusion.** For the fixed profile `r=s^3(s-1)`,
`(h,k)=(2,3)`, `A_0=r^2`, `B_0=r^3`, and the stated first-Jacobian
equation, the candidate correctly excludes a same-array extension with a
Q-content endpoint at `s=1`. The proof uses only E1 and the polynomial R2
lift condition. I found no sign, index, or divisibility gap in that chain.

This is conditional on the recorded E1 reduction applying to every first
layer in this fixed profile. It does not exclude P-content, other profiles,
or the `Pi=1` boundary, and does not establish an extension or a general W16
integrality result.

## Independent derivation

Let `f=A_1`. With `Z=G_1/G_0-f/A_0`, the given E1 equation is

```text
2r Z' + r' Z + kappa/c_0 = 0.
```

For `r=s^3(s-1)`, substitution verifies `Z_0=-kappa/(c_0 s^2)`:
`2r Z_0'+r'Z_0 = -kappa/c_0`. If `Z` is another rational solution,
their difference `Y` satisfies `2rY'+r'Y=0`, hence `(rY^2)'=0`.
Thus either `Y=0` or `Y=C/sqrt(r)` for a nonzero constant. The latter is
not rational because `r` has odd valuations 3 at zero and 1 at one, so it
is not a square in `C(s)`. The rational solution is unique.

Since `G_0=c_0r^2` and `A_0=r^2`, the definition of `Z` then gives

```text
G_1 = G_0(Z+f/A_0) = c_0 f - kappa*r^2/s^2.
```

The exact second power row is

```text
2r B_2 - 3r^2 A_2 = (3/4) f^2.
```

If `A_2,B_2` are polynomials, its left side is divisible by `r`, so
`r | f^2`. At `s=1`, `r` has valuation one. Therefore
`2 ord_1(f) >= 1`, and integrality of the valuation gives `ord_1(f)>=1`;
equivalently `f(1)=0`. Evaluating the E1 expression at one is legitimate
because `s^2` is nonzero there. Both terms vanish: `c_0 f(1)=0` and
`r(1)^2=0`. Hence `G_1(1)=0`.

At a Q-content fibre `s=1`, `Q(1,t)=0` while the nonzero linear fibre of
`P` has coefficient `c_1!=0`. From `W=Q^2-P^3`, the required coefficient
in the array is `G_1(1)=-c_1^3`, which is nonzero. This contradicts
`G_1(1)=0`. The index/sign agree with the already recorded endpoint
convention: the selected first-layer representative also fails precisely
because its Q-content condition is `G_1(1)=-c_1^3`.

## Scope and caveat

R2 divisibility is used only as a necessary condition; no assumption that
every such `f` extends through later rows is needed. Thus the reasoning
rules out every full extension in this fixed stratum, even if only some R2
prefixes extend. The cited E1 ODE is the decisive prior premise. I verified
its rational solution and uniqueness directly, but this review does not
rederive the prior reduction from the original Jacobian coefficient system.
The candidate states that the reduction was reviewed for the fixed profile;
if that premise is not in force for the same carrier and all first layers,
the endpoint conclusion is conditional on it.

## Frozen inputs and provenance

Review worktree base: `ed9230009c89fd517192009ba057ac9b87f4ecdd`.

Candidate patch digest from its freeze: `02b169be87ab91148cc68b8d06b04510dbc46edfce17f54710f685b0750c1311`.
The candidate file hash below agrees with its sibling freeze.

| Input | SHA-256 |
|---|---|
| Candidate `continuation-q-endpoint-wave10-20260926/result.md` | `005cb8d40211b5a50e2967c04fc467ed11871c5b491702567c2ea7125bbf1024` |
| Candidate `freeze.json` | `e8d5facc756d1693c93e4e7e44f2cb224b1ee537c13e0baf276e1abc55487b19` |
| Prior ODE/fibre result `content-versus-ode-root/result.md` | `c5a83dbcd0d65efc1520668eea7fc4ab2814f5c5351aaf1690833d93c29f22e8` |
| Prior arbitrary R2 family `continuation-worker-20260926/result.md` | `a979aa4866898f55b43ff11dfbaa3c0c2615d80bf9604764c99156776538d272` |
| Prior endpoint coefficient convention `continuation-l4w5-20260926/result.md` | `bfbf4a2968c279c06b50d70ab8f050c20e768e3f2c14062f64193a4ae7831d74` |

No candidate or shared state was edited. This review is independent evidence,
not a promotion or repository status change.
