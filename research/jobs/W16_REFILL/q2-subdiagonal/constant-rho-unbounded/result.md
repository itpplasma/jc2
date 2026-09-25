# Constant-rho residual: exact line-jet control and remaining bridge

25 September 2026. This packet treats only an actually admitted chart with
`q=2,e=1,beta(w)=w^2`, and the terminal source profile

```text
p=dh, s=dk, gcd(h,k)=1, h,k>=2, d>=3,
rho(X)=rho_0 in C*, R=0, gcd(d,0)=d.
```

The conclusion is a scoped no-go for a proposed line-restriction argument:
the exact all-row membership predicate places no restriction on the source
line `X=0` or on its first normal jets. The line restriction of the source
Jacobian can even be made the prescribed nonzero constant while preserving
those data in membership-compatible coefficient arrays. This does not solve
the later full source-Jacobian equations.

## Exact source-degree theorem applied literally

The reviewed source-degree terminal adapter gives, for every actual admitted
chart, `p=dh`, `s=dk`, coprime `h,k>=2`, and common leading coefficients
`alpha*rho^h`, `gamma*rho^k`. In its separate `R=0` case it sets
`G=gcd(d,0)=d`; if `d=1` or `2`, precomposition by
`(x,y)->(x,y+x^L)` for a sufficiently large prime `L` and Moskowicz Theorem
1.1 force the source pair to be an automorphism, contrary to an admitted
chart. Thus `d>=3` and `G=d>=3`. This is a source-coordinate conclusion;
it does not replace `d` by a chart quotient order or identify
`K_source=C(w^2,y)` with `K_cover=C(w,y)`.

The reviewed q=2 all-row degree theorem excludes `R>d` and `R=d` with odd
`d`. It leaves `R<d`, including `R=0`, and `R=d` with even `d`. Its leading
weight test has no additional force here: the leading monomials have weights
`-dh` and `-dk`, both nonpositive.

## Exact all-row behavior on `X=0`

For `F(X,Y)=sum c_(a,j) X^a Y^j`, the exact membership criterion is that
for every positive integer `nu`,

```text
C_(nu,F)(z)=sum_(2a-j=nu) c_(a,j) z^j
is divisible by (z+1)^ceil(nu/2).
```

Terms of `F(0,Y)` all have `a=0`, hence weight `nu=-j<=0`; they are entirely
unconstrained. The coefficient of `X` is also unrestricted after completing
its two low-degree terms within their weight blocks. Precisely, given any
polynomials `f_0(Y),f_1(Y)` with `deg f_0<=D` and `deg f_1<=D`, one can
extend `f_0+Xf_1` by terms of `X`-degree at least two to a polynomial of
Y-degree at most `D` satisfying every membership row, provided `D>=3`:

* terms `X Y^j` with `j>=2` have nonpositive weight and need no completion;
* a term `c X` (weight 2) is completed by `-c X^2Y^2`, giving weight
  polynomial `c(1-z^2)`;
* a term `c XY` (weight 1) is completed by `-c X^2Y^3`, giving weight
  polynomial `c(z-z^3)`.

Both displayed weight polynomials have the required factors (`z^2-1`),
and all other weight blocks are zero or nonpositive. The completion does not
change either `F(0,Y)` or `F_X(0,Y)`. Since `p,s>=d*2>=6`, this applies to
both outputs and their prescribed line degrees. In particular, membership
does not force either restriction to be constant or affine.

## The line Jacobian is not obstructed by membership

Write the line jets as `P_0=P(0,Y)`, `Q_0=Q(0,Y)`,
`P_1=P_X(0,Y)`, `Q_1=Q_X(0,Y)`. The source Jacobian restricted to the line is

```text
P_1 Q_0' - P_0' Q_1.
```

There are line jets of the stipulated degrees for which this is any prescribed
constant `kappa!=0`. Set `P_0=Y^p+Y` and `Q_0=Y^s`. Then
`gcd(P_0',Q_0')=1`, because `Q_0'=sY^(s-1)` and
`P_0'=pY^(p-1)+1` are coprime. The polynomial Euclidean algorithm supplies such a Bézout identity with
`deg A < deg P_0'` and `deg B < deg Q_0'`; these bounds fit the respective
output degrees. Taking `P_1=A`, `Q_1=-B` yields
`P_1Q_0'-P_0'Q_1=kappa`. The preceding weight-block completion extends each
pair of jets to coefficient arrays satisfying every q=2 membership row, and
the leading coefficients remain the required nonzero constants.

This is a compatible control only for the line jets and membership predicates.
It is not asserted to satisfy the higher-X source-Jacobian coefficients,
and is not an actual Keller pair or admitted chart realization. It shows
that all-row membership plus the constant leading coefficients cannot by
themselves force an affine/constant source-line restriction or contradict
the Jacobian after restriction to `X=0`.

## First remaining bridge

Any exclusion of this constant-rho branch must couple later source-Jacobian
rows (the coefficients involving positive powers of `X`) to the full weight
blocks, or invoke additional actual-source information. The line restriction
and its first normal jets are free enough to pass the nonzero-constant
Jacobian test. The exact unresolved predicate remains the existence or
impossibility of full coefficient arrays with all q=2 membership rows and
`P_XQ_Y-P_YQ_X=kappa` for the same pair.

No chart-admission theorem, q=1 consumer, rational normalization of the
pure-beta orbit, or W16/JC2 conclusion is claimed.

## Input scope

This packet uses the reviewed results
`research/jobs/W16/uniform-chart-exact-j/source-degree-terminal-adapter-20260925/result.md`,
`research/jobs/W16/q2-weight-degree-family-20260925/result.md`, and
`research/jobs/W16/q2-exact-all-rows-20260925/result.md`, together with the
exact terminal-interface control in
`research/jobs/W16/q2-weight-residual-control-20260925/result.md`.
