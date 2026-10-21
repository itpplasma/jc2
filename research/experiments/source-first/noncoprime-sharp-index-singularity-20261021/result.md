# Sharp noncoprime mixed boundary index forces a singular target point

21 October 2026. Exploratory author proof; **independent review and literature-priority audit pending**. Based on JC2 `PLAN.md` (main `bc36bc9` and subsequent changes), the independent audit of `unconditional-realization-20261021`, the older `R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION`, and the full-normalization target.

## Verdict and BEFORE/AFTER

**Candidate genuinely stronger source restriction.** Under the strict noncoprime sharp-index hypothesis `gcd(M,a)>1, a>M, e=a-M+1`, the target image of the missing prime must be singular at a **canonically selected finite point**, defined by the residue parametrization constructed below. In particular a smooth target image, or a singular curve whose selected point is smooth, is excluded.

BEFORE: The reviewed constraint `e>a-M` allows `e=a-M+1`, particularly when `gcd(M,a)>1`; the explicit finite-order non-Keller realizations currently cover `e>=a-M+2` in this case. Older literature already forces a nonproper component of a plane Keller map to be singular **somewhere**, so merely excluding a smooth component is *not* a novel Keller conclusion.

AFTER: At this minimum index, a specific distinguished target point `gamma(0)` must be singular. Thus, e.g. a polynomial cusp image parametrized by `gamma(z)=((z-1)^2,(z-1)^3)` has a singularity somewhere (at `z=1`) but **cannot occur with the specified sharp-index marked valuation**, since `gamma(0)=(1,-1)` is smooth. This does *not* prove that such a prescribed abstract profile is realized by a Keller map, or exclude an unmarked Keller source. Status is provisional until independent reconstruction, cross-source priority, and a check against archived graph theorems.

The result uses just `v(J(P,Q)-kappa)>=1`; exact global `J=kappa` suffices but is not required.

## Exact theorem

Let `k=C`, `S=k[x,y]`, and `F=(P,Q)` be a **dominant polynomial** map with `v_E(J(P,Q)-kappa)>=1` for `kappa∈k^*`. Let `E` be an actual height-one affine missing prime of the *full finite normalization* of `k[P,Q]` in `k(x,y)`, with normalized divisorial valuation `v=v_E` and `v(x)=-M<0, v(y)=a>M`. Write

```
d=gcd(M,a)>1,   m=M/d,   b=a/d,   gcd(m,b)=1,
e=v(h(P,Q))=a-M+1=d(b-m)+1,
```

where `h(U,V)` is a reduced irreducible polynomial defining the target image curve `Gamma` of E (so `e` is its normal ramification index).

Then there exist `c∈k^*`, a **polynomial uniformizer** `t=x^b y^m-c` at `E`, integers `u,v_0` with `b v_0-m u=1`, and a residue parameter

```
z = residue [ t^d / (x^u y^v_0) ]  in k(E)
```

such that `k(E)=k(z)`, the residue functions `p(z)=res_E P` and `q(z)=res_E Q` lie in `k[z]`, and the distinguished point

```
gamma(0)=(p(0),q(0)) ∈ Gamma
```

is **singular**:

```
h_U(gamma(0))=h_V(gamma(0))=0.
```

Different Bezout choices scale `z` by a nonzero constant, so the selected point `gamma(0)` does not depend on that choice.

## Proof

### Step 1: the monomial torus coordinates force a polynomial uniformizer

Put `w=x^b y^m`. It has value zero. Its residue `theta=alpha^b beta^m` in a smooth generic DVR expansion `x=t_0^(-M)(alpha+O(t_0)), y=t_0^a(beta+O(t_0))` must be constant: otherwise the coefficient of `t_0^(a-M-1) dt_0∧dzeta` in `dx∧dy` is `-d alpha beta dlog(theta)/dzeta`, nonzero in characteristic zero, whereas the nonzero constant Jacobian residue and target tameness give `v(dx∧dy)=e-1=a-M`.

Thus `res_E w=c∈k^*`. Write `r=v(w-c)>=1`. Choose `u,v_0∈Z` satisfying `b v_0-mu=1` and set `s=x^u y^v_0`, so `v(s)=d` and `k(x,y)=k(w,s)` by the unimodular Laurent monomial change. Since `dx∧dy=xy,dw/w∧ds/s`, the condition `w-c=O(t_0^r)` makes `v(dx∧dy)>=a-M+r-1` (the tangential derivative of `w` is order at least r, and `ds/s` has at most a simple pole). Equality `v(dx∧dy)=a-M` forces `r=1`. Hence

```
t=w-c=x^b y^m-c
```

is a uniformizer from the **original polynomial source ring**, though the actual generic point E is missing from the source.

### Step 2: a rational torus chart with an exact polynomial-support cone

Define the rational function `Z=t^d/s` (its valuation is zero). Solving the unimodular monomial equations yields exact rational identities in `k(x,y)=k(t,Z)`:

```
x=(c+t)^v_0 t^(-M) Z^m,
y=(c+t)^(-u) t^a Z^(-b).
```

The Jacobian form becomes

```
dx∧dy= -(c+t)^(v_0-u-1) t^(a-M) Z^(m-b-1) dt∧dZ.       (*)
```

Its nonzero leading coefficient shows `res_E Z` is nonconstant; otherwise `dZ` loses at least one transverse order and `v(dx∧dy)>a-M`. Because `k(x,y)=k(t,Z)` and `t` has value one, the valuation is the ordinary t-adic valuation with transcendental residue `z=res_E Z`; consequently `k(E)=k(z)`.

For *every polynomial* `G∈k[x,y]`, substitute the exact formulas and expand in Laurent series in `t` (legal since `c≠0`). A source monomial `x^i y^j` is

```
t^[d(-mi+bj)] Z^(mi-bj) (c+t)^(v_0*i-u*j).
```

The coefficient of `t^n` in the expansion of **any** polynomial is therefore a finite Laurent polynomial in `z` with exponents

```
ell >= ceil(-n/d).                                                   (SC)
```

This support property is stable under cancellation of lower t-orders. In particular if `v(G)=0` its residue is in `k[z]`. If `v(G)=e=d(b-m)+1` and `d>1`, its leading coefficient lies in `z^(-(b-m)) k[z]` because `ceil(-e/d)=-(b-m)`. This is exactly where the noncoprime assumption matters; at d=1 the lower exponent is instead `-(b-m+1)`, allowing the known sharp examples.

### Step 3: match the two exact polynomial output equations

Write `p(z)=res P, q(z)=res Q∈k[z]` and `H=h(P,Q)`. By definition `v(H)=e`, so

```
H=t^e h_e(z)+O(t^(e+1)),
h_e(z)∈z^(-(b-m)) k[z], h_e≠0.
```

For either original target coordinate `T=P` or `T=Q`, its residue `T_0(z)` is in `k[z]`. The leading coefficient of the wedge `dT∧dH` at order `t^(e-1)` is `-e T_0'(z) h_e(z)`, a Laurent polynomial whose lowest z-power is at least `-(b-m)`. If `T_0` is constant, this leading term is zero; the same inference holds.

On the other hand, the *same polynomial pair and the same Jacobian residue* give

```
dP∧dH= J(P,Q) h_V(P,Q) dx∧dy,
dQ∧dH=-J(P,Q) h_U(P,Q) dx∧dy.
```

Substitute (*) and `J(P,Q)=kappa+O(t)`. Since `e-1=a-M`, comparing `t^(e-1)` forces the residue polynomials

```
h_V(p(z),q(z)),   h_U(p(z),q(z))
```

to be multiples of `z`: the factor `z^(m-b-1)=z^(-(b-m)-1)` on the RHS is **one Laurent power lower** than the permissible lowest exponent on the LHS. Therefore both partial derivatives vanish at `z=0`. This proves that `gamma(0)` is a singular point of the reduced image curve `Gamma`.

### Step 4: independence of the Bezout representative

If `(u,v_0)` is replaced by `(u+kb,v_0+km)`, then `s` is multiplied by `w^k`. Hence `Z=t^d/s` is multiplied by `w^(-k)`, whose residue is `c^(-k)∈k^*`. Thus `z=0` and `gamma(0)` are unchanged.

QED, conditional only on the standard algebraic-geometric valuation facts and the asserted source assumptions.

## Exact countercontrols and scope

- **Three noncoprime sharp candidates:** the polynomial pairs below have the exact stated valuations and line image `H=0`, but the Jacobian residue is `e*z`, not a nonzero constant. This exhibits the predicted forced factor of z. Computation in `check.py`: (M,a,d,e)=(2,4,2,3),(4,6,2,3),(3,6,3,4).
- **Coprime sharp family:** the repository's `M=1, e=a` construction has `J=1+O(t^N)` at arbitrary order. It is correctly outside this theorem because `d=1`; the support bound shifts by exactly one Laurent power.
- **Singular-elsewhere calibration:** the curve `h(V,U)=V²-U³=0`, parametrized by `((z-1)^2,(z-1)^3)`, is singular at `z=1` but smooth at `z=0`. The theorem would reject this *marked* sharp-index profile, unlike the old global observation that Gamma must be singular somewhere.
- No normal index `e>1` is assumed **a priori**; it follows in this sharply specified a>M,d>1 case. No coordinate frame from one missing prime is transferred to another. No claim that the excluded abstract marked profile is independently realized by one global Keller pair.

## Open research and falsifiers

1. **Independent reconstruction** of the torus-valuation and coefficient-cone steps, including any subtle valuation residue extensions. Do not promote this theorem before review.
2. Compare with **older R30 and polynomial dicritical-series literature**, especially existing statements locating *which parameter value* of a target-image polynomial parametrization must be singular; a general result that merely says Gamma is singular *somewhere* is weaker.
3. **Try to remove even singular-at-gamma(0) sharp cases**, by enforcing the same actual polynomial outputs at the other primes/infinity or bounding the possible orders of `h_U,h_V` in the support cone.
4. To advance JC2, one needs a **universal** restriction on the remaining mixed-sign cases, not merely one sharp-index stratum. This theorem neither proves JC2 nor excludes an actual unmarked counterexample.

The universal argument is the proof above; the executable checks below are controls, not mathematical verification of the quantified theorem.
