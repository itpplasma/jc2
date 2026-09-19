# Independent Luna audit: polar Euler identity and shared-band budget

20 September 2026. Fresh review at `jc2/main@4616b2bd` of
`R30_POLAR_BRANCH_EULER_IDENTITY` and `R30_SHARED_BAND_ZERO_BUDGET`.
This audit does not edit `PLAN.md`, `docs/proof-graph.yaml`, or the frozen
registry. It reviews the two author-level nodes at their stated local scope;
it does not promote either node.

## Frozen inputs and replay

Input commit:

```text
4616b2bd0ed5840670e9a8a2b3bb51aa6cc52166
```

Input hashes:

```text
00-general-polar-rules-and-falsification-programme.md
  33255d3f1bbe27dfc29535577b6f05db5e61dc2ea621af17bea079817e1f574b
check_general_polar_rules.py
  2959ac48d78d26ed10ba488da1961db96b1d83eaa7d3d1627d2528db7a7eee59
review_20260919_sonnet_polar-branch-euler-identity.py
  a6278119f114e08b89351564cf9fe211a6230c32c4a103503c5e90252ae07c01
review_20260919_sonnet_shared-band-zero-budget.py
  40bdab497fc6b75aa2f681ce345e702af511dcb6215e1632f3d991f3cd1585e4
```

Replayed commands:

```text
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_general_polar_rules.py
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/review_20260919_sonnet_polar-branch-euler-identity.py
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/review_20260919_sonnet_shared-band-zero-budget.py
```

All three passed. The independent Euler replay checked 16 exact ramified
branches and six fresh unramified branches. The shared-band replay checked ten
multi-root instances and found `2H+D<=deg(B)` in all ten. Its explicit
excluded-stratum control reported (I=6) for

```text
A=v^4, B=v^2(v-3), C=2+3v, M=3.
```

## Verdict

**PASS WITH SCOPE** for both nodes.

No invalid division, sign error, resonance error, or quantifier reversal was
found. The local statements are correct under their displayed hypotheses.
This is not a global polar-budget theorem and does not close a JC2 sector.

## 1. Branch Euler identity

With (s=1/x), (M=\deg_x P),

\[
\Psi(s,v)=s^M P(1/s,v),\qquad F=\Psi_v,
\qquad G=M\Psi-s\Psi_s.
\]

Direct differentiation gives

\[
P_y=s^{-M}F,\qquad P_x=s^{1-M}G.
\]

Let a normalized branch of (F=0), not contained in (s=0), have

\[
s=\tau^n,\qquad v=v(\tau),\qquad n\ge1,
\]

and put \(\phi(\tau)=\Psi(\tau^n,v(\tau))\). Because \(\Psi_v=0\) on
the branch,

\[
\phi'(\tau)=n\tau^{n-1}\Psi_s(\tau^n,v(\tau)),
\]

so

\[
G|_\gamma=M\phi-\frac{\tau}{n}\phi'.
\]

If \(\phi=\sum_k c_k\tau^k\), the coefficient of \(\tau^k\) is

\[
\left(M-\frac{k}{n}\right)c_k.
\]

Thus the unique Euler-resonant exponent is \(k=Mn\), and its coefficient
vanishes identically. The division by \(n\) is legal because a genuine
normalized branch not contained in \(s=0\) has positive ramification index.

For a finite local intersection, normalization gives

\[
I(F,G)_p=\sum_{\gamma\ni p}
\operatorname{mult}_\gamma(F)\,
\operatorname{ord}_\tau(G|_\gamma),
\]

provided \(G\) does not vanish identically on a branch. This is standard
branch-normalization accounting; it counts every branch once only after the
normalization branches and their multiplicities are complete. A common polar
component gives infinite intersection and is outside this finite formula.

The exact fourfold controls require both charts and replay

\[
7=4+3,\qquad 9=4+5.
\]

A single weighted chart must therefore not be promoted to branch-complete
accounting without its companion chart.

### Euler-node scope boundary

The identity is proved for an existing normalized branch. This node does not
prove existence or completeness of all Puiseux branches for an arbitrary
source, does not show that selected and companion charts cover every
projective branch, and does not prove a fourfold bound. Any global use must
separately verify finite intersection, no common component, chart completeness,
and all branch multiplicities.

## 2. Shared first-band zero budget

At a root \(a\) of \(A\), translate \(v\mapsto v+a\) and write locally

\[
\Psi=A(v)+sB(v)+s^2C(s,v),\qquad
A(v)=\alpha v^h+O(v^{h+1}),\quad \alpha\ne0,
\]

with \(M\ge2\). Then

\[
F=A'(v)+sB'(v)+O(s^2),
\qquad
G=MA(v)+(M-1)sB(v)+O(s^2).
\]

### (B(a)\ne0), (h\ge2)

Here \(G_s(0,0)=(M-1)B(a)\ne0\), so \(G=0\) is a smooth graph with
\(s=O(v^h)\). Restricting \(F\) to that graph gives leading term
\(h\alpha v^{h-1}\), hence \(I_a=h-1\).

### (B(a)=0), (B'(a)\ne0), (h\ge3)

Here \(F_s(0,0)=B'(a)\ne0\), so \(F=0\) is a smooth graph with

\[
s=-\frac{h\alpha}{B'(a)}v^{h-1}+O(v^h).
\]

Substitution into \(G\) gives coefficient

\[
\alpha\bigl[M-h(M-1)\bigr]v^h.
\]

For integers \(M\ge2\), \(h\ge3\), the bracket is nonzero (negative), and
the \(s^2C\) terms begin at order at least \(2h-2>h\). Hence \(I_a=h\).

Consequently, for a nonzero \(B\), a multiplicity-\(h\ge3\) root with
\(I_a>h\) must satisfy \(\operatorname{ord}_a(B)\ge2\). A double root
\(h=2\) whose intersection exceeds its generic first-band contribution
\(1=h-1\) must at least satisfy \(B(a)=0\), hence consumes at least one
zero of \(B\). If \(H\) counts the \(h\ge3\) roots requiring \(I_a>h\),
and \(D\) counts double roots requiring more than their generic one-unit
contribution, then distinct roots and the fundamental theorem of algebra give
the necessary budget

\[
2H+D\le \deg B
\]

for \(B\not\equiv0\). This is a necessary first-band statement, not a
converse and not a total-contact bound.

### Preserved boundary strata

The following remain outside the displayed rules:

1. \(B\equiv0\);
2. \(h=2\) with \(B(a)=0\), \(B'(a)\ne0\) (the simple-zero double-root
   stratum);
3. \(\operatorname{ord}_a(B)\ge2\), where both \(F\) and \(G\) can be
   singular and later bands determine contact;
4. all later-band contributions and any conversion from first-band budget to
   a uniform polar contact capacity.

The explicit \(A=v^4,B=v^2(v-3),C=2+3v,M=3\) control gives \(I_a=6\) in
the third stratum, confirming that the omitted case can exceed \(h\) by more
than one and is not vacuous.

## First unsupported implications and conditional suffix

For the Euler node, the first unsupported global bridge is

```text
local branch identity + selected chart
-> complete global/projective polar intersection accounting
   for every legal source branch and every zero/collision stratum.
```

For the shared-band node, it is

```text
first-band zero budget
-> a bound on total contact / the required global absorption deficit.
```

The conditional suffix survives: whenever the missing branch hypotheses,
finite-intersection condition, and first-band nondegeneracy assumptions are
separately verified, the displayed local orders and
\(2H+D\le\deg B\) are valid. No conclusion about later-band strata,
uniform contact capacity, source-to-chart transport, or JC2 follows.

## Nonclaims and reopening condition

- No unrestricted JC2 proof or polynomial Keller counterexample is produced.
- Exact resultant samples do not prove the degree-uniform primary formula or
  the global Hermite/absorption conjecture.
- The budget does not exclude \(B\equiv0\), double-root simple zeros,
  higher-order zeros, later bands, collisions, or singular branches.
- Reopening the global route requires a source-faithful branch-completeness
  theorem and separate higher-order analysis of the preserved strata.
