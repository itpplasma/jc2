# A0: dilation torsion is a source-global candidate, not a closure

20 September 2026. **CONDITIONAL-REVIEWED-CANDIDATE; closure rejected.**
The Astra derivation and fresh Luna review are recorded together so that the
torsion tower is not mistaken for a Keller contradiction.

## 1. Intrinsic reviewed core

Let (B=\mathbf C[x,y]), (R=\mathbf C[z]), (z=P-c), and

\[
\delta=J(P,-).
\]

Assume ((P_x,P_y)=B), (\mathbf C(P)) is algebraically closed in
(\mathbf C(x,y)), and the smooth fibre (P=c) has (N_c) connected
components. Then

\[
\ker_B\delta=\mathbf C[P],\qquad
\Omega^1_{B/R}\simeq B\,\eta,qquad
H^1_{\mathrm{dR}/R}(B)\simeq M_P:=B/\delta(B).
\]

The intrinsic (z)-torsion is

\[
M_P[z^k]\simeq (R/(z^k))^{N_c-1},
\qquad
(M_P)_{z\text{-tors}}\simeq (R[z^{-1}]/R)^{N_c-1}.
\tag{A0.1}
\]

At (k=1), the connecting class of a component idempotent is represented by
\([\delta(f)/z]), giving (\mathbf C^{N_c}/\mathbf C). The literal quotient
(M_P/zM_P) is a different object and must not be substituted for torsion.

For a Keller pair, (D=J(-,Q)) satisfies (D(P)=1), (D(Q)=0), and
([D,\delta]=0). It induces an absolute connection with ([D,z]=1), so

\[
z^kD^k\eta=(-1)^k k!\eta,\qquad z^{k+1}D^k\eta=0
\tag{A0.2}
\]

for every nonzero (\eta\in M_P[z]). Thus (N_c>1) forces an unbounded
connection-generated torsion tower.

## 2. Uniform dilation interpretation

For a proper target value with (N) distinct source points (a_i), Astra's
base-change record is

\[
D=\mathbf C[t,x,y,U,V]/(P-tU,Q-tV).
\]

Under the Keller submersion hypotheses, (D\to\mathbf A^3_{t,U,V}) is
étale and (D/t\simeq\prod_{i=1}^N\mathbf C[U,V]). The exact sequence for
relative de Rham forms identifies the (t)-torsion kernel with the component
constants (\mathbf C^N/\mathbf C), and the lifted (\partial_t) gives the
same tower as (A0.2). This is a useful source-faithful packaging, but the
adapter from this dilation module to every native finite-pencil cokernel must
be proved rather than assumed.

## 3. Controls and failure boundary

The polynomial quadratic control (P=x+x^2y) has a two-component zero fibre
and the same torsion pattern, but is non-Keller; a polynomial (Q) with
\(\delta Q=1\) is excluded by the distinct pole behaviour of the two zero
components. Localized exact-Keller controls retain the tower, showing that
constant Jacobian and a finite proper fibre alone do not give bounded torsion.
Automorphisms have (N_c=1) and zero torsion.

Finite polynomial degree does not bound the tower: the quadratic family
\(tu=x(x+1)\) already has a polynomial horizontal lift, and the higher
families with (J=1-(-4p)^m) realize arbitrarily deep Keller-compatible
prefixes while remaining explicitly non-Keller.

## 4. First unsupported implication

The first open bridge is

\[
\boxed{\text{actual polynomial Keller source}
\Longrightarrow
\text{a bound on the torsion module (A0.1), or a contradiction from it}.}
\]

More specifically, the native assertion
\(δ(q)=h(P)\Rightarrow h e_0\in\operatorname{im}_R C_P\)
for every (h\in R) has not been derived; it is the first adapter gap.
The connection tower itself does not contradict (J=1). No trace regularity,
finite trace-dual, completion descent, or JC2 conclusion is claimed.

## 5. Finite Luna tasks

1. Replay (M_P[z^k]) for (k=1,2,3) on (P=x+x^2y), distinguishing torsion
   from (M_P/zM_P).
2. Verify the lifted Keller derivation, ([D,z]=1), and (A0.2).
3. Check the dilation open-immersion and (D/t) component calculation.
4. Test the native (h=1) versus (h=z,z^2) bridge separately.

The result is a source-global invariant with a clear adapter gap, not a proof
route and not a counterexample.
