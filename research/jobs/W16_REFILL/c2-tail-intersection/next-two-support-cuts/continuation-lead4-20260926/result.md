# Joint two-cut elimination: scoped block

26 September 2026. I tested whether the two cuts can be eliminated together
with the full reversed equations and literal membership rows on the named
selected profile `d=4, h=2, k=3, a=0, b=1, sigma=gamma=1`.

## Exact specialization and scope check

Here `p=8`, `q=12`, `w=6`, `D=18`, and `dhk=24`. The candidate full arrays
are

```text
A(s,z)=sum_(i=0)^8 a_(8-i)(s) z^i,
B(s,z)=sum_(i=0)^12 b_(12-i)(s) z^i,
G(s,z)=sum_(i=0)^6 g_(6-i)(s) z^i.
```

The required reversed equations are the complete coefficient systems

```text
B^2-A^3 = z^18 G,
A_s*(6G-zG_z) - (8A-zA_z)*G_s = 2*kappa*z*B,
```

along with all nine `H_j^P` rows and all thirteen `H_j^Q` rows. The ordinary
cuts `n=8,9` are the `z^16,z^15` zero rows of the first equation; their
Jacobian rows are the `z^6,z^5` coefficients, respectively, of the second. In
particular, `a_8=rho^2` is prescribed, `a_9=0`, while `b_8,b_9` remain
array entries. The membership constraints must be imposed on the same full
arrays, not inferred from coefficient degree projections.

## Precise block

The named endpoint data `a_0=s, b_0=s+1` and the later coefficients in the
available `d=4` example belong to a **finite control**, not a known actual
full pair. That control passes through `n=7`, but fails at `n=8` in both the
power and Jacobian equations. Fixing its coefficients therefore only
reproduces a known falsifier; it cannot test whether the full ideal has a
solution after the free coefficients are allowed to change.

Allowing those coefficients to vary leaves the finite elimination problem
with the full coefficient ideal above, including all `H` rows, endpoint
conditions, actual `t`-degree of `W`, and every reversed `R/J` row. I did not
eliminate that ideal or derive a consequence independent of its free
coefficients. No new joint obstruction follows from the named specialization.
The exact missing implication is a proof that this full ideal is empty (or a
full compatible point); the two cut equations and the known endpoint
relations alone do not provide it. Thus this is a scoped block, not a
mathematical no-go for the profile or for W16.

An independent behavioral oracle for a future elimination is an independently
assembled exact polynomial-ideal calculation (for example, a Macaulay2 or
Sage computation) that includes all full-array variables and equations, with
a separately checked certificate of ideal membership for any claimed `1`.
A checker that substitutes the finite control is not such an oracle. No such
calculation was run here.

**Disposition:** blocked at the full same-array ideal; no proof, narrowing,
full-array construction, promotion, or W16/JC2 conclusion. The first missing
bridge and falsifier are the same full-ideal emptiness test just specified.
