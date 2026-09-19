# SC-3 field traces of the supplied Kulikov sections

19 September 2026. This note is an exact instance replay of the three
regular source coefficients \(b_i\) in packet 07. It computes their field
traces for the displayed quadratic net and records the first target-pole
divisor. It does not promote the Kulikov negative control to a source-uniform
Jacobian obstruction.

## Claim and input

Use the packet-07 quadratic net

\[
 Q_i=3X_i^2-X_1X_2-X_1X_3-X_2X_3,
 \qquad q=Q_1+2Q_2+3Q_3,
\]

with target coordinates \(U=Q_1/q\), \(V=Q_2/q\), and the ramification cubic
\[
r=X_1^2X_2+X_1^2X_3+X_1X_2^2-6X_1X_2X_3
  +X_1X_3^2+X_2^2X_3+X_2X_3^2.
\]
On \(X_3=1\), write \(a=x-1\), \(b=y-1\), and on the dense chart
\(a\ne0\) put \(t=b/a\). The packet sections are
\[
b_1=\frac{a^2q^2}{r^2},\qquad
b_2=\frac{abq^2}{r^2},\qquad
b_3=\frac{b^2q^2}{r^2}.
\]

The input packet is frozen at SHA-256
`7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415`.

## Exact cubic quotient

Set
\[
s=1-2t+2t^2,\qquad r_0=2-2t+2t^2,
\]
and
\[
\begin{aligned}
A_1&=3-t-3Us,&B_1&=4-2t+6U,\\
A_2&=3t^2-t-3Vs,&B_2&=-2+4t+6V.
\end{aligned}
\]
After removing the base-point factor \(a\), the two target equations are
\(A_1a+B_1=0\) and \(A_2a+B_2=0\). Hence \(a=-B_1/A_1\) and \(t\) lies on
\(C=B_1A_2-B_2A_1=0\). Its leading coefficient is
\[
6L,\qquad L=4U+2V-1,
\]
so the generic quotient is the cubic field
\(K[t]/(g)\), where \(K=\mathbb Q(U,V)\) and \(g=C/(6L)\) is monic.

With \(N=-B_1\), \(D_1=A_1\), define
\[
N_0=Ns-2D_1,
\qquad D_0=D_1r_0+N(t+t^2).
\]
The three sections reduce in this quotient to
\[
b_i=\frac{9t^{i-1}N_0^2}{D_0^2},\qquad i=1,2,3.
\]
The checker computes multiplication by each reduced element in the basis
\(1,t,t^2\), so the following are field traces, not numerical root sums.

## Trace result

Put
\[
\begin{aligned}
\Delta(U,V)={}&U^4+8U^3V-2U^3+24U^2V^2-6U^2V+U^2\\
&+8UV^3-2UV+4V^4-4V^3+V^2.
\end{aligned}
\]
The exact formulas are
\[
\boxed{\operatorname{Tr}(b_1)=
\frac{18U(U+2V-1)}{\Delta}},
\]
\[
\boxed{\operatorname{Tr}(b_2)=
\frac{9(U^2+6UV-U+2V^2-V)}{\Delta}},
\]
\[
\boxed{\operatorname{Tr}(b_3)=
\frac{18V(U+2V-1)}{\Delta}}.
\]

The cubic discriminant is
\[
\operatorname{Disc}_t(g)=-\frac{243\,\Delta}{(4U+2V-1)^4}.
\]
The checker verifies that \(\Delta\) is irreducible and squarefree over
\(\mathbb Q\), and that each displayed numerator is coprime to \(\Delta\). Thus
all three generic field traces are nonzero and each has a genuine simple pole
along the same target discriminant/pole divisor. Four independent rational
specializations reproduce the symbolic formulas exactly.

## Mathematical meaning and boundary

This closes the finite SC-3 task at the level of the actual field trace:
none of the three supplied nonzero source sections is killed as a field
element by trace, and the target pole is explicit. It sharpens the next
question from “could trace kill the class?” to “does the rational target
2-form with this explicit simple pole represent a nonzero class in the target
complement?”

The latter is **not** asserted here. A nonzero field trace and a genuine pole
do not alone prove nonzero target de Rham trace class; cancellation by a
rational primitive still requires a separate residue/cohomology argument.
The calculation is for one displayed quadratic-net/Kulikov instance only. It
does not prove that the source is \(\mathbb A^2\), does not construct a
polynomial Keller counterexample, and gives no unrestricted JC2 conclusion.

## Verification

Run:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/08-sc3-trace-replay/check_sc3_trace.py
```

The exact checker is
`cc733e13faddd9aef48f7e65508cb2e3c6d4c715fede80fcce0b9ddd62dd831e` before
the final review/integration pass. Its receipt is
`sc3-trace-replay.json` in this directory.
