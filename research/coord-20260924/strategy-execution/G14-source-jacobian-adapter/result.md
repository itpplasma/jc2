# G14 source-Jacobian adapter: the local value bridge remains absent

24 September 2026. **NARROWED; scoped no-go for the order and first-normal-jet adapters.**

## Claim and scope

Assume an actual Keller pair (F=(P,Q)), with (dP\wedge dQ=\kappa\,dx\wedge dy), is in the reviewed Chau ray gate: one actual nonproper component has normalization degrees `(4,5)`, multiplier one, and the common leading invariant; any further actual components and every completion divisor are retained. This packet tests what follows from the unchanged full Jacobian through (a) its divisorial orders, (b) the first normal coefficient along actual missing primes, and (c) the reviewed complete-source scalar identities. It does **not** assume the distinct-fold component control is realized by a Keller pair.

The result is that these data give exact source-global necessary equations, but none compares the `P`-values at two distinct simple critical points of the marked component. A concrete formal first-jet control satisfies the local leading Jacobian equation while retaining the distinct fold values of the reviewed non-Keller curve. The first unsupported bridge is now precise: a source theorem must constrain the globally framed normal-jet section or identify marked finite critical fibers. This retires only the local-J/order-only adapter, not actual-source admission or JC2.

## Complete-source relation with all boundary pieces

Let `D_j` run over **all** actual nonproper components, and write their normalized degree pairs as `(4 n_j, 5 n_j)` under the common Chau ray. Let `Z_i -> D_{j(i)}` run over **all** actual missing primes, with source-projection pole order `m_i>0` and residue degree `f_i`. Define

\[
 A=\sum_i m_i f_i n_{j(i)},\qquad
 B_P=\sum_{E\in H_P,\,m_E>0}m_Ed_P(E),\qquad
 B_Q=\sum_{E\in H_Q,\,m_E>0}m_Ed_Q(E).
\]

Here `H_P,H_Q` are the full target-polar sets on the one common resolved model; all other completion and resolution divisors remain in that model with their signed orders. G08's source-coordinate pole-degree identity gives, for `a=deg_z(P)` and `b=deg_z(Q)`,

\[
 a=4A+B_P,\qquad b=5A+B_Q,
 \quad\text{hence}\quad 5a-4b=5B_P-4B_Q. \tag{1}
\]

This is an actual-source identity with the whole support retained. If the *separate* degree-aligned source gate gives `a=4K,b=5K`, then `B_P=4(K-A)` and `B_Q=5(K-A)`, with `K-A\ge0`. That specialization is conditional on that source-degree gate; target-normalization degrees alone do not supply it. For complete support consisting only of the `(4,5)` component, `n_j=1` and `A=\sum_i m_if_i`.

The exact signed G08 substitution is also retained:

\[
\begin{aligned}
 B_P&=\mu+\sum_{H_P,m>0}u_Ed_P(E)-\sum_{H_P,m\le0}q_Ed_P(E),\\
 B_Q&=\mu+\sum_{H_Q,m>0}u_Ed_Q(E)-\sum_{H_Q,m\le0}p_Ed_Q(E),
\end{aligned}
\]

where `u_E=m_E-q_E` on `H_P` and `u_E=m_E-p_E` on `H_Q`. Thus (1) involves every target-polar divisor, including the nonpositive-`m` terms; there is no sign simplification here. The actual missing-prime Euler identity remains

\[
 \mu=1+\sum_i e_i+\sum_i\sum_{r\in Z_i}(d_r-e_i),
\]

with generic normal indices `e_i` and all closed-point excesses retained. Neither this sum nor (1) marks which two critical points of `p=P|D_j^\nu` have a common `p`-value.

## What the local full Jacobian says

At the generic point of an actual missing prime `Z_i`, take a smooth common resolution with coordinates `(w,s)`, where `Z_i=(s=0)`. Let `\rho_i` be the finite residue map from `Z_i^\nu` to `D_{j(i)}^\nu`, and write `\tau=\rho_i(w)`. On a residue-unramified chart, the restrictions and first normal coefficients have the form

\[
 P=p(\tau)+s a_1(w)+O(s^2),\qquad
 Q=q(\tau)+s b_1(w)+O(s^2),\qquad
 \omega=s^{e_i-1}h(w,s)\,dw\wedge ds,
\]

where `\omega=dx\wedge dy` and `h(w,0)\ne0` generically. Equating the coefficient of `dw\wedge ds` at `s=0` in `dP\wedge dQ=\kappa\omega` gives

\[
 \rho_i'(w)\bigl(p'(\tau)b_1(w)-q'(\tau)a_1(w)\bigr)
 =\begin{cases}\kappa h(w,0),&e_i=1,\\0,&e_i>1.\end{cases} \tag{2}
\]

In the second case, at a generic point where `\rho_i'\ne0`, the normal derivative is tangent to the image curve. In the first case it is transverse. At a smooth simple `p`-fold, `p'(\tau_0)=0`, `q'(\tau_0)\ne0`; when the residue map is unramified and the point has no extra local excess, (2) determines `a_1` from the local coefficient and `q'`. It contains no value `p(\tau_0)`. At a cusp both derivatives can vanish; then residue ramification and the closed-point excess in the Euler sum matter. No inference about those point data is made here.

One conditional cusp restriction does follow from (2), whenever the smooth chart and coefficient expansions specialize to the marked point: at an `A4` normalization point, `p'=q'=0`. If `e_i=1`, then (2) forces `h(w,0)=0` at that point. If `e_i>1`, this leading coefficient gives no obstruction. This does not distinguish equal from distinct fold values, and the packet does not identify a pointwise zero of `h` with a numerical Euler-budget term.

The fold equation is pointwise. Applying it at two folds gives two equations for the normal jet at two points; it does not identify their `p`-values. Blowup recurrences and target-polar identities likewise add orders and degrees, not finite-value incidence.

## Formal first-jet falsifier

Use only the already-reviewed non-Keller component control

\[
 p(t)=t^4-\tfrac{16}{3}t^3+6t^2,\qquad q(t)=p(t)+t^5,
\]

whose simple folds at `t=1,3` have distinct `p`-values. The following exact identity is a local first-normal-jet calculation, not a component/source recomputation:

\[
 p'(t)B(t)-q'(t)A(t)=t,
 \quad A(t)=\frac{13t-40}{135},\quad
 B(t)=\frac{65t^2+112t-115}{540}.
\]

Consequently, for the formal expansions `P=p(t)+sA(t)`, `Q=q(t)+sB(t)`, the leading normal coefficient is `t\,dt\wedge ds`. It is nonzero at both folds and vanishes at the cusp parameter `t=0`; the local leading-Jacobian equation is compatible with the control's two distinct fold values. For general `\kappa`, replace `A,B` by `\kappa A,\kappa B` and take the local source-form coefficient to be `t`. This does not assert that these jets extend to the actual source volume form or to global polynomial `P,Q`.

There is also an exact germ-level check: at two separate smooth fold charts take

\[
 P=c_i+z_i^2+s^{e},\qquad Q=d_i+z_i,
 \qquad dP\wedge dQ=e s^{e-1}ds\wedge dz_i.
\]

The same order and leading coefficient occur whether `c_1=c_2` or `c_1\ne c_2`. These are disconnected formal germs, not a global curve or source. Together the checks show that the local leading equation and divisor order cannot by themselves recover equality of marked critical values. They are not counterexamples to an actual-source implication.

## First gap and needed invariant

The established source equations are (1), the full signed polar identities, (2) at generic actual primes, and the Euler sum with every actual point excess. The exact missing implication is

```text
these source-global degree/order/first-normal-jet data
  -> marked critical-value incidence of p on D^nu.
```

The missing source invariant must connect coefficients or values at distinct points. A suitable target is the source-certified marked critical-value map
`Crit(p) -> A^1`, together with the residue-cover map over those points and the divisor/evaluations of the globally framed first normal jet. For a quartic, equality of two simple fold values is encoded by a repeated root in `Disc_t(p(t)-X)`; no term in (1), (2), or the signed polar equations is that discriminant. The G14 consumer also requires the isolated `A4`, the permitted finite contact profile, and based meridian inclusion in the full complement; this packet proves none of those.

**Next distinct attempt:** derive a relation between the discriminant of `p(t)-X` and the actual finite-fiber decomposition of `(P,Q)` on the normalizer, with all residue maps, local excesses, and other support components retained. A divisor-order-only or pointwise fold-jet calculation is exhausted until such an invariant is supplied.

## Provenance

Base commit: `6a6b9e60597db4ed483fd3bdad896c348d8eb0f6`. This packet owns only files under `G14-source-jacobian-adapter/`; parent integration changes are outside this packet. The primary result patch and every cited input are hashed in `freeze.json`. The descendant divisorial-order audit is retained at `attempt-divisor/result.md` and frozen as an input. No authority status, plan, graph, registry, ledger, commit, or push was changed here.
