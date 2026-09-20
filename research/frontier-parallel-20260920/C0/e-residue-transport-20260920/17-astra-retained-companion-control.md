# Astra author note: retained companions do not cancel the moment

**Status:** `AUTHOR-DERIVATION`; no review, CAS certificate, or promotion is
claimed. Frozen against the Astra read-only pin `725545ee`.

## Target and candidate mechanisms

The target is the remaining E/C0 bridge: whether an actual unit-free source
`B=C[x,y]`, with its retained/missing normalization record and source
Hamiltonian/trace data, must kill a bounded residue moment `Lambda(g)`. Astra
tested three mechanisms.

1. Boundary divisor classes versus the trace-dual class. On the finite
   normalizer `Y`, with `U=Spec(B)=A^2` and boundary `Y\\U=sum E_j`, factoriality
   and constant units suggest
   `Cl(Y)=direct_sum Z[E_j]`. The source two-form would have boundary order
   `div(dP\\wedge dQ)=sum(e_j-1)E_j`, so ramification/codifferent data are
   coupled to the boundary class. This gives a necessary class constraint but
   no additive residue annihilator.
2. Norm/logarithmic residues. For a lifted derivation `D_i`,
   `Tr((D_i h)/h)=D_i Norm(h)/Norm(h)`. This controls logarithmic divisor
   residues, but arbitrary coefficients `g dq` need not be logarithmic and
   `D_i h/h` can have retained-source poles. The missing generation statement
   is explicit below.
3. Retained companions at every multibranch value. Astra constructed a
   connected degree-four localized Jacobian-one control with retained sheets
   over every generic missing value, yet a nonzero complete moment remains.
   This kills the weakened “retained companions force cancellation” claim.

## Exact localized control

Let

```text
q = w^4 + s w,       E = s + 4 w^3,       t = s + q^2,
U = Spec C[s,w,E^(-1),(E-1)^(-1)].
```

The normalizer is `Y=Spec C[s,w]`, finite free of degree four over
`C[s,q]=C[t,q]`; the deleted curves are `E=0` and `E=1`. Put

```text
x = E^(-1),          y = -E^3 w.
```

Then

```text
w = -x^3 y,
s = x^(-1) + 4 x^9 y^3,
Q = q = -x^2 y - 3 x^12 y^4,
P = t = s + Q^2,
dP ^ dQ = dx ^ dy.
```

Thus `J(P,Q)=1` on a localized source, not on `C[x,y]`.

The missing target curves in `(s,q)` coordinates are

```text
D0 = 27 s^4 + 256 q^3,
D1 = 256 q^3 - (1-s)(1+3s)^3.
```

They have six transverse finite intersections. Over each, the `E=0` or
`E=1` missing point has retained companions on the other branch, while the
remaining sheet is retained. `D1` also has an ordinary triple point
`(s,q)=(-1/3,0)` with one retained and three missing sheets. `D0` has a
unibranch cusp at `(0,0)`, whose fibre is entirely missing; elsewhere the
localized image retains a sheet.

## Nonzero moment

Use

```text
g = q w^3 / E^3 = x^14 y^4 + 3 x^24 y^7.
```

At the old `E=0` omissions its valuation meets the bound `1-2e=-3`; at the
new unramified `E=1` omissions it is regular. The two infinity poles also
meet their stated bounds. The new omissions contribute zero residues to
`g dq`, so the old complete moment survives. For the old missing normalization

```text
T(w) = -4 w^3 + 9 w^8,       Q(w) = -3 w^4,
Lambda(g) = -(1/12) Tr_{C(w)/C(t)}( Q'(w) Q(w) / T'(w)^2 ).
```

At `a^5=1/6`, Astra reports

```text
Res_{t=T(a)}( Lambda(g) dt ) = -a^6/20 != 0.
```

This is a control calculation only; replay all formulas independently before
using it as evidence.

## Source distinction and first gap

The localized units are `C* E^Z (E-1)^Z`; the normalizer is factorial but the
deleted divisors are principal. The control therefore lacks the unit-free
polynomial-plane divisor independence. It is not a polynomial Keller pair.

The exact unsupported bridge is

```text
For the actual unit-free polynomial source, every bounded aggregate residue
vector belongs to the logarithmic residue span L_log.
```

The class and norm identities do not prove this: divisor orders are discrete
multiplicative data, whereas `Lambda(g)` depends on additive principal-part
coefficients. The control shows that retained companions, nodes, a triple
point, an `e=1` missing component, and the unibranch cusp do not supply the
generation theorem by themselves.

## Required Luna audit

Replay the displayed normalization, Jacobian, target curves, six-node/triple
classification, valuation bounds, and the residue at `a^5=1/6`. Then decide
whether any claim needs extra hypotheses (especially complete bounded-module
membership and infinity bounds). Audit the proposed class/norm mechanism
against the localized control. Return `PASS`, `REPAIR`, or `KILL`, with one
exact first unsupported implication and a finite follow-up check. Do not call
this a JC2 counterexample or a polynomial-plane theorem.

**Verdict requested from reviewer:** likely `CENTRAL IDEA FALSIFIED, WITH
USEFUL SURVIVOR CLASS`, unless an exact replay finds an error.
