# R30 candidate — q=3 `[4,2]` linear-`B` projective degree drop

19 September 2026. **CANDIDATE / EXACT-COMPUTATION-SCOPED — NO STATUS
PROMOTION.** This note is an independent direct-local-polar calculation for
the degree-drop boundary omitted by the finite quadratic `(0,1)` chart. It
does not claim unrestricted JC2, a source-to-packet bridge, or closure of any
other `[4,2]` stratum.

## Freeze and replay

The inspected base is the exact main commit

```text
79b835006a41c0613f0ae6d34963074d51b62ae2
```

The candidate checker is self-contained:

```text
research/r30-general-polar-rules/check_q3_four_two_linear_B_projective.py
```

The ordered input manifest and its SHA-256 digest are recorded in
`linear-B-projective-degree-drop-manifest.json` (the manifest includes the
checker hash and the frozen base). The candidate files are uncommitted at this
freeze; the worktree patch digest is recorded in that manifest after the
replay inputs are written. Replay with:

The final note/manifest hashes are recorded in the separate freeze-repair
record `53-q3-four-two-linear-B-projective-freeze-repair.md`; this avoids a
self-referential hash between the note and its manifest.

```text
python3 research/r30-general-polar-rules/check_q3_four_two_linear_B_projective.py
```

The replay requires Python 3.14.6, SymPy 1.14.0 and msolve 0.10.1. The exact
characteristic-zero solver call has a 60-second timeout. A replay result is
only the fixed-system computation stated below; it is not a geometric source
coverage theorem.

## Claim and hypotheses

Work in the literal normalized packet-13 cell

```text
q=3, ell=0, r=2, A0=(U-a)^4(U-a-1)^2,
lambda != 0, finite smooth polar contact,
opposite-face strict-transform polar budget = 24.
```

At the distinct double root `c=a+1`, set `t=U-c`. Homogenize the global
quadratic first band only for bookkeeping:

```text
B0 = beta*t + gamma*t^2.
```

For `gamma != 0`, the second zero is the finite point `t=-beta/gamma`.
The boundary under study is entered directly as

```text
gamma=0, beta=p, p!=0,       B0=p*t,
```

so the second zero is `[beta:gamma]=[1:0]`, the projective point at infinity.
No finite `j` or `u=1/j` coordinate is introduced or divided by.

The nonzero root separation has been normalized to one, but the absolute
fourfold position `a` is retained in every packet tail. The checker first
reconstructs the global packet relations and only then expands at `t=0`.

## Direct local-polar calculation

The packet relations reduce at `gamma=0` to

```text
A=t^2(t+1)^4,
B=p*t,
D=D0,

C=C0+C1*t+C2*t^2+(-2*a^2+4*a-6)*t^3
  +(2*a-6)*t^4-2*t^5,

E=(-C1+C2*a+C2+a^4+4*a^3+2)
  +(-C2-2*a^3-2*a^2+2*a-2)*t
  +(3*a^2-2*a+1)*t^2
  +(-2*a+2)*t^3+t^4.
```

Put

```text
Psi=A+s*B+s^2*C+s^3*D+s^4*E,
F=Psi_t,
G=4*Psi-s*Psi_s.
```

Since `F_t(0,0)=2`, the critical branch `t=t(s)` is a unique smooth formal
graph. Exact implicit expansion gives

```text
g1=0,
g2=(4*C0-p^2)/2,
g3=(2*D0-C1*p-p^3)/2,
g4=0,
```

where `g_n=[s^n]G(s,t(s))`. Therefore contact at least five forces

```text
C0=p^2/4,
D0=(C1*p+p^3)/2.
```

The literal packet leakage scalar is `lambda=b1+d0`. Here `b1=p` and
`d0=D0`, so on the forced locus

```text
lambda = p*(C1+p^2+2)/2.
```

The fourfold root sees `B0(a)=-p!=0`; the packet first-band rule therefore
assigns `I_a=3`. To spend the full 24 units, the double-root branch would
need `I_c>=21`, and hence in particular `g5=...=g9=0`.

## Exact branch-complete check

The checker derives `g5,...,g9` directly from the displayed local family,
without importing the finite-`j` equations. After the two forced contacts it
forms their primitive numerator polynomials in `(a,p,C1,C2)`. Their exact
fingerprints `(total degree, number of terms)` are

```text
g5: (5, 13),   g6: (6, 24),   g7: (7, 35),
g8: (8, 71),   g9: (9, 88).
```

To retain both legal inequalities without division, it adds the inverse
equation

```text
z*p*(C1+p^2+2)-1=0.
```

The exact msolve replay over characteristic zero returns

```text
[-1]:
```

for the five contact equations plus this inverse equation. Thus no legal
point in this direct degree-drop chart can have `g5=...=g9=0`. Consequently

```text
I_c <= 9,
I_a+I_c <= 3+9=12 < 24.
```

This is a polar-intersection bound, not an assertion that every q=3 source
enters this normalized packet. The finite quadratic chart's equations are not
used to fill the projective boundary.

## Evidence boundary

**EXACT-COMPUTATION-SCOPED:** global-to-local packet reconstruction, the
homogeneous `gamma=0` specialization, the implicit coefficients through `g9`,
the five polynomial fingerprints, and the characteristic-zero `[-1]` replay.

**AUTHOR-PROOF:** under the literal packet hypotheses and the fixed first-band
rule, `B0(a)=-p` gives `I_a=3`; absence of a legal point with
`g5=...=g9=0` implies `I_c<=9` and therefore total contact at most 12.

**NOT ESTABLISHED:** the unrestricted q=3 theorem, the source-to-chart
normalization bridge, other `[4,2]` allocations (including `(0,2)`), any
other multiplicity partition, or a Keller/non-Keller conclusion.

**RESULT:** the exact legal `b2=0`, `B0=p*t`, `p!=0` chart is empty at the
24-unit budget; it has the fixed local bound `I_a+I_c<=12` at this literal
packet scope. No legal witness survives.
