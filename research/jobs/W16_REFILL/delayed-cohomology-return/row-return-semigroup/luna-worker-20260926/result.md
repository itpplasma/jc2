# Full-band membership control and fixed-P Jacobian obstruction

**Disposition: exact hostile control, not a uniform exclusion.** For every `d>=4` and `ceil(3d/4)<=r<=d-1`, there is a same-`P` full array in the residual `H` band that satisfies full-Kummer degree, both literal chart memberships, and the strict `(w=4d)` power profile. Its complete Jacobian tower fails for every scalar `b`. The calculation keeps the return term and exhibits the exact top-row cancellation. It does not show that the scalar rows fail for every `P` in the band or produce a Keller pair.

## Construction and full endpoints

Use the actual rings `I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s^3t+s`, and set

```text
R=s^(d-1)(s-1),  U=R*t^d,  H=R*t^r,  P=U^2+H.
```
Then `deg_t(P)=2d`, its leading coefficient is `R^2`, and the Kummer degree of `R^(1/d)` is `d`, since the root multiplicities of `R` are `d-1` and `1`. Also `deg_t H=r` is in the unsolved band. In the second chart, `R*t^j=u^(2j-d)(1-u)(uc-1)^j`; hence `U,H in I` for `2r>=d`, so `P in I`. The formal binomial expansion has `sqrt(P)=U+O(t^(r-d))`, and therefore `[sqrt(P)]_+=U` with the complete finite endpoint retained.

Put `Cret=[H^2/U]_+=R*t^(2r-d)`. Since `r>=ceil(3d/4)`, `2(2r-d)>=d`, so `Cret in I` by the same chart formula. The complete polynomial part is

```text
V=[P^(3/2)]_+=U^3+(3/2)UH+(3/8)Cret.
```
All terms lie in `I`. Take `Q=V+U` (the full mate spectrum choice `a=0,b=1,c0=0`). If `S=sqrt(P)` in `C(s)((t^-1))`, write `S=U+E`, `S^3=V+F`; both tails `E,F` have strictly negative `t` degree. Then `Q=S^3+S-(E+F)`, so

```text
Q^2-P^3 = 2P^2 + P - 2(E+F)(S^3+S) + (E+F)^2,
```
whose leading term is `2R^4*t^(4d)`: all other terms have degree less than `4d`. Thus this is an exact full-array power profile with `q=3d`, `w=4d`, not a prefix construction. No coefficient of either chart expansion was discarded.

## Exact return cancellation and obstruction for this P

For arbitrary scalar `b`, the same `P` and combined member `V+bU` satisfy

```text
J(P,V+bU)=( (3/2)H+b )J(H,U)+(3/8)J(P,Cret).
```
For monomials `R*t^i,R*t^j`, the Jacobian is `(j-i)RR'*t^(i+j-1)`. Substituting `Cret=R*t^(2r-d)` gives the exact simplification

```text
J(P,V+bU)=(d-r)RR' * ( b*t^(d+r-1) - (3/8)*t^(3r-d-1) ).
```
In particular, the apparent degree-`d+2r-1` terms from `(3/2)H J(H,U)` and `(3/8)J(U^2,Cret)` cancel identically, including when `2r=d`. The remaining exponents are distinct because `r<d`; the lower exponent is positive for the chosen band. If `b!=0`, the higher term has nonzero coefficient; if `b=0`, the lower term remains. Since `RR'` is a nonconstant polynomial, no scalar `b` makes this Jacobian a nonzero constant. Adding `aP+c0` to `Q` cannot change it.

## Precise remaining implication

This family shows that literal membership of `P` and the *combined* `V+bU`, the full power identity, and the residual degree band can coexist for every `d` in an infinite top portion of that band; a semigroup or top-row argument cannot exclude these rows. The missing uniform step is still to prove that for every other same-`P` array in `ceil(d/2)<=deg_t(P-U^2)<=d-1`, the combined source/chart membership equations and all coefficients `A_k+bB_k=0` (`1<=k<=2d-2`) have no common scalar `b` with `A_0+bB_0!=0`, or else exhibit one full compatible array. This construction settles only its displayed subfamily and does not transfer to `q_chart>1` or a cover field.
