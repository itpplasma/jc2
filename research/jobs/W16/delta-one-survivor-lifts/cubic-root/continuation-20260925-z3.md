# Cubic-root continuation: z^3/J_3 and top membership rows

25 September 2026. **Scoped row compatibility; full array remains open.** This
continuation extends the reviewed nonzero-`kappa` first-jet assignment through
the next common-power and Jacobian rows. It does not produce a polynomial pair.

## Frozen scope

Use the selected `q_chart=1,n=3,beta=s` carrier and notation of the parent
`result.md`: `x=s-a`, `p=dh`, `q=dk`, `w=dL+2`, `D=d(h+k)-2>=28`, and
`A_0=alpha*x^(3p/2)`, `B_0=beta*x^(3q/2)`,
`G_0=c0*x^(3dL/2+3)`. Keep `kappa!=0`, with the reviewed
`A_1=B_1=0`, `G_1=G_0 Z` and
`Z=-eta/(sigma*x^2)`, `eta=-2*sigma*kappa*beta^(h-1)/(alpha*c0*d)`.
The freeze and independent review cited below are unchanged.

## Exact z^3 and J_3 rows

Since `D>3`, the coefficient of `z^3` in `B^h-lambda*A^k` is zero. Under
`A_1=B_1=0`, its exact equation is

```text
h*B_0^(h-1)*B_3 - lambda*k*A_0^(k-1)*A_3 = 0.      (R3)
```

The coefficient of `z^3` in the Jacobian identity is

```text
(w-3)*A_0'*G_3 - p*A_0*G_3'
+ w*A_3'*G_0 - (p-3)*A_3*G_0'
= h*kappa*[z^2]B^(h-1).                              (J3)
```

The omitted mixed terms contain `A_1`, `A_2`, or `G_2`; they vanish for the
assignment below. Because `B_1=B_2=0`, the displayed right side is zero,
including the cases `h=2` and `h>2`. Thus the exact assignment
`A_2=B_2=G_2=A_3=B_3=G_3=0` satisfies R2, J2, R3, and J3. It preserves the
nonzero `kappa` in J1 through the already fixed nonzero `G_1`.

## Literal endpoint rows

The corresponding top four literal membership rows of `P` are polynomial,
for every marked root coordinate `a`. For `p-3<=j<=p`, the only nonzero
coefficient among `a_j,...,a_p` is the leading coefficient
`a_p=A_0`; hence

```text
H^P_j(u)=(-1)^(p-j)*binom(p,j)*alpha
         *u^(p/2+j)*(1-a*u)^(3p/2) in C[u].
```
The same calculation gives

```text
H^Q_j(u)=(-1)^(q-j)*binom(q,j)*beta
         *u^(q/2+j)*(1-a*u)^(3q/2) in C[u],  q-3<=j<=q.
```
Here `p,q` are even and `p/2,q/2` are integers. This establishes these
endpoint rows for the indicated finite coefficient prefix, not the remaining
`H` rows. No full `P,Q` has been specified, and no `W` membership claim beyond
closure for an eventual same-pair construction is made.

## Verdict and first gap

The z^3/J3 equations plus the top four P/Q endpoint rows do not obstruct the
nonzero-`kappa` prefix. This is only a finite coefficient assignment: the
first power equation involving the forced nonzero `G_0` on the right occurs
at index `D>=28`; all intervening coefficients, every remaining Jacobian
row, and the lower literal membership rows must come from the same unchanged
`P,Q`. The first unresolved bridge is extending this prefix to those rows or
proving a uniform contradiction there. No existence, impossibility, chart
entrance, source admission, or W16 conclusion is claimed.

## Provenance

Parent packet: `result.md`, SHA-256
`505f7a2876e0d516a7c7aedcbf8693bcdc4315ea012b7414794ff51014d22ece`;
parent freeze: `freeze.json`, SHA-256
`fddb2833ce94e03da3455d42b4aa51d2cc294a160857f845c585b1b452b071a3`;
independent review: `children/independent-luna-20260925/review.md`, SHA-256
`93aefbe60b23d0c94c68ab83b0f3ff05f225aa75f536234731dacd05e1acbf93`
(verdict `PASS_WITH_SCOPE`). Exact checks: expand the finite coefficient
identities at indices 2 and 3; substitute the zero assignments above; and
substitute `s=1/u` into the displayed literal H rows. These algebraic checks
use no cutoff or numerical inference.
