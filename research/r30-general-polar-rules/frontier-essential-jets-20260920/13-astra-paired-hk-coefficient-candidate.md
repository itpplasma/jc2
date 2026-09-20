# Astra paired HK coefficient candidate

**Status: AUTHOR-DERIVATION; fresh Luna review required.**  Base:
`main@2dcffc027a56ebe38e2bcc31ced4cfe1ba46b541`.  This note records a
clean-room candidate only; it is not a JC2 proof and does not establish an
arbitrary-endpoint theorem.

## Fixed surface and exact input

Use the reviewed surface algebra `S` with generic boundary coordinates
`t=V`, `s=W`.  The source relations are

```text
W^2 = H A,       W V = K A,       A|_E = 1,
dx wedge dy = s^3 u(t,s) dt wedge ds.
```

The reviewed primitive descent says that for `P,Q in S` with
`J_{x,y}(P,Q)=1`,

```text
P dQ - alpha = dR,       R in S,
Lambda_2(alpha) = -16/5 t^2,
```

where, for a truncated one-form
```text
theta=(a0+a1*s+a2*s^2)dt+(b0+b1*s)ds,
Lambda_2(theta)=a2 - (1/2)b1'.
```

## Candidate mechanism A: paired nilpotent coefficient

Assume the global section-algebra adapter, still to be proved, gives
`P=sum p_i(t)s^i`, `Q=sum q_i(t)s^i` with every coefficient in `C[t]`.
The `s` coefficient of `dP wedge dQ=dx wedge dy` is zero.  Direct expansion
then gives

```text
Lambda_2(P dQ) = p0*q2' + (terms eliminated by the s^1 Jacobian equation)
                           = p0*q2'.
```

Applying the same calculation to `(Q,-P)` gives

```text
p0*q2' = -16/5 t^2,       q0*p2' = 16/5 t^2.                 (A1,A2)
```

The proposed reduction is that polynomiality of all four coefficients forces
each nonconstant `p0,q0` to have degree at most two (or a constant), hence a
nonconstant boundary image is a polynomial graph after a target shear.  After
`Q -> Q-phi(P)`, the equations would force `q0=q1=q2=0`, contradicting
`Lambda_2(P dQ)=Lambda_2(alpha)`.

The intended candidate theorem is therefore:

```text
P,Q in S and J(P,Q)=1  =>  P|_E and Q|_E are both constant.
```

This is only a fixed-surface theorem candidate.  It is not claimed for an
arbitrary endpoint surface.

## Other candidates tested

1. **Conductor-potential graph.**  The global primitive `R` gives zero total
   flux on every conductor cycle (the two `a,-a` nodes, the `C-E` point,
   `C_H`, and infinity).  No proof shows that a nonconstant `E` image gives a
   nonzero cycle; retain as a conservation law, not an obstruction.
2. **Finite-target/infinity divisor balance.**  A nonconstant boundary image
   suggests `div(h(P,Q))=4E+sum retained components+...`, with the canonical
   contribution `3E`.  No inequality contradiction has been derived.

## Controls and exact failure boundary

The non-Keller controls `P_c,Q_c` and `P_*=L,Q_*=H` have nonconstant boundary
image and explicit nonzero `Lambda_2` defects.  Finite conormal repairs pass
through `W^4` but do not supply a global primitive.  Formal `s^4` lifts and
localized Keller maps evade the proposed argument because their coefficients
are not in this polynomial section algebra.  Automorphisms, `F_m`, `G_N`, node
and cusp controls remain at their recorded scopes.

**First unsupported implication:**

```text
P in S  =>  P=sum_i p_i(t)s^i with all p_i in C[t]
```

must be proved globally, including the `V=0` collision and conductor.  Even
after that adapter, the degree reduction from (A1,A2) and the target-shear
step require independent checking.  A genuine `P,Q in S` with `J=1` and
nonconstant `E` image would falsify mechanism A.  No polynomial Keller
counterexample is constructed.

## Required Luna tasks

1. Derive the global `C[t]` coefficient adapter from the exact six-generator
   relations, including `V=0` and the `C/C_H` conductor.
2. Recompute `Lambda_2` and (A1,A2), checking signs and which Jacobian rows are
   actually used.
3. Test the claimed degree reduction and the target shear without assuming
   trace regularity or finiteness.
4. Replay the defects on `P_c,Q_c`, `P_*`, and the finite conormal repair.
5. If the candidate fails, record the exact counterexample and preserve the
   valid conditional suffix only.

**Nonclaims:** no arbitrary-source adapter, no global infinity theorem, no
universal boundary constancy, no polynomial counterexample, and no JC2 result.
