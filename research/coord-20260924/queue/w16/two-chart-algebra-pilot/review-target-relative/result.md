# Target-relative conductor check for the q=1 chart

24 September 2026. Independent scoped check of the proposed target-relative
conductor route. Base commit: `c059980ccebd4c56385a883ba0ee5628e7b0a032`.
The frozen lead result read at intake had SHA-256
`b3d78b41cce8cf810a75575cb3857fe32dc09d5bc08c8ed377090afbddb3e104`.

## Claim and scope

Fix the reviewed chart

```text
S=C[s,t], T=C[u,c], u=1/s, c=s^3*t+s,
I=S intersect T=C[t,st,s^2*t,c].
```

The source-open retains `s=0`, where `u` has a pole; the chart divisor
`u=0` marks the missing line. These marks and the common field
`Frac(S)=Frac(T)=C(s,t)=C(c,u)` are retained throughout. Let the literal
target ring be `R=C[A,B] subset I`, with the exact chart determinant
`J_(c,u)(A,B)=kappa*u` (equivalently `J_(s,t)(P,Q)=kappa`).

**Result.** The usual ring conductor `(R:I)={r in R : rI subset R}` cannot
provide a nonzero saturation element in this scope. It vanishes on every
hypothetical actual Keller chart of this form, and it vanishes explicitly on
the reviewed nonintegral arbitrary-jet control. This is an obstruction to
the ordinary conductor mechanism only. It does not refute a different
target-relative key-form theorem that uses the exact Jacobian to construct a
monic equation, a legal descent, or a whole-degree exclusion.

## Control replay and exact generic degree

For `m>=1`, use the reviewed control notation

```text
k=s^2*t+1=c*u, v(k)=k^2*(k-1), a=-4/27,
S_m(k)=(3*k+1)/4 * sum_(i=0)^(m-1)(v(k)/a)^i,
q_m(k)=(k-1)S_m(k),
A_m=c*(3*k-2), B_m=u^2*q_m(k).
```

Both outputs lie in the exact intersection: in source coordinates they are
`P_m=g*(3*j+1)` and `Q_m=t*S_m(j+1)`, where `g=c=s^3*t+s` and
`j=s^2*t`. Since `t,st` lie in `I`, `s=(st)/t` belongs to `Frac(I)`;
hence `Frac(I)=C(s,t)=C(c,u)`.

On the dense open where `A_m*(3*k-2)` is nonzero,

```text
c=A_m/(3*k-2),       u=k*(3*k-2)/A_m,
```

so `C(c,u)=C(A_m,k)`. The degree of `q_m` is `3m-1`. Put

```text
H_m(k)=k^2*(3*k-2)^2*q_m(k).
```

Then `deg H_m=3m+3` and `B_m=H_m(k)/A_m^2`. Thus
`Frac(R)=C(A_m,B_m)=C(A_m,H_m(k))`. Since `A_m,k` are algebraically
independent, the polynomial map `k -> H_m(k)` has function-field degree
`deg(H_m)`, also after adjoining the independent `A_m`. Therefore

```text
mu=[Frac(I):Frac(R)]=[C(A_m,k):C(A_m,H_m(k))]=3m+3>1.
```

For any inclusion of domains `R subset I` with the same fraction field
extension of degree greater than one, `(R:I)=0`: if nonzero `r in R`
satisfied `rI subset R`, then every `i in I` would equal `(ri)/r` in
`Frac(R)`, forcing `Frac(I)=Frac(R)`. This proves the exact conductor
calculation for every `m`, rather than only a bounded specialization.

The control's nonintegrality also persists: `R subset S=C[s,t]`, while
`u=1/s` lies in `Frac(S)` but not in the normal ring `S`. A monic equation
over `R` would make `u` integral over `S`, contradicting normality.

The family does **not** satisfy the exact W16 determinant. Its full identity
is

```text
J_(s,t)(P_m,Q_m)=1-(m+1)*(v(k)/a)^m,
J_(c,u)(A_m,B_m)=u*[1-(m+1)*(v(c*u)/a)^m].
```

The source determinant is nonconstant, but `v(c*u)` has `u`-order two, so
`J_(c,u)/u = 1 mod u^(2m)`. Increasing `m` matches any fixed finite boundary
jet. The reviewed control also has all target polynomial moments zero. Thus
intersection/conductor data, all moments, and any fixed jet cannot by
themselves imply `u`-integrality. This control does not test a proposed
implication whose indispensable hypothesis is the exact identity
`J_(c,u)=kappa*u`.

## Pair-only versus target-relative conductors

The pair-only chart conductors are

```text
{f in I : f*S subset I}=0,       {f in I : f*T subset I}=0.
```

For nonzero `f in I` of `t`-degree `d`, its leading `t` coefficient `a(s)`
satisfies `deg_s(a)<=3d`. Multiplication by `s^N` for large `N` violates
this upper bound, so `s^N f` cannot lie in `T`; multiplication by
`u^N=s^(-N)` gives a negative `s`-order in the leading coefficient, so
`u^N f` cannot lie in `S`. These conductors know only the pair `S,T` and
vanish before `R` is introduced.

By contrast, `(R:I)` is target-relative. The preceding field-degree
calculation shows it is zero on the arbitrary-jet control too. A proposed
argument that needs a nonzero element of this ordinary conductor therefore
has no such element to use, even though the target ring is fixed literally.
Its vanishing alone is not an integrality or exclusion theorem.

There is also a conditional all-source version for this q=1 chart. For an
actual Keller pair with `R subset I`, nonzero source Jacobian makes `P,Q`
algebraically independent and gives a finite function-field degree `mu`.
If `mu=1`, the Keller morphism `A2_source -> A2_target` is birational and
etale, hence quasi-finite; Zariski's Main Theorem and normality of the target
make it an open immersion. A proper open subset of `A2` cannot be isomorphic
to `A2`: if its complement contains a curve, the inverse of a defining
polynomial is a nonconstant unit; if the complement has codimension two,
Hartogs gives the full polynomial ring of global functions, whose affine
canonical map cannot have the proper open subset as its image. Thus `mu=1`
would make the Keller map an automorphism. But then `R=S`, while
`R subset I subset S` would give `I=S`; this is impossible because
`s=1/u` is not in `T`. Consequently every hypothetical actual Keller chart
in this exact q=1 class has `mu>1`, and its ordinary `(R:I)` also vanishes.
This uses only the standard birational-etale consequence and the marked
chart inclusion; it does not assert that a hypothetical nonautomorphic
Keller pair exists.

## First gap and next falsifiable test

The ordinary conductor route is exhausted at its first needed bridge:
there is no nonzero `r in R` with `rI subset R` from which to build a
conductor saturation. A different key-form proposal still needs a precise
definition of its target-relative coefficient ring, valuation or filtration,
and the theorem connecting the exact determinant to a monic equation for
`u`, a legal descent with a strictly decreasing invariant, or exclusion of a
named whole-degree class. The arbitrary-jet control only rules out versions
that weaken the exact determinant to fixed jets or combine it only with the
intersection, pair-only conductors, and target moments.

The next falsifiable test is to specify one such exact-Jacobian key-form
construction on `R=C[A,B] subset I` and prove its claimed output for every
polynomial pair in the stated degree class. First check the construction's
weakened finite-jet consequences against this `P_m,Q_m` family; if the
construction genuinely requires the full determinant, the family leaves that
remaining implication open. No whole-degree class is excluded here.

## Frozen evidence and non-claims

Frozen base: `c059980ccebd4c56385a883ba0ee5628e7b0a032`. At intake, the lead
result hash was `b3d78b41cce8cf810a75575cb3857fe32dc09d5bc08c8ed377090afbddb3e104`;
the reviewed control audit hash was
`0c56d83ead763f6867f120f25c6076f5dc15274f3178667415deeb87c9982cc7`.
The committed `docs/proof-graph.yaml` at the base has SHA-256
`3d0748508729ffc1e05845a04ba4b74f79949237fb0314cdc135eef09f3c118d`.
The proof-context query during this review saw a newer uncommitted graph
version; it was not used in this calculation. The graph and lead package were
not edited by this review.

Non-claims: the polynomial control is not a Keller pair; the conductor
vanishing is not a proof of nonintegrality in general; no exact-Jacobian
key-form implication, degree descent, whole-degree exclusion, chart-class
coverage, or unrestricted JC2 result is proved here.
