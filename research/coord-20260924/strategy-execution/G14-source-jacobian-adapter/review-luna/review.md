# Independent review: G14 source-Jacobian adapter

**VERDICT: PASS WITH SCOPE for the narrowed local/order adapter no-go.** The complete-source pole-degree equations and the generic/first-normal-coefficient Jacobian equations are correct at their stated scope. The formal jet control shows that the local leading Jacobian equation does not force equal values at distinct simple folds. This does not establish a global realization of those jets, disprove an actual-source constraint, or admit a component to G14.

## Freeze and provenance

The frozen base is `6a6b9e60597db4ed483fd3bdad896c348d8eb0f6` (present in the object database); the current checkout `HEAD` is `7e771a3bb2d6b3e99b7909bad40830cfdc673d8c`, so it is not the frozen base. I recomputed the candidate result SHA-256 as `f3c9e423b6a42b417c7b1f7b74b953b5bc6fec7b258bc4c8e80a88c34203fcbf`, the candidate patch SHA-256 as `42067d263f7180bb1a3a10c97f6dde975de8a71ad57b2392a13b502c2243ef3a`, and the supporting `attempt-divisor/result.md` hash as `1e012c1ff649e78ed397bb5fe679894e611f2ae6150b2e691d4252b70c2f464b`; all match `freeze.json`. The patch adds exactly the frozen result file (its blob id matches), which is absent at the frozen base. Every cited input hash in `freeze.json`, including G08 and the G14 source-admission, singleton-closure, and quartic-profile results/reviews, also matches.

## Complete-source identities

For each actual component `D_j`, the Chau ray gives restriction degrees `(4 n_j,5 n_j)` once an actual `(4,5)` component fixes the common primitive ray. G08's full source-coordinate identities sum over every actual missing prime `Z_i` and the complete target-polar sets on the common resolved model. Thus with

```text
A   = sum_i m_i f_i n_{j(i)}
B_P = sum_{E in H_P, m_E>0} m_E d_P(E)
B_Q = sum_{E in H_Q, m_E>0} m_E d_Q(E),
```

they give `a=4A+B_P` and `b=5A+B_Q`; eliminating `A` gives exactly `5a-4b=5B_P-4B_Q`. Under the additional, separate source-degree condition `a=4K, b=5K`, solving these equations yields `B_P=4(K-A)` and `B_Q=5(K-A)`, with nonnegativity following from the positive-sum definitions. That source-degree condition is correctly not inferred from target-normalization degrees.

The candidate preserves G08's signed substitutions: on `H_P`, the positive-`m` part uses `u_E d_P(E)` and the nonpositive-`m` part contributes `-q_E d_P(E)`; the `H_Q` formula symmetrically retains `-p_E d_Q(E)`. The actual-prime Euler sum is also kept distinct from residue degrees `f_i`. No term from a completion divisor or target-polar divisor is silently reassigned to an actual missing prime. This is consistent with the reviewed G08 scope.

## Local Jacobian equation and fold-value control

With the stated expansions in a smooth chart, the `dw wedge ds` coefficient of `dP wedge dQ` at `s=0` is

```text
rho'(w) * (p'(rho(w))*b_1(w) - q'(rho(w))*a_1(w)).
```

Equating to `kappa*omega` gives the right side `kappa*h(w,0)` for `e_i=1` and zero for `e_i>1`. The equation is asserted on residue-unramified charts and at points where the displayed expansions specialize; it does not extend across residue ramification without further local analysis. At a smooth simple `p`-fold with `q' != 0`, this is a pointwise condition on the normal coefficient and the source-form coefficient. It contains no comparison with `p` at another critical point.

I independently checked the control polynomial: `p'=4t(t-1)(t-3)`, its values at the two simple folds are `p(1)=5/3` and `p(3)=-9`, and the displayed `A,B` satisfy `p'B-q'A=t` exactly. Thus `P=p+sA`, `Q=q+sB` has the specified leading normal Jacobian coefficient, including its zero at the A4 parameter `t=0`, while retaining distinct fold values. The separate fold-germ example also has `dP wedge dQ=e*s^(e-1) ds wedge dz_i` for either choice of constants `c_i`; changing equality of the `P`-values leaves that local order and coefficient unchanged. These are legitimate formal local controls, not a common global surface or an actual Keller source.

## Scope boundary and prior REPAIR

There is no first invalid bridge inside this narrowed packet. Its valid conclusion is that the displayed divisorial orders, complete-source scalar identities, and local leading first-normal-jet equation do not themselves encode the marked equality of two fold values. The packet does not prove that the *combined* data are realized by a source, nor that all possible global source constraints are blind to that incidence. Consequently it supplies no actual-source counterexample and no G14 admission theorem.

The `attempt-divisor/review-luna/review.md` REPAIR concerns a different, earlier assertion: generic order `e-1` does not imply a nonzero leading normal coefficient at every marked fold. The present packet does not repeat that inference. It gives a pointwise equation with explicit coefficients and makes no claim that an unramified residue map forces the special coefficient to be nonzero. The earlier repair therefore does not invalidate this narrowed result.

**First unsupported bridge retained:** derive marked critical-value incidence (or a constraint on the globally framed normal-jet section) from actual-source information beyond these order, degree, and pointwise leading-coefficient equations. No source-global realization or G14 consumer is established here.
