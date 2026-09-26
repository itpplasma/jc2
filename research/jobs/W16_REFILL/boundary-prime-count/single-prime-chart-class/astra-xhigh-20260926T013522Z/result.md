# One missing prime: the exact class criterion and its missing hypothesis

26 September 2026. Worker 5.4, consumer `W16_SCOPE_ASSEMBLY`.
**AUTHOR-LEVEL; independent review required.** Base:
`8d79d4c75b1371c08145689836c485408e20c8ab`.

**Result: genuine scope narrowing with a uniform hostile control.** A singleton
boundary does not reduce the present proof obligations to “selected q=1 chart
or q>1.” The third branch `q=1,e>=3` remains open. In the actual normalization,
selected-chart entrance is equivalent to two precise divisor classes being
positive primitive generators. No reviewed input proves their primitivity.
The family below realizes every positive canonical multiple on a smooth,
one-boundary **finite normalization**, with an exact regular volume form.
Its explicitly located interior ramification prevents it from being Keller.
Thus the control tests the geometric implication, not the full Keller claim.

## Actual-source statement and proof

Keep one pair `P,Q in S=C[x,y]`, `J(P,Q)=kappa in C*`, its literal
`R=C[P,Q]`, `L=Frac(S)`, and the integral closure `A` of `R` in `L`.
Let `Y=Spec(A)`, `X=Spec(S)`, and assume `Y\X=M` is one actual missing
prime. Fix an admitted source frame and its BGV fibration/chart, with
`x=u^(-q)`, `y=u^(q+e)(c-beta(1/u))`. Here `e` is the actual normal
ramification index of `Y -> Spec(R)` at `M`; chart-to-normalizer normal
ramification is one. Let `C0` be the closure of the source line `x=0`.
No Kummer field is identified with `L`.

Then

```
Cl(Y) = Z[M],       [C0] = q[M],       [K_Y] = (e-1)[M].       (1)
```

The class group identity itself is known: BGV v1, printed p.9, footnote 4.
For completeness, restriction to `X` makes the boundary classes generate
`Cl(Y)` since `Cl(X)=0`. A relation `div_Y(f)=aM` would restrict to a
zero divisor on `X`. Normality of `S` puts both `f` and `f^(-1)` in `S`,
so `f in C*` and `a=0`. This also proves freeness for all actual primes,
without requiring nonnegative coefficients. Next,
`div_Y(x)=C0-qM`, which proves the second equality. For the third, the
rational form `dx wedge dy` has no divisor on `X`. The admitted chart gives
`dx wedge dy=-q*u^(e-1) du wedge dc`; its map to `Y` is generically
unramified normally, so the order at `M` is `e-1`. Equivalently this is
the tame different formula for `dP wedge dQ=kappa dx wedge dy`.
Possible isolated quotient points do not change a Weil divisor.

The reviewed nonzero-different argument gives `e>=2` when `r=1`: a
nontrivial finite cover of the characteristic-zero target plane cannot be
unramified everywhere, and all ramification divisors lie outside `X`.
Consequently, in the **fixed admitted frame**,

```
q=1,e=2  <=>  [C0]=[M] and [K_Y]=[M].                         (2)
```

These are positive primitivity tests in the marked group `Z[M]`.
The reviewed beta-residue theorem then removes the quadratic beta
coefficient; lawful source shear and scaling give `beta(w)=w`.
Conversely that selected chart has the two classes in (2).
For an existential choice of frame, the first equality must hold for an
actual coordinate line in a lawful frame; an arbitrary divisor of class
`[M]` does not supply that coordinate.

This separates three remaining possibilities:

* `[C0]=[M]`, `[K_Y]=[M]`: selected chart, whose coefficient consumer is
  still conditional and unresolved in its retained profiles.
* `[C0]=[M]`, `[K_Y]=k[M]`, `k>=2`: `q=1,e=k+1>=3`.
* `[C0]=q[M]`, `q>1`: the source/cover distinction remains necessary,
  irrespective of canonical primitivity.

The reviewed Moskowicz terminal adapter changes outputs by target
automorphisms. Those preserve `R`, `A`, `M`, the source frame and both
classes in (1). Its `G>=3` conclusion therefore does not change these
branches; it supplies no proof of either equality in (2).

## Uniform finite-normalization control

For each integer `n>=3`, use one unchanged polynomial source pair

```
S_n=C[x,y],     P_n=y,     Q_n=c=x^n*y+x,
R_n=C[P_n,Q_n], L_n=C(x,y).
```

Define `Y_n` inside `Spec(R_n) x P1_[X:W]` by

```
P_n*X^n + X*W^(n-1) - Q_n*W^n = 0.                          (3)
```

Its two projective charts are exactly

```
U=Spec C[x,y],                 c=x^n*y+x,
V=Spec C[u,c],                 y=u^n*c-u^(n-1),
U intersect V: x=1/u.
```

Thus `Y_n` is smooth and integral, and `Y_n\U=M={u=0} ~= A1_c`.
Projection in (3) is proper and has finite fibres: its homogeneous
polynomial is never identically zero, since the coefficient of
`X*W^(n-1)` is one. Hence the projection is finite. It has degree `n`
and the same function field `L_n`; therefore `Y_n` is precisely the
normalization of the literal `R_n` in `L_n`, and is affine.

Here is an algebraic certificate of finiteness, independent of properness.
Put `a_j=x^j*y`, `1<=j<=n-1`. Its coordinate ring is the free `R_n`-module

```
B_n = R_n*1 + sum_(j=1)^(n-1) R_n*a_j,
a_i*a_j = y*a_(i+j)                 if i+j<n,
          y*c-a_1                   if i+j=n,
          c*a_(i+j-n)-a_(i+j-n+1)   if i+j>n.                (4)
```

Independence follows from the degree-n extension `C(y,x)/C(y,c)`.
For identification with (3), put `a=a_(n-1)`, `h=1+a`.
The opens `D(h),D(a)` cover `Spec(B_n)`. On `D(h)`, `x=c/h` gives
`B_n[h^-1]=C[x,y,h^-1]`. On `D(a)`, `u=a_(n-2)/a` gives
`B_n[a^-1]=C[u,c,(uc-1)^-1]`, since `a=uc-1` and
`a_j=u^(n-1-j)(uc-1)`. These are the same charts of (3).

The fibration with base coordinate `x` has reduced infinity fibre `M`.
The transition has the geometric parameters

```
r=1, q=1, e=n-1, beta(w)=w,
Cl(Y_n)=Pic(Y_n)=Z[M],   [C0]=[M],   [K_Y_n]=(n-2)[M].        (5)
```

Smoothness does not even fix the supplied fibration multiplicity. On this
same surface, for any `m>=1`, the lawful source frame
`(x',y')=(y+x^m,x)` has inverse `(x,y)=(y',x'-(y')^m)` and determinant
`-1`. Keep the identical functions `P_n,Q_n` under that substitution.
Then `x'=u^(-m)(1-u^(m+n-1)+c*u^(m+n))` has pole order `m` at every
point of `M`. It defines an A1-fibration whose infinity fibre is `mM`;
the finite fibres are the source lines `y=a-x^m`. Thus its multiplicity
is `q'=m`, while `R_n`, `Y_n`, `M` and `e=n-1` are unchanged.
In particular the nonprimitive canonical class for `n>=4` cannot be
made primitive by changing source frame.

The finite map has normal index `n-1` at `M`, because
`y=u^(n-1)(uc-1)` and `c` is unchanged. The beta interior condition
holds, and `b_e=0` for every `n>=3`. The retained line `x=0` remains in
`U` and the source Jacobian equals `-1` on it. No endpoint is removed.

The source volume and a **global regular primitive** are

```
omega=dx wedge dy=-u^(n-2) du wedge dc,
alpha=x dy=n*u^(n-2)*c du + u^(n-1) dc -(n-1)*u^(n-3) du,
d alpha=omega.                                               (6)
```

All displayed coefficients are regular for `n>=3`. Thus even adding
regularity and exactness of the source volume to smoothness, `r=1`,
normalization finiteness and `q=1` leaves **every** positive coefficient
of `[M]` in the canonical class possible. For `n>=4`, it is imprimitive.

The missing Keller hypothesis is explicit, not suppressed:

```
J_(x,y)(P_n,Q_n)=-(n*x^(n-1)*y+1),
H={n*x^(n-1)*y+1=0} ~= G_m,
div_Y(dP_n wedge dQ_n)=(n-2)M+H.                             (7)
```

On `V`, `H={n*u*c-(n-1)=0}`; hence it is disjoint from `M`.
It is a principal divisor on `Y_n`, cut out by `n*a_(n-1)+1`.
In particular, `[H]=0`, so the **ramification class** is still exactly
`(e-1)[M]`, although the ramification support meets the source.
Passing from the full different to its divisor class loses this defect.
The finite-module trace discriminant in the basis (4) is, up to a
nonzero constant,

```
y^(n-2) * (n^n*y*c^(n-1) + (n-1)^(n-1)).                    (8)
```

For example, derive (8) from `y*T^n+T-c`: switching from
`1,x,...,x^(n-1)` to the basis (4) multiplies the determinant of the
trace pairing by `y^(2n-2)`, cancelling the monic-polynomial denominator.
The second factor is the image of `H`; it cannot be discarded.

This is not a Keller pair and does not satisfy the Moskowicz terminal
source hypotheses. Its nonconstant Jacobian is exactly why it is a
hostile control, not a counterexample to (2) or to any source theorem.

## Applicability, first gap, and next discriminator

The published geometric input is BGV, arXiv:2609.05746v1,
printed p.9 footnote 4, Theorem 11.2 pp.52–55 and Corollary 11.4 p.55.
The local PDF was inspected at the theorem statement and proof opening
(pp.52–53); the local extracted text was read for the corollary and
footnote. [Primary source](https://arxiv.org/abs/2609.05746v1).
Theorem 11.2 assumes a connected affine **normal** surface, not a smooth
surface. It gives `q=1` iff the supplied fibration is an affine-line bundle;
it does not give `q=1` from smoothness, nor `e=2` from `r=1`.

The existing reviewed source-open ideal theorem already defeats the
principal-open shortcut: if `X=D_Y(f)`, then `f` is a unit on `A2`,
so `f in C*` and the boundary is empty. Likewise, `M` being Cartier
(which happens throughout the smooth family above) is not `M` being
principal. These old conclusions are not counted as new mathematics.

**First gap:** derive the two primitivity conditions (2) from this same
Keller pair, or exclude the actual `q=1,e>=3` branch by another complete
argument. No theorem read here supplies that step. Smoothness, class
rank one, canonical-effectivity and a global primitive do not supply it.

**Surviving suffix:** if (2) is proved in a lawful source frame, the reviewed
beta-residue adapter gives the selected chart, and all reviewed selected
coefficient consequences survive. Those consequences still do not close
their remaining nonzero-J systems. The arbitrary-q reciprocal-integrality
consumer and source-degree terminal adapter survive unchanged.

**Strongest next discriminator:** produce an actual-source reason that
`[K_Y]` is primitive when `[C0]` is primitive, or prove the full different
cannot be supported only on `M` for `q=1,e>=3`. Any proposed class-only
proof must distinguish the entire family (3), despite `[H]=0`.
This changes the next action from a principal-open/smoothness/class-rank
criterion to a source-specific statement retaining ramification support.
No interior coefficient elimination was attempted; that work belongs to
lead 3. Suggested transfer: give (3)–(8) to the normalization/Fitting and
global-primitive profiles as one coherent hostile control, and retain
`q=1,e>=3` explicitly in source-coverage assembly.

`oracle.py` computes trace discriminants from the finite multiplication
tables, independently of the Jacobian calculation, for `2<=n<=6`.
The n=2 case checks the pole in the proposed primitive; n=3 checks the
selected exponent and n>=4 the outside cases. These bounded exact checks
verify examples, not the universal proof above. Exact input/result hashes
and the result patch digest are in `freeze.json`; no shared state changed.
