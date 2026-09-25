# Result correction: restriction kernel on the source curve

This addendum corrects one ideal-theoretic sentence in the frozen
`../result.md`; it does not alter that result or its exact intersection proof.

## Replacement for “Keller consequence on this chart”

Let `S=C[X,Y]=C[F,Y]`, where
`F=Y^2-lambda^2 X-2 lambda`, and let
`I=image(S) intersect C[u,c]=C[F,FY,FY^2]` as in the frozen theorem.
The relevant map is the source restriction homomorphism

```text
res: I -> S/(F) ~= C[Y],       H(F,Y) |-> H(0,Y).
```

By the exact intersection proof, every monomial `F^a Y^b` appearing in an
`I`-element has `b<=2a`. If `a=0`, this forces `b=0`. Therefore

```text
im(res)=C (the constant polynomials),
ker(res)=I intersect (F)S=(F,FY,FY^2)I.
```
The kernel is generally larger than `(F)I`: `FY` belongs to the kernel,
while `FY notin (F)I`, since `FY=F H` with `H in I` would imply `H=Y`,
and the exact intersection theorem gives `Y notin I`.

Thus for each source output `P in I` there is a scalar `c_P` and a source
polynomial `H_P in S` such that `P-c_P=F H_P`; similarly
`Q-c_Q=F H_Q`. The curve `F=0` is smooth because `F_X=-lambda^2!=0`.
Restricting differentials to this curve gives
`dP=H_P dF` and `dQ=H_Q dF`, so both annihilate its tangent line. Hence
`J(P,Q)` vanishes at every point of `F=0`; if it is constant, it must be
zero. The conditional nonzero-J exclusion is unchanged.

The source and Kummer fields remain distinct. This correction changes no
chart-admission claim or evidence status.
