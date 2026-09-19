# q=3 `[3,3]` linked-band local norm — bounded U4 control

19 September 2026. **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED; fresh Luna
review required.** Companion checker:
`check_q3_triple33_linked_local_norm.py`. This note does not edit `PLAN.md`
or `docs/proof-graph.yaml`.

## Frontier packet

The U4 question is whether the native retained-prefix bands give an exact
compatibility or submersion obstruction on a repeated-root branch. The
calculation below works in the linked coefficient image of the q=3 family in
notes 58--60, targeting the R27 q=3 `[3,3]` repeated-root profile. It uses
the actual finite local algebra of the two roots of
`F=Psi_z` near each triple root of `A`; it does not replace that algebra by a
generic-rank assertion.

The precise packet-local statement is: after fixing

```text
A(z)=z^3*(z-1)^3
```

and imposing the earlier-contact quotient

```text
I_< = (B(0), B(1)),
```

the local norm of

```text
G = 4*Psi-s*Psi_s,
Psi=A+s*B+s^2*C+s^3*D+s^4*E,
```

has an exact leading coefficient on the generic and rank-drop strata. The
same calculation exhibits positive-dimensional packet-local survivors, so
it is a compatibility control and a falsifier of a generic local-emptiness
inference, not a closure of U4.

## Linked native bands and the earlier-contact quotient

Use the literal retained-prefix coefficient image

```text
A = z^6+a5*z^5+a4*z^4+a3*z^3+a2*z^2+a1*z+a0,
B = b0+b1*z+b2*z^2-2*(beta*a5+delta)*z^3-2*beta*z^4,
C = c0+c1*z+c2*z^2-2*(a4+gamma)*z^3-2*a5*z^4-2*z^5,
D = d0+(2*beta*gamma-b2)*z+2*(beta*a5+delta)*z^2+2*beta*z^3,
E = z^4+a5*z^3+(a4+2*gamma)*z^2
    +(beta^2-c2-a3)*z-(c1+a2)+beta^2*a5+2*beta*delta+gamma^2.
```

The packet scalar is

```text
lambda=d0+b1+beta*c2+2*beta*a3-beta^3-2*gamma*delta.
```

Specialize the leading band to `A=z^3*(z-1)^3`, hence
`(a5,a4,a3,a2,a1,a0)=(-3,3,-1,0,0,0)`. The two equations in `I_<` solve
exactly as

```text
b0=0,
b1=-b2-4*beta+2*delta.
```

On this quotient define

```text
r0 = B'(0) = -b2-4*beta+2*delta,
r1 = B'(1) =  b2+6*beta-4*delta,
C0 = C(0) = c0,
C1 = C(1) = c0+c1+c2-2*gamma-2.
```

Here `B(alpha)=0` is only the packet-local first-contact condition: since
`G=4*A+3*s*B+2*s^2*C+s^3*D`, it removes the `s` term of `G` at the triple
root `alpha`. No source/Keller argument in this note identifies `I_<` with
the actual earlier-contact ideal of every q=3 RNS source.

## Exact finite-local norm calculation

At `alpha=0,1`, write `z=alpha+x` and

```text
A(alpha+x)=a_alpha*x^3+O(x^4),
```

where `a_0=-1` and `a_1=1`. Let `N_alpha(s)` denote the norm of `G` in the
degree-two Weierstrass factor of `F=Psi_z` at that root. This is the product
over the two local branches, with multiplicity; it is not a raw global
resultant.

### Generic branch: `r_alpha != 0`

Set `s=t^2` and `x=t*X`. Direct expansion of the linked bands gives

```text
F/t^2 = 3*a_alpha*X^2+r_alpha+O(t),
G/t^3 = 4*a_alpha*X^3+3*r_alpha*X+O(t).
```

The exact leading resultant is

```text
Res_X(3*a*X^2+r, 4*a*X^3+3*r*X) = 25*a^2*r^3.
```

Dividing by the fixed leading unit `(3*a)^3` to pass from this polynomial
resultant to the product over the monic degree-two local factor gives

```text
N_alpha(s) = 25*r_alpha^3/(27*a_alpha)*s^3+O(s^4).
```

Consequently,

```text
N_0(s) = -25*r0^3/27*s^3+O(s^4),
N_1(s) =  25*r1^3/27*s^3+O(s^4).
```

The division is by the fixed units `3*a_alpha` at the two separated roots,
not by `r_alpha`; the formula therefore records the rank boundary instead
of silently discarding it.

### Rank-drop branch: `r_alpha=0`

After imposing the corresponding rank equation, set `s=q` and `x=q*Y`.
The finite-local leading rows are

```text
F/q^2 = 3*a_alpha*Y^2+B''(alpha)*Y+C'(alpha)+O(q),
G/q^2 = 2*C(alpha)+O(q).
```

The norm is therefore

```text
N_alpha(s) = 4*C(alpha)^2*s^4+O(s^5).
```

If `C(alpha)=0`, the displayed coefficient vanishes. That is an explicit
zero stratum whose higher contact must be retained; it is not an empty
branch. The rank-drop calculation also covers a singular quadratic local
factor, since the constant `G/q^2` has product `(2*C(alpha))^2` over the
degree-two algebra.

For this linked `[3,3]` chart the strata are:

```text
r0=0  <=> b2=-4*beta+2*delta,
       r1=2*(beta-delta),  N0=4*c0^2*s^4+O(s^5);

r1=0  <=> b2=-6*beta+4*delta,
       r0=2*(beta-delta),  N1=4*C1^2*s^4+O(s^5);

r0=r1=0 <=> beta=delta, b2=-2*beta,
       B=-2*beta*z^2*(z-1)^2.
```

The last line is the double-rank-drop boundary and requires further local
terms; no inversion of either derivative is made here.

## Explicit controls and survivors

* **Positive-dimensional generic survivor.** Set
  `beta=gamma=delta=0`, `b0=0`, `b1=-r`, `b2=r` with `r!=0`, and leave
  `c0,c1,c2` free. Choose `d0!=r`, so `lambda=d0-r!=0`. Then
  `r0=-r`, `r1=r`, and both local norms have the nonzero leading coefficient
  `25*r^3/27` at order `s^3`. This is a positive-dimensional packet-local
  survivor, not a source-faithful Keller witness.
* **Both-branch zero/rank boundary.** Set
  `beta=gamma=delta=0`, `b0=b1=b2=0`, `c0=1`, `c1=c2=0`, `d0=1`.
  Then `lambda=1`, `B=0`, `C(0)=1`, `C(1)=-1`, and both rank-drop norms
  begin with `4*s^4`. The same stratum with `c0=0` is retained as a higher
  zero stratum rather than excluded.
* **One-branch rank-drop controls.** With `beta=1, gamma=delta=0`, take
  `b2=-4` (respectively `b2=-6`) to make `r0=0` (respectively `r1=0`),
  while the other derivative is `2`. Taking `c0=1,c1=c2=d0=0` gives
  `lambda=-3` (respectively `-1`); the rank branch starts with `4*s^4` and
  the other branch with `200*s^3/27`. These are exact packet controls,
  including the nonzero-`lambda` condition.

The checker verifies the linked-band support, the quotient, the scaled local
rows, the two exact resultants, and these controls. It does not compute a
global resultant and does not infer a source-level conclusion from the
packet survivors.

## Scope and first unsupported implication

**Surviving result:** the finite-local norm is an exact native-band control
on the displayed linked coefficient image, with generic order `3`, explicit
rank-drop order `4` when `C(alpha)!=0`, and retained zero strata. In
particular, a generic-rank or unqualified local-emptiness argument fails on
this `[3,3]` face.

**First unsupported implication:** identifying this normalized linked family,
the ideal `(B(0),B(1))`, and the scalar `lambda!=0` with the actual
earlier-contact quotient and submersion constraints of every source-faithful
q=3 RNS/Keller pair. The source/mate adapter, full Keller coupling, direct
residual, and the 24-budget/source bridge remain OPEN. Root-collision charts
and the `[3,2,1]` profile are not covered.

**Forbidden inferences:** a raw global resultant is not this local norm;
generic rank is not an obstruction; a packet-local survivor is not a
polynomial mate; and a P-only coefficient identity is not a Keller/source
identity.

**Verdict:** reusable bounded U4 control, with scope explicitly limited to
the linked native coefficient image. No PLAN or proof-graph edit is made.
