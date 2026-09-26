# Independent review: next Taylor cut after E2/E3

**Disposition: PASS WITH SCOPE.** The claimed necessary conditions follow from the stated same-array rows in the frozen profile: `ord_a(A2)>=2` for all `m>=3`, and `ord_a(A1)>=m+2` or `A1=0` for `m>=4`. The `m=3, v=4` case is correctly left unresolved.

This review is limited to `q_chart=1,n=3,beta=s`, `h=2,k=3`, `d=2m>=6`, arbitrary marked `a`, one unchanged pair with `kappa!=0`, and exact `R1,R2,E2,E3`. It establishes necessary local conditions only. It makes no claim about full `R/J/H`, source admission, or JC2.

## Coefficient reconstruction

Set `x=s-a`. The frozen leading terms and constants are

```text
A0=alpha*x^(2m), B0=beta*x^(3m), G0=gamma*x^(m+1),
p=4m, w=2m+2, D=10m-2.
```

Because `D>3`, the rows `R1,R2,R3` are exact zero rows. Expansion of `(A/A0)^(3/2)` gives

```text
B1=(3/2)(B0/A0)A1,
B2=(3/2)(B0/A0)A2+(3/8)(B0/A0^2)A1^2,
B3=(3/2)(B0/A0)A3+(3/4)(B0/A0^2)A1*A2-(1/16)(B0/A0^3)A1^3.
```

The first Jacobian row gives the stated `G1` formula. The preceding reviewed cut supplies `v=ord(A1)>=m+1` or `A1=0`, and `A2(a)=0`. Thus `ord(G1)>=2`, `ord(B1)>=2m+1`, and `ord(B2)>=m+2` under this sharper `v` bound (the packet's weaker `>=m+1` is valid). Also `ord(B3)>=2` follows termwise using `ord(A3)>=0`, `ord(A2)>=2`, and `v>=m+1`.

For E2 at `x^(m+1)`, write `A2=c*x+O(x^2)`. The `A0,G2` contribution starts at `2m-1>=m+2`; the `A1,G1` contribution starts at `m+2`; and the right side starts at `2m+1`. Only the final pair contributes, giving

```text
gamma*c*(w-(p-2)(m+1))=4*gamma*c*(1-m^2)=0.
```

Since `m>=3`, this forces `c=0` and proves `ord(A2)>=2`.

Now assume `v=m+1`, with `A1=c1*x^(m+1)+...`, `c1!=0`. Then

```text
G1=g2*x^2+O(x^3),  g2=gamma*(m+1)*c1/(2*m*alpha).
```

Set `A2=c2*x^2+O(x^3)`. For E2 at `x^(m+2)`, the `A0,G2` part has order at least `2m-1`, which exceeds `m+2` precisely for `m>=4`; the right side has order at least `2m+1>m+2`. The coefficient equation is

```text
gamma*c2*(2*w-(p-2)(m+1))
 + c1*g2*((w-1)(m+1)-2(p-1))=0.
```

Here the two parenthesized factors simplify to `-2(2m-3)(m+1)` and `(2m-3)(m-1)`. Therefore

```text
c2=(m-1)c1*g2/(2(m+1)gamma)
   =(m-1)c1^2/(4*m*alpha),
```

which is nonzero.

At E3 order `x^3`, the `(A2,G1)` terms contribute

```text
2*c2*g2*((w-1)-(p-2))=2*c2*g2*(3-2m),
```

which is nonzero. Every omitted left contribution has order at least `m>=4`: the `(A0,G3)` terms start at `2m-1`; `(A1,G2)` terms at least `m`; and `(A3,G0)` terms at least `m`. The right side `2*kappa*B2` has order at least `m+1` (indeed at least `m+2` using `v=m+1`), hence exceeds 3. Contradiction excludes `v=m+1` for `m>=4`.

For `m=3`, E2's `(A0,G2)` terms can contribute at `x^5=m+2`, so the displayed determination of `c2` is not valid without retaining them. In E3 at `x^3`, `(A1,G2)` contributions can also occur at the target order, and the same separation used for `m>=4` fails. The packet appropriately makes no conclusion for `m=3,v=4`.

Finally, at `s=a`, E4's only potentially nonzero left summand is `(w-2)A2'(a)G2(a)`; its right side vanishes because `B3(a)=0`. E2 has already forced `A2'(a)=0`, so this E4 evaluation adds no condition.

## Scope and provenance

The candidate patch adds only the scoped result file. The derivation uses exact local coefficients and polynomiality of the arrays; it does not infer a full-array solution or obstruction. Reviewed input and output digests, base commit, and reviewer/model identity are recorded in the adjacent `provenance.json`.
