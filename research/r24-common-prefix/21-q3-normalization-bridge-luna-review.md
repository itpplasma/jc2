# R24 note 20 — Luna review of the q=3 normalization bridge

19 September 2026. `INDEPENDENT-PASS` at the exact stated hypotheses. No
repair was needed. This review checks the diagonal source/target operation and
does not close the inherited RNS-to-normal-form implication.

## Frozen review inputs

The current base is

```text
95f44de52343a98327cf16e1900edc1c8853fb64
```

The reviewed note has SHA256

```text
8a2d4fcbfc0dd0fe74cda0fcee0aab7393fbb2667135144c7630bbd6c9dfac24
```

It is tracked and unchanged at the base; the digest of
`git diff 95f44de52343a98327cf16e1900edc1c8853fb64 -- research/r24-common-prefix/20-q3-normalization-bridge-review.md`
is the empty-diff digest

```text
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The directly replayed packet inputs were frozen as follows:

```text
13-q3-smallest-source-polar-budget.md  3c9aa4d097721d2267951c71c039f89d7a53c80a0ec92e55c13da8c685f7d182
check_q3_smallest_polar_budget.py      a0e42faf470b2be9e22cf012527bc5b6d86193f9139b6a69f5d0ecf90cdb36d0
01-global-polynomial-prefix.md         64c351aa8b245feac6bf38e5e731d507a479d1b45f1c590658adb19fe045cd4b
02-terminal-newton-and-controls.md     e68c968812010aea9b282cbf504e5873d404701a31092f2aa1c5491a1625ae6b
```

## Verdict

```text
VERDICT: PASS
REVIEWED SCOPE: diagonal normalization, Jacobian and corner equations, toric
coordinate change, A(W)=W^2 normalization, leakage scaling, reversibility,
and the exact source/normalization scope gap.
FIRST BAD BRIDGE: none within the stated hypotheses
REPLACEMENT ARGUMENT: none
```

The exact packet replay was run with

```text
python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
python3 research/r24-common-prefix/check_global_prefix.py
```

They report respectively `PASS R27 smallest-q3 polar budget` with the
squarefree infinity orders `27,30` and affine length `24`, and `PASS: 660/660
exact checks`.

## Diagonal equations and toric coordinates

For `Ptilde=mu*P(a*x,b*y)` and `Qtilde=nu*Q(a*x,b*y)`, the chain rule gives

```text
J(Ptilde,Qtilde)=mu*nu*a*b*J(P,Q).
```

With `mu=a^(-4)*b^(-6)`, the P-corner remains one. The Jacobian choice
`nu=(mu*a*b)^(-1)=a^3*b^5` is correct and preserves a nonzero Q-corner. If
the Q-corner is fixed as well, its target rectangle corner scales by
`a^(2s)*b^(3s)`, so `nu=a^(-2s)*b^(-3s)` is correct. Combining this with
the Jacobian equation gives

```text
a^2*b=alpha,
a^(2s+3)*b^(3s+5)=1,
a^(4s+7)=alpha^(3s+5).
```

Since `alpha` is nonzero and the field is `C`, the last equation has a
nonzero solution `a`, followed by `b=alpha/a^2`. No source translation or
illegal division is used.

In the two toric charts, `X=a*x`, `Y=b*y` gives directly

```text
Z=X^2*Y=(a^2*b) z=alpha*z,
T=X/Z=t/(a*b).
```

Thus the transformed face is

```text
Ctilde(z)=alpha*C(alpha*z),
Ctilde(z)^2=z^(-4)*(z-1)^2,
```

so the finite root is genuinely `z=1`.

## Terminal normalization and leakage

For `z=1+t^4 W`,
`t^(-8)*Ctilde(z)^2=W^2/z^4`, hence the zeroth terminal row is exactly
`A(W)=W^2`. Before scaling, the same raw terminal substitution gives
`A_alpha(W_alpha)=alpha^(-4)*W_alpha^2`.

The coordinate relation is exact:

```text
W_alpha=alpha*(a*b)^4*W.
```

If the old raw terminal expansion is
`P_old=A_alpha(W_alpha)+lambda*T+O(T^2)`, then the new raw expansion is
`Ptilde=mu*P_old` with `T=t/(a*b)`. Its first scalar row is therefore

```text
lambdatilde=mu/(a*b)*lambda=a^(-5)*b^(-7)*lambda.
```

The leading quadratic also checks exactly:
`mu*alpha^(-4)*[alpha*(a*b)^4]^2=1`, so no hidden target reparametrization
is being used. The scaling factor is nonzero, and the diagonal map and its
inverse preserve monomial support and intersection multiplicities. Therefore
`lambda != 0` is invariant and the normalized packet comparison is reversible
once the old hypotheses hold.

## Scope boundary

The candidate correctly assumes, rather than proves for every RNS passport
source, the maximal-span face
`C(Z)^2=Z^(-4)*(Z-alpha)^2`, the normalized P-corner, a finite nonzero face
root, and the direct `(q=3,ell=0,m=1)` row with `lambda != 0`. The earlier
common-prefix notes allow `Z=h(T)+T^4 W`; a diagonal scaling changes the
coefficients of `h` but does not remove a nonconstant prefix. Thus the
stronger implication from every RNS passport source to the literal
`Z=1+t^4 W` packet remains open, exactly as note 20 states.

```text
CONDITIONAL SUFFIX THAT SURVIVES: the packet-13 q=3 calculation may use the
alpha=1, A(W)=W^2 chart after this bridge's hypotheses are supplied.
UNNECESSARY DEPENDENCIES: none for the audited scaling identities.
NON-CLAIMS: no proof that all RNS sources satisfy the maximal-span/direct-m=1
hypotheses, no removal of a nonconstant common prefix, no partition or
passport elimination, and no unrestricted JC2 conclusion.
REOPENING CONDITION: reopen if a source translation or target reparametrization
is used, if the face is not the displayed maximal-span square, or if lambda is
claimed invariant without the stated diagonal transformation.
```
