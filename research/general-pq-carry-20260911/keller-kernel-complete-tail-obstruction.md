# Keller-kernel obstruction to complete-tail descent

12 September 2026. AUTHOR-PROOF exact obstruction; evidence only. The
original unrestricted JC2 remains OPEN. This note does not construct a
Magnus branch or a plane Keller counterexample.

## 1. The exact blind spot of the Keller identity

Let \(R=\mathbb C[x,y]\), let \(P,Q\in R\) satisfy

\[
J(P,Q)=P_xQ_y-P_yQ_x=\kappa\in\mathbb C^*,
\]

and let \(E\supset\operatorname{Frac}(R)\) be any algebraic differential
extension containing

\[
\mathbb C(P).
\]

For \(h\in E\) algebraic over \(\mathbb C(P)\), the derivation

\[
\delta_P=P_x\partial_y-P_y\partial_x
\]

extends to \(E\) and satisfies \(\delta_P(h)=0\). Hence, with

\[
T=Q+h=B+S_-,\qquad B=Q,\quad S_-=h,
\]

one has the exact identity

\[
J(P,T)=\delta_P(T)=\delta_P(Q)=\kappa.                 \tag{1}
\]

Thus the Keller identity sees neither affine poles of (S_-) on the
auxiliary algebraic cover nor its failure to belong to the original plane
fraction field. A proposed implication from (1) to either regularity or
plane-field membership needs an additional invariant that is not merely the
Jacobian equation.

The statement is not a claim that the actual Magnus (S_-) is arbitrary.
It identifies the missing logical bridge: fixed Magnus origin, complete-tail
identification, source/Kummer character control, and original-plane descent
must be used in addition to (1).

## 2. Exact no-affine-pole control

Fix \(N\ge2\), \(1\le m<N\), and use the irreducible Kummer curve

\[
Y^N=x^N+1.
\]

Take the genuine polynomial plane Keller pair

\[
P=x,\qquad Q=y,
\]

and set

\[
B=y+x^m,
\qquad
S_-=Y^m-x^m,
\qquad
T=B+S_-=y+Y^m.
\]

The complete retained expression is regular on the whole affine Kummer
curve: \(Y^m\) is a polynomial in its coordinate ring. On the selected
infinity branch, with \(u=x^{-1}\),

\[
Y=x(1+u^N)^{1/N},
\]

and therefore

\[
S_-
=x^m\big((1+u^N)^{m/N}-1\big)
=\frac mN x^{m-N}+O(x^{m-2N}).                         \tag{2}
\]

Because \(m<N\), this is a strictly negative infinite Laurent tail. At
\(x=0\), the radicand has symbol \(1=1^N\); at infinity its leading symbol
is \(x^N\), also an \(N\)-th power. Nevertheless, for
\(\sigma(Y)=\zeta Y\), \(\zeta^N=1\),

\[
\sigma(T)-T=(\zeta^m-1)Y^m\ne0                       \tag{3}
\]

for a primitive \(\zeta\). Hence \(T\notin\mathbb C(x,y)\), despite
complete affine regularity, both endpoint power symbols, and the exact
Keller identity

\[
J(P,T)=\partial_y(y+Y^m)=1.                            \tag{4}
\]

The source action may be taken to be the identity in this control, so source
invariance does not repair the missing Kummer membership.

## 3. Exact affine-pole control

The two missing conclusions can first be separated inside the original
fraction field itself. Put

\[
S_-=(1-x)^{-1},\qquad T=y+S_-.
\]

Then \(T\in\operatorname{Frac}\mathbb C[x,y]\), and at infinity

\[
S_-=-\frac{u}{1-u}=-u-u^2-u^3-\cdots,                  \tag{5}
\]

but \(S_-\) has a simple affine pole at \(x=1\). Since \(P=x\),

\[
J(P,T)=\partial_yT=1.                                  \tag{6}
\]

Consequently, even plane-field membership does not imply affine-divisor
regularity.

There is also a combined pole/Kummer control. With the same \(N,m\), choose
\(M\ge1\) with \(NM>m\), and put

\[
S_- = \frac{Y^m}{(1-x^N)^M},
\qquad
T=y+S_-.
\]

At infinity,

\[
S_-
=(-1)^M x^{m-NM}
 (1+u^N)^{m/N}(1-u^N)^{-M}
=(-1)^M u^{NM-m}+O(u^{NM}),                  \tag{7}
\]

so \(S_-\) is again strictly negative at the selected infinity branch. It is
regular at \(x=0\), but has a pole of order \(M\) at every smooth point over
\(x^N=1\): there \(Y^N=2\), so \(Y^m\ne0\), while \(1-x^N\) has a simple
zero. The same deck action gives

\[
\sigma(T)-T=(\zeta^m-1)S_-\ne0,                         \tag{8}
\]

and (1) gives \(J(P,T)=1\) exactly. The rational pole control above shows
that the affine regularity failure does not depend on leaving the plane
fraction field; this Kummer variant additionally retains a nontrivial
character.

This separates the two missing premises:

* affine-divisor regularity can fail even when both endpoint expansions are
  regular and the Keller identity is exact;
* affine regularity, endpoint power symbols, and source invariance still do
  not imply membership in the original plane fraction field.

## 4. What the Keller identity does imply after plane-field membership

For an actual plane Keller pair, the generic-fiber noncompositeness theorem
gives

\[
\ker_{\mathbb C}\bigl(P_x\partial_y-P_y\partial_x:L\to L\bigr)
=\mathbb C(P),\qquad L=\mathbb C(x,y).                     \tag{9}
\]

Indeed, the kernel is the algebraic closure of \(\mathbb C(P)\) in \(L\),
and the established generic-fiber theorem says that this algebraic closure is
exactly \(\mathbb C(P)\). Therefore, if a candidate complete element has

\[
T\in L,\qquad J(P,T)=J(P,Q)=\kappa,                       \tag{10}
\]

then

\[
T-Q=h(P)\quad\text{for some }h\in\mathbb C(P).          \tag{11}
\]

This gives an exact denominator test. Write \(h=a/b\) in coprime
\(\mathbb C[P]\)-numerator/denominator form. If \(b\) is nonconstant, choose a
root \(c\) of \(b\). Since \(a(c)\ne0\), every irreducible component of the
nonempty divisor \(P-c=0\) is a pole of \(h(P)\), and hence of \(T\), because
\(Q\) is polynomial. Consequently

\[
T\text{ affine-regular}
\Longrightarrow h\in\mathbb C[P]
\Longrightarrow T\in\mathbb C[x,y].                    \tag{12}
\]

So, conditional on (10), affine regularity and polynomiality are not separate
deep conclusions. The genuinely missing global step is the earlier one:

\[
\boxed{\text{the complete formal/Kummer }T=B+S_-
       \text{ belongs to }L.}                            \tag{13}
\]

The Kummer controls above show why endpoint symbols and selected-sheet
regularity do not establish (13).

## 5. Scope, falsifiers, and non-claims

The controls are auxiliary Kummer covers over a genuine automorphic plane
base. They are not original-plane Keller counterexamples because \(T\) is
not asserted to be a polynomial coordinate, and they are not asserted to be
the fixed-Magnus expression for any residual JC2 branch. They falsify only
the shortcut

\[
\text{Keller identity + endpoint symbols + selected-sheet tail}
\Longrightarrow
\text{affine regularity and }T\in\operatorname{Frac}(R).
\]

They do not address the harder possibility that the exact fixed Magnus
functional form, all four inverse identities, both source characters, and
the full singular/zero-resultant geometry jointly force these properties.
Those are precisely additional hypotheses still required. In particular,
the controls do not discard singular components, zero-resultant components,
zero coefficients, or post-scalar tails.

The smallest exact positive bridge remains: identify the complete rational
element \(T=B+S_-\), prove every forbidden source/Kummer projection has no
affine or endpoint poles on the complete normalization, and then use the
explicit fixed-field condition. None of those premises follows from (1)
alone.
