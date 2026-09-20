# Y1 actual nonproper source record: a quadratic normalization control

20 September 2026. **EXACT-COMPUTATION-SCOPED; source-faithful non-Keller
control.** This packet replaces the purely synthetic common-record fixture by
an explicit polynomial-plane map with a genuine finite normalization, a
retained divisor, a missing divisor, and an exact complement-cover record. It
is a stress test for the Y1/Y3/Y4/Y5 interfaces, not a Keller source and not a
JC2 obstruction.

## Literal source and target map

Take

\[
 F:X=\mathbf A^2_{x,y}\longrightarrow \mathbf A^2_{U,V},
 \qquad U=x,\qquad V=y+xy^2=y(1+xy).
\]

The Jacobian is

\[
 J(F)=1+2xy,
\]

so this is deliberately non-Keller. It is nevertheless quasi-finite: for
fixed \((U,V)\), the fibre equation is

\[
 U y^2+y-V=0,
\]

which has degree two when \(U\ne0\), and the unique point \(y=V\) when
\(U=0\).

The map is nonproper. With \(x=\varepsilon\) and
\(y=-\varepsilon^{-1}+c\),

\[
 U\to0,\qquad V=-c+\varepsilon c^2\to-c,
\]

so every finite point on the target line \(U=0\) is approached by a
source end that is absent from the affine fibre.

## Finite normalization and retained/missing divisors

Put \(W=xy\). Then

\[
 W^2+W=UV,
\]

and the finite normalization of \(\mathbf C[U,V]\) in the source function
field is

\[
 N=\mathbf C[U,V,W]/(W^2+W-UV).
\]

The surface \(Y=\operatorname{Spec}N\) is smooth: the three partials are
\(-V,-U,2W+1\), and their common zero does not lie on the equation. Since
\(N\) is finite and normal with the same function field as \(X\), it is the
normalization.

Over the nonproper target line \(U=0\),

\[
 W(W+1)=0.
\]

Thus there are two source-normalization divisors

\[
 R=(U,W)=(0,0),\qquad E=(U,W+1)=(0,0),
\]

with \(R\) retained and \(E\) missing. The affine source identifies with
\(Y\setminus E\): on \(U\ne0\), use \(y=W/U\), while on \(W+1\ne0\), use
\(y=V/(W+1)\). The two formulas agree by the normalization equation.

The target branch divisor is

\[
 B=(1+4UV)=0,
\]

because the discriminant of \(Uy^2+y-V\) is \(1+4UV\). Its retained source
ramification divisor is \(S=(1+2xy)=0\), and

\[
 1+4UV=(1+2xy)^2
\]

on the source.

## Exact complement cover and filling data

Remove \(U=0\) and \(B\) from the target. With \(T=4UV\),

\[
 Y_0=\mathbf A^2\setminus\bigl((U=0)\cup B\bigr)
 \cong \mathbf C^*\times(\mathbf C\setminus\{-1\}),
\]

so

\[
 \Gamma=\langle a,b\mid [a,b]=1\rangle.
\]

On the source complement use \(t=2xy\). Then

\[
 X_0=\mathbf A^2\setminus\bigl((x=0)\cup S\bigr)
 \cong \mathbf C^*\times(\mathbf C\setminus\{-1\}),
\qquad T=t(t+2).
\]

The restriction \(X_0\to Y_0\) is finite étale of degree two. If \(\alpha\)
and \(\beta\) are the source meridians around \(x=0\) and \(S), then

\[
 \alpha\mapsto a,\qquad \beta\mapsto b^2,qquad
 H=F_*\pi_1(X_0)=\langle a,b^2\rangle\subset\Gamma.
\]

The branch meridian \(b\) exchanges the two sheets; the nonproper-line
meridian \(a\) acts trivially. The retained source meridians over the two
components of the target divisor are \(\alpha\) and \(\beta\). Filling both
retained components gives

\[
 H_{\mathrm{fill}}=H/\langle\!\langle a,b^2\rangle\!\rangle=1.
\]

This is an important negative control: an actual missing divisor does not by
itself force a surviving filling quotient once all retained branch meridians
are filled.

## Trace, discriminant, and source cohomology blocks

The quadratic trace data are exact:

\[
 \operatorname{Tr}_{L/K}(1)=2,\qquad
 \operatorname{Tr}_{L/K}(W)=-1,
 \qquad
 \mathfrak D_{N/A}=(2W+1),
\]

with discriminant \(1+4UV\). On \(X_0\), the product torus represented by
\(d\log x\wedge d\log(t+1)\) spans the complement \(H^2\) class. After
filling the retained source divisors the full source is \(\mathbf A^2\), so
\(H^2(\mathbf A^2;\mathbf C)=0\). The packet records the class and its
filling death explicitly; it does not turn that death into a contradiction.

The coordinate traces expose the missing branch without any genericity
assumption:

\[
 \operatorname{Tr}(x)=2U,\qquad
 \operatorname{Tr}(y)=\operatorname{Tr}(W/U)=-\frac1U.
\]

Thus the lower coordinate trace has a simple pole exactly on the missing-value
line \(U=0\). This is a literal source control for the M1 trace/missing-branch
dichotomy; it is not a Keller regularity theorem.

## First unsupported bridge

This literal source record proves that the common-record schema can be
populated from one actual quasi-finite nonproper polynomial source, including
the missing/retained normalization geometry. It does **not** prove that a
Keller source has the same data, nor that the missing divisor and branch
meridians can be separated so as to leave a nontrivial quotient or a
nonbounding source class. The first open implication remains

\[
 \text{actual hypothetical Keller source}
 \Longrightarrow
 \text{a source-labelled record with a surviving global obstruction}.
\]

No JC2 conclusion follows.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/168-y1-actual-nonproper-record/check_y1_actual_nonproper_record.py
```

The checker derives the normalization equation, smoothness, missing-end path,
branch pullback, complement coordinates, cover degree/monodromy, filling
quotient, trace/codifferent identities, and the source-complement cohomology
control exactly.
