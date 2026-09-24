# Independent Luna Max review: W16 exact-J key-form reduction

24 September 2026. Fresh proof reconstruction against the frozen candidate.
No authoritative graph or plan state was changed.

## Verdict

**PASS, with the exact scope below.** The q=1 chart transfer and the
all-degree leading-form/shear reduction are valid under the stated hypotheses.
The terminal coprime nondividing key-form case remains open; this review does
not promote or exclude it.

## Frozen object and review separation

- Frozen source base: `f234d6a9b68c81b3aea432897b4703a3766816de`.
- Candidate: `research/coord-20260924/queue/w16/exact-jacobian-keyform/result.md`.
- Candidate result SHA-256: `8c0bd9b2ac71daa677ce292d4cc4dab3d34b55d2ff7085b4d0bda58a7f442626`.
- Candidate result-only patch SHA-256: `32aba8da04dfc8070ca66f018aff652e2e01808817ec38c904724773629a6e7f`.
- I checked the candidate result hash and all 11 source-input hashes listed in
  its `freeze.json`; each matches. The cited graph, target, contract, q=1
  algebra pilot and its scoped reviews, and retained-chart adapter are all read
  from the frozen base.
- This review reconstructs the present leading-form/shear claim directly; it
  does not rely on the earlier q=1 review as a substitute for this proof.

## Reviewed scope

The algebraic claim is for `S=C[s,t]`, `T=C[u,c]` embedded into a common
function field by

```text
s=u^(-1),  t=u^3*c-u^2,       equivalently       u=s^(-1), c=s^3*t+s.
```

This is the selected q=1, e=2, n=3, beta(w)=w chart. The two substitutions
are inverse field-coordinate changes, so `Frac(S)=Frac(T)=C(s,t)=C(u,c)`;
the overlap is `D(s)=D(u)`. The actual retained-chart morphism and its
normalizer admission are separate geometric hypotheses. For an admitted
actual chart, regularity of the source outputs on the partial normalization
and the whole-chart morphism give chart polynomials. Algebraically, source
polynomiality of both outputs is exactly membership in `I=S intersect T`.
Nothing here transfers the same-field argument to q>1.

The intersection used in the packet is indeed

```text
I = C[t, st, s^2*t, c].
```

Each generator is in both rings: in chart coordinates these are respectively
`u^3*c-u^2`, `u^2*c-u`, `u*c-1`, and `c`. Conversely write an element of
`T` uniquely as `F=sum_(j=0)^D p_j(u)c^j`. After substitution its top
`t`-coefficient is `s^(3D)*p_D(1/s)`, nonzero, so its source `t`-degree is
`D`; if it also lies in `S`, that coefficient is a polynomial of degree at
most `3D`. For every `0<=r<=3D`, write `r=3k+delta`, `delta in {0,1,2}`.
If `k<D`, the element `(s^delta*t)c^k t^(D-k-1)` of the displayed ring has
degree `D` and top coefficient `s^r`; if `k=D`, then `r=3D` and `c^D` has
top coefficient `s^(3D)`. Subtracting combinations of these elements removes
the whole top coefficient and lowers degree. At degree zero the intersection
is `C[s] intersect C[s^(-1)]=C`. This proves the reverse inclusion.

For the Jacobian, in the stated order `(c,u)`,

```text
J_(c,u)(s,t) = det [[0,-u^(-2)],[u^3,3u^2*c-2u]] = u.
```

Thus for source polynomials `P,Q`, the chain rule on the dense overlap gives
`J_(c,u)(P o theta,Q o theta)=u*(J_(s,t)(P,Q) o theta)`. Injectivity of the
field substitution makes `J_(c,u)(A,B)=kappa*u` equivalent to the full source
identity `J_(s,t)(P,Q)=kappa`; it is not merely a boundary-jet statement.
The sign is consistent with the adapter's reversed order
`J_(u,c)=-kappa*u`.

## Leading-coefficient factorization

Since `I intersect C[s]=C`, a member of `I` with `t`-degree zero is constant.
A pair with nonzero Jacobian therefore has positive degrees `p,q`. Write
`P=a(s)t^p+...`, `Q=b(s)t^q+...`, with `a,b` nonzero. The coefficient of
`t^(p+q-1)` in `J_(s,t)(P,Q)` is exactly `q*a'*b-p*a*b'`; lower terms cannot
contribute at this degree. Since `p+q-1>=1` and the Jacobian is constant, it
vanishes. Hence `(a^q/b^p)'=0` in characteristic zero and
`a^q=lambda*b^p` for `lambda in C*`.

Put `d=gcd(p,q)`, `p=d*h`, `q=d*k`, with `gcd(h,k)=1`. For each irreducible
factor in `C[s]`, the valuation equation `k*v(a)=h*v(b)` forces its
multiplicities in `a,b` to be `h*m,k*m`. Thus `a=alpha*r^h` and
`b=beta*r^k` for one nonzero `r in C[s]` and constants `alpha,beta in C*`.
The top-coefficient bounds `deg_s(a)<=3p`, `deg_s(b)<=3q` give
`deg_s(r)<=3d` (also when `r` is constant).

## Legal shears and termination

If `h=1` (so `p=d` divides `q=dk`), the leading terms cancel under

```text
Q <- Q - (beta/alpha^k)*P^k.
```
This is a target triangular automorphism with inverse obtained by adding the
same polynomial. It keeps `C[P,Q]` unchanged and keeps both outputs in the
subring `I`, which is closed under polynomial operations. Its determinant
relative to target coordinates is one, and directly
`J(P,Q-lambda*P^k)=J(P,Q)` because `J(P,P)=0`. The new `t`-degree of `Q` is
strictly smaller. It cannot be zero (or the new polynomial be constant), since
that would force the unchanged Jacobian to vanish.

If `k=1` (so `q=d` divides `p=dh`), use

```text
P <- P - (alpha/beta^h)*Q^h.
```
The same checks apply: the top coefficient cancels, `I` and `C[P,Q]` are
preserved, and `J(P-lambda*Q^h,Q)=J(P,Q)`. When `h=k=1`, either formula is
the corresponding linear shear. These operations leave the actual target
subring and hence its normalization unchanged. Each step strictly lowers
`p+q`; both degrees stay positive. Reapplying the coefficient argument
therefore terminates after finitely many steps.

At termination neither degree divides the other. Consequently `h,k>=2` and
are coprime, and the leading forms are exactly

```text
in_t(P)=alpha*(r(s)*t^d)^h,   in_t(Q)=beta*(r(s)*t^d)^k,
 deg_s(r)<=3d.
```

No shear is asserted at this residual pair.

## First bad bridge and surviving suffix

**First bad bridge: none in the reviewed scope.** The proof ends at the
coprime nondividing key form and does not claim that this form is impossible,
that another legal shear exists there, or that `u` is integral over the literal
`C[A,B]`. The exact coefficient/shear suffix is valid conditional on an
actual source pair in `I` with constant Jacobian; actual-normalizer admission
is needed only to interpret such a pair as the selected retained chart.

For any such source pair, `R=C[P,Q] subset S` and `u=1/s` belongs to `Frac(S)` but not to `S`. If
`u` were integral over `R`, the same monic polynomial would show it integral
over `S`; normality of `S=C[s,t]` would force `u in S`, contradiction. In the
q=1 common field this is also the literal chart statement for `C[A,B]`.
This correctly blocks a monic-integrality conclusion for an admitted source;
it does not rule out a source pair unless such integrality is first derived.

The chart-only control is scoped correctly: `A=c`, `B=u^2/2` gives
`J_(c,u)=u` and `u^2-2B=0`, while its source pullback is
`(c,1/(2s^2))`; the second component is not in `S`, hence the pair is outside
`I` and is not an admitted source Keller pair. It only falsifies transfer
that omits source polynomiality.

## Required audit fields

- **Replacement argument:** none needed; no repair was required.
- **Conditional suffix that survives:** the all-degree factorization, every
  divisible-degree shear, strict termination, and the stated residual leading
  form, conditional on `P,Q in I` and exact source Jacobian `kappa`.
- **Unnecessary dependencies:** actual normalizer geometry is not used by the
  algebraic lemma; it is needed only for the actual-chart interpretation.
- **Non-claims:** no terminal-key-form exclusion or construction; no monic
  integrality/descent; no actual chart or Keller counterexample; no q>1
  transfer; no degree-coverage or unrestricted JC2 conclusion.
- **Reopening condition:** prove an exclusion or construct a source-polynomial
  example in the coprime nondividing key-form class using all exact
  coefficients and `I` membership. Any claim about actual chart existence
  also needs its separate normalizer admission.
