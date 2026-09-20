# Audit and repair of the proposed universal proper-power residual exclusion

20 September 2026. **AUTHOR-AUDIT / PARTIAL POSITIVE RESULT.**
Base inspected: `main@a1d16ba9707cd6194866ea7b754caf6dc49e6377`.

The proposed theorem claiming universal non-existence of polynomial solutions to

[
A^{r-1}J!left(A,rV-eta sA^{s-r}Uight)+J(U,V)=1
	ag{R}
]

is not proved by the supplied argument. The exact residual identity is correct,
and one branch of the proof is valid after restoring the positive-weight
hypothesis. The nontrivial branch contains several unsupported implications.

No JC2 conclusion is promoted.

## 1. Exact scope

Fix a hyperbolic grading
[
w(x)=-a,qquad w(y)=b,qquad a,b>0,quad(a,b)=1,
]
and put
[
sigma=b-a.
]

Let (Ainmathbf C[x,y]) be homogeneous of **positive** weight
[
d=w(A)>0,
]
primitive in the sense that it is not a proper polynomial power up to scalar.

Let
[
1<r<s,qquad(r,s)=1,
]
and
[
P=A^r+U,qquad Q=eta A^s+V,qquad etainmathbf C^	imes,
]
with
[
u:=deg_w U<rd,qquad v:=deg_w V<sd.
]

Then (J(P,Q)=1) is exactly equivalent to (R), where
[
W:=rV-eta sA^{s-r}U.
]

The positivity (d>0) is essential for the centralizer statement used below.
At weight zero a primitive polynomial such as a nontrivial
(f(x^by^a)) need not have centralizer (mathbf C[A]).

## 2. Polynomial centralizer at positive weight

Under the scope above,
[
ker D_A=mathbf C[A],
qquad D_A:=J(A,-).
]

Indeed decompose an arbitrary polynomial into homogeneous pieces. Each piece
commutes with (A) separately. The positive-weight homogeneous centralizer
theorem on current main says every nonconstant commuting homogeneous piece is
a scalar power of (A); the weight-zero piece is constant.

This justifies the kernel statement in the positive maximal-weight sector.

## 3. Case (J(U,V)=1) is genuinely impossible

Assume
[
J(U,V)=1.
]
Then (R) gives
[
D_A(W)=0,
]
so
[
W=phi(A)
]
for some (phiinmathbf C[T]).

Thus
[
rV=eta sA^{s-r}U+phi(A).
]
Taking (J(U,-)),
[
r=
left[
eta s(s-r)A^{s-r-1}U+phi'(A)
ight]J(U,A).
]

Both factors are polynomials and their product is a nonzero scalar. Hence
[
J(U,A)inmathbf C^	imes.
]

Therefore (A) has a polynomial Jacobian mate. The hyperbolic no-mate theorem
forces (A) to be a scalar coordinate, contrary to the non-coordinate
proper-power survivor.

So:

[
oxed{
J(U,V)=1	ext{ cannot occur for a primitive non-coordinate }A.
}
]

This part of the proposed proof is valid at the stated positive-weight scope.

## 4. First fatal defect in Case B: the leading-weight identity is wrong

Assume now
[
J(U,V)
e1.
]

The draft asserted immediately
[
operatorname{in}_w J(U,V)
=
-A^{r-1}D_A(W_0).
	ag{F}
]

This does not follow from (R). The constant (1) has weight zero, so the
leading term of the right-hand side
[
J(U,V)=1-A^{r-1}D_A(W)
]
depends on the sign of the highest weight of
(A^{r-1}D_A(W)). It may be the constant, the Hamiltonian term, or a
weight-zero cancellation. Equation (F) requires an additional degree
comparison.

More importantly, when the raw highest term of (W) is present, the correct
degree comparison gives a different conclusion: that term must commute with
(A).

## 5. Centralizer-peeling lemma

Let
[
m=deg_w W
]
and let (W_m) be its highest homogeneous component.

The highest possible weight of
[
A^{r-1}D_A(W_m)
]
is
[
	heta=rd+m-sigma.
	ag{5.1}
]

Also
[
deg_w J(U,V)le u+v-sigma.
	ag{5.2}
]

Suppose first that no cancellation lowers the raw top of (W), so
[
m=max{v,(s-r)d+u}.
]

### Strict (V)-dominance

If
[
v>(s-r)d+u,
]
then (W_m=rV_v), and
[
	heta-(u+v-sigma)=rd-u>0.
]
Thus the Hamiltonian term has strictly higher weight than every possible term
of (J(U,V)).

If (	heta<0), the entire left side of (R) has negative maximal weight and
cannot equal (1). If (	heta=0), its weight-zero contribution is divisible
by (A^{r-1}), hence cannot equal the nonzero scalar (1). If (	heta>0),
its top must vanish.

In every possible solution,
[
D_A(V_v)=0,
]
hence
[
V_v=gamma A^k.
]

### Strict (A^{s-r}U)-dominance

If
[
v<(s-r)d+u,
]
the same comparison gives
[
D_A(U_u)=0,
]
so
[
U_u=gamma A^k.
]

### Tied raw top

If
[
v=(s-r)d+u,
]
then
[
W_m=rV_v-eta sA^{s-r}U_u.
]
Again
[
	heta-(u+v-sigma)=rd-u>0.
]
Therefore
[
D_A(W_m)=0,
]
and hence
[
W_m=gamma A^k.
]

Thus:

[
oxed{
	ext{every uncancelled raw highest component of }W
	ext{ lies in }mathbf C[A].
}
	ag{5.3}
]

This is a genuine finite structural restriction.

## 6. Finite centralizer peeling

Starting with (W), repeatedly remove its highest homogeneous component when
that component lies in (mathbf C[A]). This is a finite operation because
(W) is a polynomial.

This peeling is an algebraic analysis of (W); it is **not** automatically a
legal target shear. A term (cA^k) can be removed through a polynomial power
of (P) only when (rmid k), and analogously through (Q) only at the
corresponding integral exponent. The forbidden fractional-power step is
exactly the proper-power obstruction.

Let (widetilde W) be the first remaining noncentral homogeneous part, if
one exists, of weight (widetilde m).

Then its Hamiltonian contribution can no longer sit strictly above both the
constant and (J(U,V)). Therefore any solution must satisfy the terminal
degree inequality
[
rd+widetilde m-sigma
le
max{0,deg_w J(U,V)}
le
max{0,u+v-sigma}.
	ag{6.1}
]

In the positive terminal-balance case this gives
[
oxed{
widetilde mle u+v-rd.
}
	ag{6.2}
]

So the noncentral part of (W) must drop by at least the gap from (u) to
the forbidden leading weight (rd). This is substantially sharper than the
raw residual equation.

The open problem is to turn this finite central peeling plus coprimality into
a legal Euclidean/approximate-root descent or a contradiction.

## 7. Second fatal defect: zero Jacobian of (U_0,V_0) does not put them in
(mathbf C[A])

The proposed Subcase B2 said
[
J(U_0,V_0)=0
Longrightarrow
U_0,V_0inmathbf C[A].
]

This is false.

It only implies that (U_0,V_0) have a common homogeneous generator (B):
[
U_0=mu B^p,qquad V_0=
u B^q
]
at nonzero weights. There is no reason for (B=A) without an additional
relation from (R).

Therefore the claimed downward induction forcing every component of (U,V)
into (mathbf C[A]) does not start.

## 8. Third defect: the proposed commuting combinations are not homogeneous

For example, in the raw (V)-dominant branch the draft rewrites an equality
as a vanishing Jacobian involving
[
U_0+A^r
]
(or in the draft, with an incorrect extra factor (r)) and (V_0), then
applies a homogeneous centralizer argument.

But
[
w(U_0)<rd=w(A^r),
]
so
[
U_0+A^r
]
is not homogeneous. The homogeneous centralizer theorem cannot be applied to
that sum.

The correct conclusion in this regime is Section 5:
the higher Hamiltonian contribution must vanish first, giving
(D_A(V_0)=0).

## 9. Monomial terminal model: necessary cokernel conditions do not force
(mathbf C[A])

For
[
A=H=x^uy^v,
]
[
D_H(x^iy^j)
=
(uj-vi)x^{i+u-1}y^{j+v-1}.
]
Hence
[
H^{r-1}operatorname{Im}D_H
]
is supported in
[
age ru-1,qquad bge rv-1,
]
with zero coefficient on the resonant line
[
u(b+1)=v(a+1).
]

These give useful necessary coefficient conditions on (J(U,V)-1), but they
do not imply
[
J(U,V)inmathbf C[H].
]

A simple Jacobian control already shows the logical gap. Take
[
U=x,qquad
V=y+x^M y^N
]
with
[
Mge ru-1,qquad N-1ge rv-1,
]
chosen off the resonance line. Then
[
J(U,V)=1+N x^M y^{N-1}.
]
Its nonconstant term lies entirely in the allowed northeast, nonresonant
support, yet (J(U,V)
otinmathbf C[H]) in general.

This pair is not asserted to solve (R); it falsifies only the claimed
inference from the boundary/resonance coefficient conditions to
(mathbf C[H]).

## 10. Exact surviving frontier

The universal proper-power theorem remains OPEN.

The strongest valid package is now:

1. the exact residual identity (R);
2. complete exclusion of the branch (J(U,V)=1);
3. finite centralizer peeling of every uncancelled raw top of (W);
4. the terminal weight bound (6.1)--(6.2);
5. the exact monomial image/resonance description;
6. the already-known failure of single elementary target shears in the
   coprime sector.

A terminal proof must control what happens after the central pieces of (W)
are peeled, especially when a new common generator (B
e A) appears among
the leading parts of (U,V).

A promising invariant is therefore the **generator graph**
[
Aightsquigarrow B_1ightsquigarrow B_2ightsquigarrowcdots
]
created by successive homogeneous Jacobian-zero pairs. Finite support and the
strict terminal weight drop may force this graph either to return to (A)
with an integral exponent (legal shear) or to produce a homogeneous mate.

**Verdict:** Case A closed; Case B proof rejected; centralizer-peeling
reduction is the new exact proper-power frontier.
