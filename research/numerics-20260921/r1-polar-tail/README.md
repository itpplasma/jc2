# R1 polar-tail exact discovery lane

Status: bounded exact computation and an all-parameter algebraic recurrence;
not a Keller-source theorem and not independently reviewed.

## Frozen contract

Base: `main@293d91bc84f6cf8a10592d9e493cdcf877dadc5e`.

Input: reviewed node `C_20260921_R1_I2_BOUNDARY_CONDUCTOR_REDUCTION`.
On the isolated-triple `I=2`, `J=e-1`, `L=0` face it gives

```text
mu=3e-1, d=2e-1, c=1,
e G_0 = -lambda j_0 + Pi_(e-1).
```

The first open implication is global: determine the compactified section
degree/infinity order of `Pi_(e-1)` and `G_0` on the actual missing line.

## Conjecture tested

The deliberately strong discovery conjecture was:

> In every polynomial integral-normalizer chart of an isolated triple branch,
> `Pi_(e-1)=0` in the normalizer frame.

The computation tests literal coefficient vanishing. A zero section has no
divisor or line-bundle degree in the relevant sense, so these rows do not by
themselves determine a nonzero compactified divisor or degree.

Here the exact class is

```text
f_a(z)=z^3+a z^4,
H_(e,a)(X,Z)=integral_0^Z (f_a(zeta)-X)^(e-1) d zeta,
P=f_a(t)+u,
Q=H_(e,a)(P,t),
```

with `e>=2` and rational `a`.  The reduced implicit equation `h(U,V)` of the
critical image is obtained by a resultant, not supplied in advance.

The exact run covers `2<=e<=6` and
`a in {-2,-1,0,1,2}`.  These 25 rows include nonmonomial triple branches.
They are examples of finite normalizers, not global Keller sources.

## Extracted recurrence and stop rule

The bounded run led to an exact all-`e`, all-polynomial-`f` recurrence:

```text
J_(u,t)(P,Q) = H_Z(P,t) = (f(t)-P)^(e-1) = (-u)^(e-1).
```

Moreover `h(P,Q)=u^e G`; differentiating it and using the branch polar
relation gives `Pi_(e-1)=0` in this normalizer frame.  Thus merely increasing
`e` cannot discover a nonzero polar tail in this class.  The prescribed stop
rule has fired: a stable symbolic recurrence was extracted.

This does **not** prove the actual section vanishes.  It instead sharpens the
mechanism question: a nonzero actual polar tail measures failure of the
actual boundary chart to be reducible, in its source-volume frame, to this
integral normalizer.  Future computation should therefore introduce a named
obstruction to that reduction; it should not raise the present cutoff.

## Files and replay

- `enumerate.py` writes canonical exact certificates to stdout.
- `certificates.json` is the frozen output.
- `verify.py` independently reconstructs every row, checks the recurrence,
  the implicit image, exact `u`-adic order, the polar-tail identity, and
  positive/negative/deliberate-mutation controls.

Replay:

```bash
python3 research/numerics-20260921/r1-polar-tail/enumerate.py \
  > /tmp/r1-polar-tail.json
cmp /tmp/r1-polar-tail.json \
  research/numerics-20260921/r1-polar-tail/certificates.json
python3 research/numerics-20260921/r1-polar-tail/verify.py \
  research/numerics-20260921/r1-polar-tail/certificates.json
```

The JSON equality is reproducibility only.  The verifier's separately coded
algebraic characterizations and mutation controls are the behavioral oracle.
