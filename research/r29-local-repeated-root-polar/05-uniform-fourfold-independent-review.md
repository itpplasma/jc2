# R29 note 04 Astra Max discovery audit

18 September 2026. **DISCOVERY AUDIT — LUNA MAX REVIEW PENDING.** This Astra
Max discovery audit examines the candidate uniform multiplicity-four bound in
note 04 at the frozen commit
`1cc8e9e9fb9caadc0cb5f5ece0df66e4e548eb06` (tree
`cd4c76a26799ce02e4fe4d8d275dff46d81b1532`). It does not review unrestricted
JC2.

## First invalid bridge

Notes 03 and 04 use the implication

```text
b != 0 and C0 != b^2/(4e)  ==>  I(F,G)=6.
```

This is false on the legal stratum `C0=0`. The weight-(1,2) chart
`s=v^2 z` omits a branch at `z=infinity`.

The exact specialization

```text
a=d=C0=C1=C2=0,  e=b=D0=1,  lambda=1
```

has local intersection `I(F,G)=7`. A second legal specialization,

```text
a=1, d=0, e=b=1, C0=C1=C2=D0=0,  lambda=-1,
```

has `I(F,G)=9` at the fourfold root. These are exact local calculations;
they refute the intermediate equality, not the headline inequality
`I <= 14`.

The three committed checkers pass, but none checks this omitted chart. The
position-honest local family, the legal divisions on the treated Hensel
branch, the `d=0` obstruction, and the characteristic-zero elimination of
contacts 5--8 on that branch remain valid.

## Partial repair of the omitted chart

For `b != 0` and `C0=0`, the polar `F=0` has two smooth local branches. One
has

```text
s = -(2e/b) v^2 + O(v^3)
```

and contributes four units. The other has

```text
v = -(C1/(2b)) s + O(s^2),
```

and its leading `G` coefficient is

```text
D0 - C1^2/(4b).
```

Thus the generic value is seven. The whole `C1=0` stratum is bounded by
nine: its only higher-contact subcase has `D0=0`, and the order-five
coefficient is `-b/4`.

For `C1 != 0`, scaling the second branch to slope one gives

```text
C1=-2b,  D0=b,  lambda=b(1-a) != 0,
j=(2e+C2)/b.
```

The next contact equation is

```text
d(a+1)^2 - 2a^2(a+1) - b(j^2+1/4)=0.
```

The cases `a=-1` and `a != -1, j=0` have exact resultant certificates
excluding further contact beyond a total contribution of 13. The generic
case `a != -1, j != 0` remains open; its first two equations determine `d`
and `e` after legal division by `b*j*(a+1)*(1-a)`.

## Missing `[4,2]` accounting

The local fourfold bound alone does not finish `[4,2]`. A quadratic `B` can
have its double zero at the separate double root while being nonzero at the
fourfold root. The low-contact strata at the fourfold point therefore need a
separate bound at the other repeated root. The committed note only proves
the one-unit contribution there when `B=b(u-a)^2` at the fourfold root.

Consequently neither the complete `[4,2]` exclusion nor the uniform
`[4,1,1]` exclusion is established by note 04. This discovery audit is not the
mandatory independent Luna Max review.

## Scope and reopening condition

The finite Hensel certificate remains exact scoped evidence for the branch
`C0=b^2/(4e)`. Packet 13's fixed 27-unit contribution and its required
24-unit opposite-face budget are unaffected. No counterexample to the
headline `I <= 14` bound was found, and no unrestricted JC2 statement is
claimed.

To reopen promotion, supply (i) a complete contact bound for the generic
`C0=0` branch including all legal divisions, and (ii) coupled `[4,2]`
accounting for every quadratic-`B` vanishing distribution. Freeze the
repaired candidate and obtain a fresh independent Luna Max review.
