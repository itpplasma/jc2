# R11-11: an explicit degree bound on the H9 terminal mark `H`

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does not prove H9, H10 or JC2.

Inputs: `01`, `03`, `08` of this lane. By `03` Remark 2.3 the content of the H9
terminal state is carried by the mark `ord_E(y)=H>=1`; until now the programme
had no bound on `H`. This file gives one, in closed form, in the original
degrees.

## 1. Setting

`P,Q in C[x,y]`, `J(P,Q)=kappa in C^*`, `m,n>=1` coprime. Translate the target
by a generic `(a,b)`: by `01` Lemma 3.2 choose `(a,b)` in the dense open set
where `Phi` is a finite etale covering, and shrink it further to avoid the curve
`Phi({y=0})` and the finitely many values where the two restricted polynomials
below acquire a common factor. Put `R=(Q-b)^m/(P-a)^n` and keep the notation of
`03`: `d_E=deg(Rt|_E)` for a dicritical divisor `E`, and `d_f=(ftilde . F)` for
an affine curve.

Write
```
p_x := deg_x P,   q_x := deg_x Q,
p_0 := deg_x P(x,0),   q_0 := deg_x Q(x,0)      (deg of the zero polynomial
                                                 being taken as 0 here).
```

## 2. The polar part of `y` on the generic fibre

**Lemma 2.1.** For generic `a'` in `C`,
```
sum_{E : ord_E(y)<0} ( -ord_E(y) ) d_E
      = deg( y restricted to the generic fibre Xbar_c )
      = max( m q_x , n p_x ).                                          (1)
```

*Proof.* Apply `03` Theorem 2.1 to `f=y-a'`. The base-point terms
`ord_{E_zeta}(y-a')` vanish because `y(zeta) != a'` for generic `a'`. A divisor
`E` at infinity with `ord_E(y)>0` has `y|_E=0`, hence `y-a' -> -a' != 0` and
`ord_E(y-a')=0`; a divisor with `ord_E(y)=0` has `y|_E != a'` for generic `a'`,
so again `ord_E(y-a')=0`; and a divisor with `ord_E(y)<0` has
`ord_E(y-a')=ord_E(y)`. Hence
`d_{y-a'} + sum_{ord_E(y)<0} ord_E(y) d_E = 0`. Finally `d_{y-a'}` is the degree
of `R` restricted to the line `{y=a'}`, i.e. the degree of the rational function
`(Q(x,a')-b)^m/(P(x,a')-a)^n` of `x`, which for generic `a',a,b` (no common
factor) is `max(m deg_x Q(x,a'), n deg_x P(x,a')) = max(m q_x, n p_x)`. The
middle equality of (1) holds because the punctures of `Xbar_c` where `y` has a
pole are exactly its points on the divisors with `ord_E(y)<0`, with pole order
`-ord_E(y)` each and `d_E` of them. QED

## 3. The bound

**Theorem 3.1.** With the normalisation of section 1,
```
sum_{E dicritical at infinity, ord_E(y)>0} ord_E(y) * d_E
        = max(m q_x, n p_x) - max(m q_0, n p_0)  =:  Delta_y  >= 0.     (2)
```

*Proof.* Apply `03` Theorem 2.1 to `f=y`: `d_y + sum_E ord_E(y) d_E = 0`, the
base-point terms vanishing by the choice of `(a,b)` (`08` Theorem 6.1). Here
`d_y = max(m q_0, n p_0)` by the same computation as in Lemma 2.1 at `a'=0`.
Splitting the sum by the sign of `ord_E(y)` and substituting (1) gives (2).
`Delta_y>=0` because `p_0<=p_x` and `q_0<=q_x`. QED

**Corollary 3.2 (explicit bound on `H`).** At any terminal positive contact of
R10-07/R10-03, with mark `H=ord_{E_0}(y)>=1` and `d_{E_0}>=1`,
```
1 <= H <= H d_{E_0} <= Delta_y = max(m q_x, n p_x) - max(m q_0, n p_0).  (3)
```

**Corollary 3.3 (a necessary mark that was not previously recorded).** If
`Delta_y=0`, i.e. if the maximum in `max(m q_x, n p_x)` is attained by a term
whose `x`-degree does NOT drop on the line `y=0`, then no divisor at infinity
has `ord_E(y)>0`, and **no terminal positive contact exists in the coordinate
`y`**. Equivalently: a terminal positive contact forces
```
m q_0 < m q_x   or   n p_0 < n p_x   at the maximising term,            (4)
```
i.e. the leading `x`-coefficient of `P` (or of `Q`, whichever realises the
maximum) VANISHES at `y=0`.

**Corollary 3.4 (genericity of the line).** For all but finitely many `b_0` the
same computation with `y` replaced by `y-b_0` gives `Delta_{y-b_0}=0`, because
`deg_x P(x,b_0)=p_x` and `deg_x Q(x,b_0)=q_x` off the zero sets of the two
leading coefficients. So the horizontal lines carrying a positive contact are
confined to the finitely many roots of those leading coefficients; the H9 chart
has already normalised one of them to `y=0`.

## 4. Why this is new and what it does not give

`03` Remark 2.3 showed that the existence of a `D_E>=1` dicritical is automatic
for every Keller pair, so the whole content of the H9 terminal state sits in the
mark `H>=1`. Theorem 3.1 is the first exact accounting of that mark, and
Corollary 3.2 the first bound on it. It does NOT exclude the contact: `Delta_y`
is a nonnegative integer that is generally positive, and (3) only confines `H`.
Its value is that `H` is now a bounded, computable invariant of the original
pair, so the H9 terminal state lives in a finite window, exactly as `08`
Corollary 5.2 does on the escape side.

Combined with `08` Corollary 5.2 (`1<=H_esc-R_esc<=mu-1` at an escape divisor)
and `05` Corollary 2.2 (`R-H=(m+n)D>=m+n` at a contact), all three of the
programme's boundary regimes are now numerically confined; section 5 completes
this into an explicit bounded box for every integer of the terminal interface.

## 5. The same budget in `x`, and a bounded box for the whole terminal state

**Theorem 5.1 (`x`-budget).** With the normalisation of section 1,
```
sum_{E : ord_E(x)<0} ( -ord_E(x) ) d_E = max( m deg_y Q , n deg_y P ),   (5)
sum_{E dicritical, ord_E(x)>0} ord_E(x) d_E
        = max(m deg_y Q, n deg_y P) - max(m deg_y Q(0,y), n deg_y P(0,y)). (6)
```
*Proof.* Identical to Lemma 2.1 and Theorem 3.1 with the roles of `x` and `y`
exchanged; the vertical line `{x=a'}` replaces `{y=a'}`. QED

**Corollary 5.2 (a bounded box for the H9 terminal state).** In the GGV/H6
standardisation the top vertex is `T=(U,V)`, so `top(P)=a x^{mU}y^{mV}` and
`top(Q)=b x^{nU}y^{nV}`; hence
```
deg_x P = mU,  deg_x Q = nU,  deg_y P = mV,  deg_y Q = nV,
max(m deg_x Q, n deg_x P) = mnU,   max(m deg_y Q, n deg_y P) = mnV.
```
At a terminal positive contact with chart `x=A(t)+z t^R`, `y=t^{-H}`,
`R* = deg A >= R`, `R-H=(m+n)D`, `D>=1`, `d_{E_0}>=1`:
```
1 <= H  <= mnU - max(m deg_x Q(x,0), n deg_x P(x,0))  <= mnU - m,      (7)
R* <= mnV,          so   R <= mnV,                                     (8)
1 <= D = (R-H)/(m+n) <= (mnV - 1)/(m+n).                               (9)
```
*Proof.* (7) is Corollary 3.2 with the displayed degrees, plus
`max(m deg_x Q(x,0), n deg_x P(x,0)) >= min(m,n) = m`, which holds because
`max(deg_x P(x,0), deg_x Q(x,0)) >= 1` by `08` Theorem 6.1. For (8): at the
contact `ord_{E_0}(x) = -R* < 0`, so `R* d_{E_0}` is one of the nonnegative
summands of (5), whence `R* <= mnV`. (9) follows from `H>=1` and `R<=mnV`. QED

**Remark 5.3.** Every integer of the H9 terminal interface is therefore bounded
explicitly by the corner data `(m,n,U,V)` of the original pair: `H`, `R`, `R*`,
`D`, and via `deg h=mE`, `deg k=nE` and `R-H=(m+n)D` also `E`. The terminal
state is confined to a FINITE set of integer tuples for each corner. That does
not make H9 finite, because the coefficient data `(h,k,A,...)` remains
continuous and the corner data is unbounded, but it removes the unbounded
integer search that the interface previously allowed, and it means any
counterexample-driven argument may assume these explicit inequalities.

## First gap

Corollary 3.2 bounds `H` but does not exclude `H>=1`. Excluding it is H9, and is
untouched here.

## Controls

- `P=x, Q=y`: `p_x=1, q_x=0`, and on `y=0`, `P(x,0)=x` (degree 1),
  `Q(x,0)=0` (degree 0), so `Delta_y = max(0,n)-max(0,n)=0`. Corollary 3.3
  predicts no positive contact, and indeed the unique dicritical at infinity has
  `ord(y)=-n<0`. PASS.
- `P=x, Q=y+x^2`: `p_x=1, q_x=2`; on `y=0`, `P(x,0)=x`, `Q(x,0)=x^2`, so
  `Delta_y=max(2m,n)-max(2m,n)=0`. PASS, and the pair is an automorphism.
- Lemma 2.1's middle equality is verified by explicit parametrisation of the
  generic fibre, `x-a=tau^m`, `Q-b=c^{1/m}tau^n`.
- The non-Keller and zero-Jacobian controls are outside the hypotheses
  (`03` Theorem 2.1 needs `kappa in C^*`).

## Checker

`check_r11_H_bound.py`: verifies Lemma 2.1's middle equality by explicit
parametrisation for several `(P,Q,m,n)`; verifies `Delta_y` for the automorphism
controls; verifies the sign `Delta_y>=0`; and verifies the whole identity (2)
for `P=x,Q=y` where the dicritical data is known exactly; and verifies the
`x`-budget (5)-(6) and the box (7)-(9) on the same fixtures.
