# H9 root defect versus the finite-place different: an exact sign bridge

2026-09-16. **R11 AUTHOR DERIVATION; independent review pending.**
No H9/H10/JC2 promotion is claimed.

Decision: **PIVOT WITH A SHARPER TARGET.** The existing positive-defect H9 descent is intrinsically a pole-place descent. Finite-value ramification lives on the opposite, negative-defect side and therefore requires a genuinely place-preserving negative-defect mechanism.

## 1. Local state

Take an actual common-power H9 state before any root switch. In the notation of the radial boundary theorem, near a selected root `delta=0` the top rows are

\[
F=\lambda\,\delta^{mE}t^{mW}+\cdots,
\qquad
G=\mu\,\delta^{nE}t^{nW}+\cdots,                       \tag{1}
\]

with `E,W>=1`, and the exact source is

\[
J_{\delta,t}(F,G)=C t^p,\qquad C\ne0.                   \tag{2}
\]

Write

\[
Z=(p+1)E-W.                                              \tag{3}
\]

Let `s` be a normalized parameter of the SAME generic-`P` place represented by this root, with

\[
\operatorname{ord}_s(t)=-b<0,
\qquad
\operatorname{ord}_s(\delta)=a>0.                       \tag{4}
\]

For a branch on which `F` has a finite nonzero generic value, the leading common-power balance in (1) forces

\[
aE=bW.                                                   \tag{5}
\]

This is the actual-place balancing relation; it is not a choice of a different coefficient root.

## 2. Exact signed source index

The placewise source index of R10-05 is

\[
j_s=-\operatorname{ord}_s(F_\delta)-b(p+1).             \tag{6}
\]

From (1) and (5),

\[
\operatorname{ord}_s(F_\delta)
 =a(mE-1)-bmW
 =-a.                                                     \tag{7}
\]

Therefore

\[
\begin{aligned}
j_s
 &=a-b(p+1)\\
 &=b\left({W\over E}-(p+1)\right)\\
 &=-{b\over E}Z.
\end{aligned}                                             \tag{8}
\]

Hence the exact sign bridge is

\[
\boxed{j_s=-{b\over E}Z.}                                \tag{9}
\]

Because `b,E>0`,

\[
\boxed{
 j_s>0 \Longleftrightarrow Z<0,
 \qquad
 j_s<0 \Longleftrightarrow Z>0.}                         \tag{10}
\]

By the independently derived R10-05 differential sign theorem, `j_s>0` means `Q` is finite at this boundary place, while `j_s<0` means `Q` has a pole. Thus:

> **Finite-value boundary places are exactly negative-defect selected roots; positive-defect selected roots are pole places, at the common-power interface.**

The equality `Z=0` is excluded because `j_s=0` is impossible for a nonconstant meromorphic `Q` with nonzero exact differential source.

## 3. Local different length in H9 variables

Suppose the selected chart place lies over an original generic-fibre place with chart ramification index `ell_chart`. R10-05 gives, in the finite-value case,

\[
e_s(Q)=j_s/\ell_{\rm chart}.                            \tag{11}
\]

The local length of the normalization different is

\[
\operatorname{length}_s\Omega_{N_K/K[Q]}=e_s(Q)-1.      \tag{12}
\]

Combining (9)--(12), every finite-value negative-defect root satisfies

\[
\boxed{
\operatorname{length}_s\operatorname{Diff}(P,Q)
 =-{bZ\over E\ell_{\rm chart}}-1.}                       \tag{13}
\]

Thus the H9 root defect and the integral different are not merely analogous local quantities: after the exact cover correction, the negative defect measures one plus the local different length.

## 4. Why the existing R10-03 descent cannot prove Diff=0 placewise

R10-03's induction state requires

\[
Z>0.                                                       \tag{14}
\]

If the initially selected root has `Z<=0`, section 3 of that proof establishes existence of a DIFFERENT nonzero root with positive defect and explicitly allows a one-time root switch. Equation (10) shows what that switch does geometrically:

```text
finite-value place (Z<0, j_s>0)
        -- root switch -->
pole place (Z>0, j_s<0).
```

Subsequent radial adapters preserve the signed index only when they follow the same valuation. The root switch is therefore exactly the point at which the finite-value place is abandoned. The final positive contact has `j_s=-nD<0`, consistently remaining a pole place.

This gives an independent conceptual explanation of the R10-05 warning: existential H9 termination cannot enumerate or annihilate the local summands of `Diff(P,Q)`.

## 5. The new place-preserving terminal target

A direct stable-lattice/different proof can now be phrased entirely in H9 state language:

> Start from an actual `Z<0` root and never switch roots. Construct a finite well-founded continuation that preserves the normalized place and either (i) reaches an impossible complete negative-radial contact, or (ii) produces a strictly decreasing integral state indefinitely, contradiction.

The existing positive-defect proof cannot simply be sign-reversed. Its contact slope satisfies

\[
Ww_c-E={Z\over B_0}.                                     \tag{15}
\]

For `Z<0`, `w_c<E/W`; crossing to that slope forces `D=bW-aE<0`, outside the positive-radial contact interface. This is the precise mathematical reason a new negative-radial/finite-endpoint theorem is required.

The correct next object is therefore the **negative-radial contact** obtained after subtracting the finite target constants `P-p` and `Q-q_0`, retaining the same source place and allowing negative top radial degrees. This should be matched to the polar/finite endpoint systems already retained by U1 rather than projected to the positive-contact H9 chart.

## 6. Consequence for Route C

The stable-lattice problem is now equivalent to excluding all actual negative-defect boundary roots placewise. Equation (13) says that doing so kills every positive local length of `Diff(P,Q)` with no cancellation.

Next executable target:

1. formulate the exact negative-radial state for `Z<0` in the same source chart after target translation by its finite values;
2. transport the full Jacobian source and inverse source lattice without a root switch;
3. derive the mirror first-event/contact equation allowing `D<0`;
4. test whether the complete U1 polar endpoint equations supply the missing contradiction.

If this mirror continuation merely reproduces H10 without a new obstruction, record that equivalence and return to the finite stable-lattice connection matrix with the local different length (13) as the denominator budget.
