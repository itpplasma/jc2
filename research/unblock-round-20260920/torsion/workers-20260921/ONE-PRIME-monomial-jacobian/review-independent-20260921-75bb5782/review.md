# Independent proof audit: one-prime chart equivalence

Date: 2026-09-21
Reviewer: fresh independent reconstruction
Frozen repository base: `75bb57826125a4f2f0a4ff333660d36b38668f21`
Node: `A_20260921_ONE_PRIME_CHART_EQUIVALENCE`

## VERDICT

**REPAIR.** The algebraic chart equivalence (Lemma 1 and Corollary 1) is
correct. The local order-(e) deck-map statement is correct on the stated
immersion open, but its global extension/algebraicity is not proved and remains
an explicit non-claim. Corollary 2 is correct in its forward direction and in
the explicitly stated non-contracted reverse direction, but its geometric
summary needs an exact scope repair: the reverse is not a full equivalence
until contracted charts are excluded, and the quoted “every pole order”
divisibility sentence is stronger than the cited BGV theorem as recorded.

No member of the chart class is excluded. No JC2 consequence is promoted.

## REVIEWED SCOPE

I audited the W16 target, Lemma 1, Corollaries 1--2, the finite chart model,
the local jet/deck discussion, map directions, mutation/non-claims, and the
exact W14/BGV premises they invoke. The input is the tracked W16 packet at
the frozen base above; no authoritative file was edited.

The mathematical field is `C`, with

\[
 n=q+e,\qquad
 \theta(c,u)=(x,y)=\bigl(u^{-q},u^n(c-\beta(1/u))\bigr),
\]

and

\[
 O=\{g\in\mathbb C[x,y]:g\circ\theta\in\mathbb C[c,u]\}.
\]

The admissible geometric normal-form hypotheses are treated as W14/BGV
author-level inputs, not independently promoted by this review.

## FROZEN INPUTS AND HASHES

The following are the exact worktree files at review start. The three unrelated
pre-existing worktree changes were preserved (`scripts/README.md`,
`scripts/gate.py`, and `research/r24-common-prefix/global-prefix-verification.json`).

| file | git blob | SHA-256 |
|---|---|---|
| W16 `01-target-and-bridge.md` | `4a97c718bbbafdb2de5e5c334a62e5ea299b7344` | `6d61ab9435a2a777c1848f8119604ac9dd1c7af4c85e6d291e2da8c6cc0ff36e` |
| W16 `02-result.md` | `12fc5597268885cc9070730fbdb919d8e7b84d46` | `5b46a99a79e89d3dc3941f22769d033196c915a2985114505dc57b5778671361` |
| W16 `README.md` | `0b0c95c9fa7021237bf266144cde98389243d592` | `f3129c4cb674c614cbaea72ce0e17100ea002d99d0b1480b4951d0f667d83b86` |
| W16 `chart_ring.py` | `08cbc69db8d95fed34b4f8ab67716f3196d6cb4c` | `91e49e22e854cbc34c0b957ab1420d12f617f22ea6c28b0b34fc451848d63939` |
| W16 `controls.py` | `c6c2e5b8ad1fb4e978cdd9d0cfafd349f95caee3` | `feb16700cec6eaf1e8ed565152de92cb63bfa0501eee52516eec98419087445a` |
| W16 `kummer_jet.py` | `ab6c3e5644a71c84965b1da0803215182a52d9b6` | `24603f6eeb3e9b5d6f5cd965520b04036c2e7f59eb0d1e2136f5553927cf54e4` |
| W16 `receipt.txt` | `f82fde3d893b43d123a55254e508d03079ce1aa3` | `312e14b73c39ce4149bcf967fd833e2acdf1f29ac5939f790605814ebcce1c3d` |
| W14 `R1-embedding-E-in-Y/01-target-and-bridge.md` | `fd03beb4a57ad0140c2aa04e72a447d98ff3c16d` | `485881875e474216446b83571dd052635a3adc67741eba5bb4470fffdfc1f718` |
| W14 `R1-embedding-E-in-Y/02-result.md` | `573706a21bfc5f6e89ec652bebf0b94db2ff3a23` | `20d9249730f411112a5afefe917acf1edb8ee282520618ef781d75acbdf5250f` |
| W14 `R1-embedding-E-in-Y/README.md` | `56e779f978a7f978f7da17c87ae39ded4224ae2d` | `5d22787f376098895618493a0019a22110386d8d68e80da9e1030fde838b3e26` |
| BGV dossier | `acc3674bdce721b40bf807d64652a43c1327c39b` | `6954c6b43b303a01b1474be8aec7cd4fb5cd2baec5675601f241c26bc58d49ca` |

The dossier records the primary BGV PDF SHA-256 as
`814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`, but
that PDF is not present in this checkout. I therefore use the dossier's exact
page/statement transcription as a cited dependency and do not promote any new
BGV literature status here.

## 1. LEMMA 1: INDEPENDENT RECONSTRUCTION

### 1.1 The substitution is injective and defines a proper ring

The map

\[
 \iota_\theta:\mathbb C[x,y]\longrightarrow
 \mathbb C[c,u,u^{-1}],
 \quad x\mapsto u^{-q},\quad
 y\mapsto u^n(c-\beta(1/u))
\]

is injective. To see this without any branch choice, write a nonzero
`g(x,y)` as \(\sum_{j=0}^r g_j(x)y^j\) with \(g_r\ne0\). The coefficient of
the highest power \(c^r\) in `g o theta` is

\[
 g_r(u^{-q})u^{nr},
\]

which is a nonzero Laurent polynomial. Hence `g o theta` cannot vanish.
Consequently `O` is a subring. Since

\[
 x\circ\theta=u^{-q}\notin\mathbb C[c,u],
\]

`x` is not in `O`, so `O` is a proper subring of `C[x,y]`.

This proves the packet's part (a), including the degenerate values of beta,
the trivial torsor, and values of `n-q` outside the geometric sector.

### 1.2 Polynomiality forces non-automorphy

If `F=(P,Q)` is polynomial and `F o theta=Pi` with `Pi` polynomial in
`C[c,u]^2`, then `P,Q` lie in `O`. Since `O` is a subring,
`C[P,Q]` is contained in `O`. If `F` were an automorphism, then
`C[P,Q]=C[x,y]`, forcing `x in O`, a contradiction. Thus every such `F` is
non-automorphic. This is a direct ring argument; no degree estimate or finite
search is involved.

### 1.3 Jacobian transport and the mu conclusion

With the order `(c,u)`,

\[
 x_c=0,\quad x_u=-q u^{-q-1},\quad y_c=u^n,
\]

so

\[
 \operatorname{Jac}_{c,u}(x\circ\theta,y\circ\theta)
 =q u^{n-q-1}.
\]

The chain rule in the Laurent polynomial ring gives

\[
 \operatorname{Jac}_{c,u}(\Pi)
 =q u^{n-q-1}\, (\operatorname{Jac}_{x,y}F)\circ\theta.
\]

If `Jac(Pi)=lambda u^(n-q-1)`, injectivity of `iota_theta` gives
`Jac(F)=lambda/q`, a nonzero constant. Thus `F` is a Keller map. A nonzero
constant Jacobian makes the induced function-field extension finite, and the
quoted BGV Lemma 6.2(4) says a birational Keller endomorphism is an
automorphism. Since the previous paragraph proves that `F` is not an
automorphism, its field degree is strictly greater than one. This proves the
claimed redundancy of the `mu>1` clause.

### 1.4 The converse and the exact class

Conversely, if `F=(P,Q)` is a Keller pair with `P,Q in O`, then
`Pi=(P o theta,Q o theta)` lies in `C[c,u]^2`; the same Jacobian identity gives
`Jac(Pi)=q Jac(F) u^(n-q-1)`, and the field identity recovers `F` as
`Pi o theta^{-1}`. Therefore, for fixed admissible `(q,n,beta)`,

\[
 \{\text{admissible chart members}\}
 \longleftrightarrow
 K(q,n,\beta)=\{(P,Q)\text{ Keller}:P,Q\in O\}.
\]

In particular, `K=empty` is exactly the original target on this chart class,
not a weaker consequence of the monomial Jacobian. This part of the packet
passes independently.

### 1.5 Terminology repair

The proof says that `theta` is a “polynomial map”. It is not: its first
coordinate is `u^(-q)`, and it is a rational/Laurent chart map, regular only on
the appropriate punctured chart. The injective substitution and all chain-rule
identities remain valid in `C[c,u,u^(-1)]`; replacing “polynomial map” by
“rational chart map” is the exact repair.

## 2. DIRECTIONS OF MAPS AND ROOTS

The directions are consistent when written in the function fields:

* `theta` maps the chart field into the source field's Laurent/Kummer
  extension; on `u != 0` it is the q-sheeted local cover to the source open.
* `F` maps the source `X=A^2_(x,y)` to the target `T=A^2_(P,Q)`.
* `Pi=F o theta` maps chart coordinates `(c,u)` to the target.
* `F=Pi o theta^(-1)` means equality in the induced fields, not a globally
  single-valued inverse map on all of `A^2_(x,y)`.

The formal inverse expressions

\[
 u=x^{-1/q},\qquad c=yx^{n/q}+\beta(x^{1/q})
\]

live in the chosen Kummer field. They must not be read as a branch-independent
analytic formula on the source. Condition (R) is correctly interpreted as the
statement that these expressions descend to the polynomial pair `F`, or,
equivalently, that `F o theta` is the displayed polynomial `Pi`. The ring
proof above makes this branch-free.

The one place where the packet's wording can mislead is its use of “theta is a
polynomial map”; the map directions themselves are otherwise correct.

## 3. COROLLARY 2: QUANTIFIERS AND GEOMETRIC SCOPE

Let `F` be a Keller non-automorphism, `Y_F` its finite normalization, and
`M_j` a missing prime. BGV Corollary 11.4(2), as transcribed in the dossier,
makes `S_j=X union M_j` affine and gives at most one singular point on `M_j`.
If `S_j` is smooth, the W14 normal-form adapter (A.1--A.3) is intended to
produce an admissible chart `(q_j,q_j+e_j,beta_j)` and to make `P,Q` regular
on that chart. The forward implication is then valid, conditionally on that
adapter:

\[
 \text{all chart targets empty}
 \Longrightarrow
 \text{every actual smooth }S_j\text{ is impossible}.
\]

The contrapositive is simply “a smooth `S_j` supplies a member of `K`”. It does
not use the finite search.

### 3.1 The reverse only has the stated non-contracted scope

Suppose `Pi` is a chart member and `Pi(c,0)` is nonconstant. Its divisorial
valuation `v_u` has residue transcendence generated by `c`. Since `P,Q` are
regular for this valuation, it has a center on `Y_F`. The nonconstant residue
of `(P,Q)` prevents this center from being a closed point (a closed point of a
finite type complex surface has algebraic residue field), so the center is the
generic point of a missing divisor `M_j`. The open `X union M_j` has precisely
the valuation ring intersection defining `O`, hence is the chart surface
`Y(q,n,beta)`.

Therefore the assumption that every such `X union M_j` is singular excludes
all **non-contracted** chart members. This is the exact reverse statement
already recorded in the packet.

It does not exclude `Pi(c,0)=constant`: in that case the valuation can be
centered at a closed point of `Y_F`, and no missing-prime singularity hypothesis
applies. Thus the following is the repaired quantifier statement:

\[
\begin{aligned}
 K(q,n,\beta)=\varnothing\text{ for all admissible data}
 &\Rightarrow S_j\text{ is singular for every actual }F,M_j,\\
 (\forall F,M_j\; S_j\text{ singular})
 &\Rightarrow K(q,n,\beta)=\varnothing
 \text{ for every non-contracted chart candidate.}
\end{aligned}
\]

The second line becomes a full reverse only after an independent contracted-case
exclusion (or a proof that every admissible chart candidate has nonconstant
`Pi(c,0)`). The packet's explicit contracted-case caveat is correct; an
unqualified “equivalent” headline would be too strong.

### 3.2 The quotient-point “i.e.” needs weakening

BGV Theorem 11.2(6),(7), together with Corollary 11.4(2), supports the
following conditional statement in characteristic zero: if `S_j` is singular,
then it has exactly one singular point on `M_j`, and that point is a cyclic
quotient singularity for the cyclic cover attached to the selected
`A^1`-fibration; its order divides the selected pole multiplicity
`q=-v_{M_j}(x')`. The dossier labels the pole-order identification and the
non-immersion location as derived adapters, not verbatim BGV statements.

The sentence “dividing every pole order `-v_{M_j}(x')` of a polynomial
coordinate `x'` with a pole along `M_j`” is stronger than the quoted theorem as
written. The theorem supplies a selected fibration and its `q`; it does not,
without an additional argument, say that every coordinate with a pole induces
the same admissible fibration. The exact repair is one of:

1. restrict “every pole order” to coordinates whose extension is proved to be
   the selected `A^1`-fibration; or
2. add a lemma showing that each such polynomial coordinate extends to an
   `A^1`-fibration to which Theorem 11.2(7) applies.

The non-immersion conclusion similarly remains conditional on the separately
reviewed Criterion 10.7 adapter. Neither issue affects Lemma 1 or the
non-contracted center argument.

## 4. LOCAL JET AND DECK-MAP STATEMENT

On the open set where `Pi_0'(c)` is nonzero and the leading factor
`g(c,0)` is nonzero, choose target coordinates `(U,V)` with the boundary image
`u=0` given by `V=0` and `U(Pi(c,0))=c`. Writing

\[
 V\circ Pi=u^k h(c,u),\qquad h(c,0)\ne0,
\]

the Jacobian order is `k-1`, so the hypothesis
`Jac(Pi)=u^(e-1)g` forces `k=e`. After the local coordinate
`u'=u h^(1/e)`, the map is locally `(c',u') -> (c',u'^e)` followed by a
target coordinate change. Thus the local map

\[
 (c',u')\longmapsto(c',\zeta u')
\]

is an analytic order-`e` deck transformation, fixes the boundary pointwise,
and descends to the original `(c,u)` coordinates. Fixing the normal derivative
`\zeta` makes the local transformation unique, so the local transformations
agree on overlaps of the immersion open. This validates Lemma 3's local
statement and the packet's warning that its `gamma_k` are only a necessary
reparametrisation condition.

The recursion also correctly yields rational `gamma_k`: on the dense locus
where one component of `Pi_0'` is nonzero, divide by that component; the local
identity shows the resulting rational function is regular wherever the vector
`Pi_0'` is nonzero, so its only possible poles are common zeros of the two
components.

What is **not** established is the next global step. Extending this analytic
deck map across the finitely many non-immersion parameters, proving it is
algebraic, and applying a finite-order plane-automorphism linearisation theorem
are separate inputs. The displayed equivalence

\[
 Pi=\Psi(\mu c+h(u),u^e)
 \quad\Longleftrightarrow\quad
 \text{the local deck map extends polynomially}
\]

is therefore conditional as written: the reverse direction is direct, while
the forward direction needs the claimed divisor-preserving polynomial
linearisation and invariant-ring argument. The packet labels that theorem as
not registered and does not consume the equivalence to claim a contradiction;
that non-use is correct. The local deck map is not a global producer.

For completeness, the invariant special case is internally consistent. If
`Pi=Phi(c,u^e)`, then

\[
 Jac(Pi)=e u^{e-1}Jac(Phi),\qquad
 [\mathbb C(c,u):\mathbb C(Pi)] =q\mu,
\]

so

\[
 [\mathbb C(c,v):\mathbb C(Phi)]=q\mu/e.
\]

If `Phi` were an automorphism, `Phi^{-1} o F` would be polynomial but would
have second component `u^e=x^{-e/q}`, impossible in `C[x,y]`. Thus the packet
correctly obtains another Keller non-automorphism, not a contradiction.

## 5. W14/BGV DEPENDENCY AUDIT

* BGV Lemma 6.2(4), as quoted in the frozen dossier, is exactly the input
  needed for “birational Keller implies automorphism”; together with constant
  nonzero Jacobian it supports `mu>1`. This is the only external fact needed
  for Lemma 1 beyond elementary algebra.
* BGV Lemma 11.1 supplies extension of source projections and constancy on the
  missing boundary. Theorem 11.2(1),(5) supplies the sphere-like `A^1` boundary
  and an `A^1`-fibration; Corollary 11.4(2) supplies the affine one-boundary
  open and the at-most-one-singular-point statement. Theorem 11.2(6),(7)
  supplies the at-most-one/single cyclic quotient conclusion only after the
  smooth/singular hypotheses and selected fibration are fixed.
* W14 A.1--A.3, including `n=q+e`, the beta normal form, and the regularity
  adapter, remain author-level. The old W14 assertion that the global
  `mu_q`-cover is connected etale/free for `q>1` is false; W16 correctly
  records the correction that the cover is branched along the retained line
  (and possibly at a quotient point). The elementary Lemma 1 uses only the
  Laurent substitution and direct local Jacobian, so it does not use that false
  global-etale assertion. Corollary 2 still depends on a repaired local W14
  normal-form adapter and therefore remains conditional.
* The BGV dossier itself records several adapters as DERIVED and literature
  status as unregistered. This review does not promote those adapters or the
  W14 normal form.

## 6. COMPUTATIONAL EVIDENCE

I independently replayed the bounded exact checks:

* `chart_ring.py`: the four displayed Jacobians are
  `q*u^(n-q-1)` for the tested `(q,n)`;
* `controls.py`: all controls pass, including the transport identity and the
  non-regularity of `x`; the W14 `F_e` controls retain their interior Jacobian
  factors;
* `kummer_jet.py`: the stated positive examples satisfy the jet recursion and
  the lower-order mutation fails at the predicted order.

The receipt's modular Groebner runs, empty rows, and timeouts were not used as
proof of `K=empty`. They are calibration/falsification evidence only. In
particular, no finite search supplies the missing contracted-case, global deck,
W14, or JC2 implication.

I also ran the clean-room oracle
`independent_oracle.py` (SHA-256
`be89a68a8dcdedb76fc996ea1adb558184561101718deca8ac26e3d129bfbac3`, git
object `5735e1c79272eb7453def8f2a9c9fb6119b2aee5`). It imports no W16 module
and independently returned `PASS` for the Laurent Jacobian transport, the
order-two local deck invariance/order check, and the contracting mutation's
negative-power obstruction.

Commands run in this review were:

```text
python3 .../chart_ring.py
python3 .../controls.py
python3 .../kummer_jet.py
python3 .../review-independent-20260921-75bb5782/independent_oracle.py
python3 -m py_compile .../independent_oracle.py
git diff --check -- .../review-independent-20260921-75bb5782
```

All completed successfully. The finite Groebner grids were not rerun because
their role is only calibration and their frozen receipt already records the
timeouts and mutation controls.

## FIRST BAD BRIDGE

The first scope-invalid bridge is the unqualified geometric equivalence that
would read “every `X union M_j` is singular iff the entire chart target is
empty.” The forward implication and non-contracted reverse survive; the
contracted chart case is a real missing quantifier. A secondary overstatement is
the “every pole order” expansion of the BGV quotient constraint.

## REPLACEMENT ARGUMENT

Use the two-line repaired statement in Section 3.1 above, and replace “every
pole order” by “the selected fibration pole order” unless the additional
coordinate-to-fibration lemma is supplied. Replace “theta is a polynomial map”
by “theta is a rational/Laurent chart map.” No change is needed to Lemma 1,
Corollary 1, or the local deck-map non-claim.

## CONDITIONAL SUFFIX THAT SURVIVES

The following remain valid conditional inputs:

1. `K(q,n,beta)=empty` is exactly the chart target and is JC2-hard on that
   class.
2. A proof of universal smooth-prime exclusion would remove all non-contracted
   chart members; a separate contracted-case argument is still required for a
   full target closure.
3. The local order-`e` deck map and jet congruence identify the precise next
   bridge, but do not imply global invariance or polynomial factorisation.
4. The finite searches remain calibration evidence only.

## UNNECESSARY DEPENDENCIES

The proof of Lemma 1 does not need the W14 torsor/gcd geometry, the two-chart
global cover, the finite searches, Lemma 3, or the deck-map discussion. It needs
only the Laurent substitution, the chart regularity definition, the direct
Jacobian calculation, and the birational-Keller implication. The W14/BGV
normal-form material is needed only for Corollary 2's geometric interpretation.

## NON-CLAIMS

This review does not establish `K(q,n,beta)=empty` for any unrestricted
admissible data, trace regularity, global deck-map algebraicity, factorisation
through `(c,u^e)`, singularity of every actual `X union M_j`, a source-global
producer, or JC2. It also does not independently certify the BGV primary PDF or
the W14 normal-form adapter.

## REOPENING CONDITION

Reopen the geometric reverse only with either (a) a proof excluding contracted
`Pi(c,0)=constant` candidates, or (b) a source theorem covering valuations
centered at codimension-two points, plus a precise coordinate-to-fibration
argument if the stronger pole-order divisibility is desired. Reopen the deck
route only after extension across non-immersion parameters and algebraicity of
the global deck transformation are proved in the same chart/frame.
