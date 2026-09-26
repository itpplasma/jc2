# Exact eliminant-tail obstruction to integrality

25 September 2026. Scoped no-go in the selected carrier
`S=C[s,t]`, `I=C[t,st,s^2*t,s^3*t+s]`. The argument uses the complete
primitive eliminant, hence its entire coefficient tail; it does not use a
finite prefix, a jet control, or a finite-module assumption.

## Scope and statement

Let `P,Q in I` satisfy the exact source equation
`J_(s,t)(P,Q)=kappa` with `kappa in C*`, and put `R=C[P,Q]` and
`u=1/s`. Actual chart admission is not assumed. The complete primitive image
equation supplies an irreducible reciprocal annihilator of `u` over `R`
whose leading coefficient is a nonunit. In fact, **no monic polynomial in
`R[U]` can annihilate `u`**.

Consequently, no valid degree or valuation estimate on this same pair's
eliminant tail can force `u` to be integral over `R`. A successful use of the
full exact-J and literal-membership system must instead prove that no such
pair exists (or derive some different exclusion); integrality of a
hypothetical pair is incompatible with the source ring.

## Proof

The nonzero Jacobian implies that `P,Q` are algebraically independent over
`C`. Consider

```text
psi: C[s,X,Y] -> C[s,t],  s |-> s, X |-> P, Y |-> Q.
```

Its image has transcendence degree two, so its kernel is a height-one prime
in the UFD `C[s,X,Y]`. Let its irreducible generator be

```text
Phi(s,X,Y) = sum_(i=0)^n d_i(X,Y) s^i,
```

chosen primitive as a polynomial in `s`; here `d_0,d_n` are nonzero. It
cannot be the polynomial `s`, since `s` is not in the kernel. The retained
line map `gamma(t)=(P(0,t),Q(0,t))` is nonconstant: the constant-J row is
`det((P_s(0,t),Q_s(0,t)), gamma'(t))=kappa`, which would vanish if
`gamma'=0`. Specializing `Phi(s,P,Q)=0` at `s=0` gives
`d_0(gamma(t))=0`. Thus `d_0` is a nonzero nonconstant polynomial in
`C[X,Y]`. Since `P,Q` are algebraically independent, the embedding
`C[X,Y] ~= R` preserves nonconstant polynomials, so `d_0(P,Q)` is a nonunit
of `R`.

Set `K=Frac(R)` and form the full reciprocal polynomial

```text
E(U,X,Y) = U^n Phi(U^(-1),X,Y)
         = sum_(i=0)^n d_i(X,Y) U^(n-i).
```

After substituting `X=P,Y=Q`, this lies in `R[U]` and annihilates
`u=1/s`. The polynomial `Phi` remains irreducible over `K[s]` by Gauss's
lemma and algebraic independence of `P,Q`; reciprocation shows that
`E(U,P,Q)` is the minimal polynomial of `u` over `K`. The coefficients
`d_i(P,Q)` have unit content in `R`, because the map
`C[X,Y] -> R` is an isomorphism and the `d_i` have no common nonunit factor.
Thus `E(U,P,Q)` is primitive in `R[U]`.

Suppose a monic `M(U) in R[U]` annihilated `u`. Minimality gives
`E | M` in `K[U]`; primitivity and Gauss's lemma give `E | M` in `R[U]`.
Comparing leading coefficients would then make `d_0(P,Q)` divide `1` in
`R`, contrary to its nonunit property. Hence `u` is not integral over `R`.

This is an all-tail statement: it uses the actual irreducible annihilator,
not a truncation of its `d_i`. It is independent of the extra literal-`I`
membership rows once `P,Q in I` is known. Those rows and the exact Jacobian
can therefore only help by excluding every same-pair solution; they cannot
make the requested integrality conclusion true for a solution that exists.

## Scope boundary and next sublemma

This does **not** exclude a pair satisfying the exact Jacobian and every
membership row. Such a pair would be a nonautomorphic plane Keller pair, so
its nonexistence is a genuine remaining theorem-sized problem. The next
meaningful lemma is therefore a same-pair inconsistency result for the full
strict-degree coefficient system, coupling `J_(s,t)=kappa` with all
literal-`I` rows. A degree bound whose stated consequence is integrality
cannot be the target; any useful bound must contradict an exact row or force
an impossible key form.

Source valuations remain separate from chart-cover fields: in `S`,
`ord_(s=0)(u)=-1` while every element of `R subset S` has nonnegative
valuation, independently confirming the impossibility of a monic relation.
No inference about `K_cover`, actual chart admission, or a universal chart
transfer is made here.

## Provenance

- Base commit: `770d870f66b58c6869f3ddec12554760425113af`.
- Scope input: the reviewed selected `q_chart=1,n=3,beta=s` carrier and
  exact-J hypotheses recorded in
  `research/jobs/W16/all-row-algebra/resultant-integrality/result.md`.
- This result is a scoped continuation/no-go, not a promotion or graph update.
