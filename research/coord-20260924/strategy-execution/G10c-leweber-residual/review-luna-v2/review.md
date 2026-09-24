VERDICT: PASS
REVIEWED SCOPE:
The frozen v2 claim that the stated E/D/Z assignments satisfy the cited Le–Weber coefficient restrictions and the G08 full-normalizer scalar identities, so those identities alone do not arithmetically exclude the conditional G10b residual profile. This is not a proof that the profile is globally realizable by a polynomial Keller source, nor a promotion of G10b.

FIRST BAD BRIDGE: none within that scope.

EVIDENCE:

1. **The corrected classification of D is sound for an actual-source profile.** If D is a boundary divisor on a source compactification and both P and Q are regular and nonconstant at its generic point, its valuation maps to a curve in the finite affine target. Under the finite normalizer map, its center is therefore codimension one (the residue field has transcendence degree one); it is a divisor of the normalizer. Since the valuation lies at source infinity, this is an actual missing-prime divisor. It is not a target-polar divisor: neither target coordinate has a pole there. Thus D belongs once in the actual missing-prime sum and in neither H_P nor H_Q. This classification is conditional on the actual-source profile; the local model by itself does not supply such a source.

2. **The local D data are mutually consistent.** For
   `x=s^(-1), y=s^3 t`, one has `dx wedge dy = -s ds wedge dt`. With
   `P=t^2+s^2` and `Q=t^2+s^2-t/2`, direct differentiation gives
   `dP wedge dQ = -s ds wedge dt`. On D (`s=0`), both restrictions have degree two. The target change `a=P-Q=t/2`, `b=P` gives `t=2a`, `s^2=b-4a^2`: this is a finite local double cover, simply ramified along D. Hence the generic normal index is `e_D=2`, the local degree at each smooth point of this branch is 2, and `k_D=1=e_D-1`, with zero local excess. The residue extension is degree one since t is recovered from P-Q, so `f_D=1`. A generic linear source coordinate has pole order one from x and y, so `m_D=1`; the two restriction degrees are `n_P=n_Q=2`. P has a surface critical point at `(s,t)=(0,0)` on D, making D strong in the Le–Weber sense. None of this asserts that the branch is part of a global finite normalizer.

3. **The polar singleton E calculations check.** In the stated chart,
   `x=1/[s^3(d+s t)]`, `y=(1+s)/[s^3(d+s t)]`, and direct differentiation yields
   `dx wedge dy = s^(-5)(d+s t)^(-3) ds wedge dt`.
   Thus `alpha=beta=3` and `k_E=-5`. For the displayed P,
   `P_t=1+15s^4t^4/d^4`; after changing from t to w=P, the coefficient of the two-form is
   `d^4/[s^5(d+s t)^3(d^4+15s^4t^4)]`, whose s-residue is zero. Consequently it has a meromorphic primitive in s at fixed w, with leading Q term `d^(-3)s^(-4)/4` (the sign agrees with `dP wedge dQ=dx wedge dy` when `Q_s` is minus that coefficient). This gives q=4, P|E=t of degree one, and `delta=q-M=1`; the G10 gradient identity is consistent. The canonical blowup recurrence gives the listed coefficients `-3,-2,-4,-6,-5` on L,A,B,C,E. The symmetric E' branch has the corresponding exchanged data. These are branchwise local controls, not a construction of global P and Q.

4. **Le–Weber is applied at its literal scope.** I checked the primary paper, pp. 376–380. Its definition calls a dicritical strong when its bamboo has at least two components or the compactified f-map has a critical point on it. Its Main Theorem excludes a Keller pair if a strong f-dicritical is not g-dicritical, or if either restriction degree on a strong common dicritical is one. The corollary additionally excludes a strong dicritical whose canonical coefficient is negative, or whose coefficient is positive and restriction degree one. Under the conditional G10b profile, E is a non-strong singleton, so that corollary does not apply to E. D is a distinct strong common dicritical with both degrees two and coefficient +1, so neither the Main Theorem's degree-one condition nor the corollary excludes it. The cited paper expressly leaves common-dicritical cases among its unresolved cases. The primary source therefore supports the stated “not excluded” conclusion, not a global realization.

5. **The ledger satisfies the cited identities with the corrected D term.** For each output, the polar pole sum is `4*1=4=mu`. Each signed polar source-degree contribution is `m_E d(E)=3`; equivalently `mu+u_E d(E)=4-1=3`, since `u_E=k_E+m_E+1=-1`. The missing-prime term for P is `m_D f_D n_P(D)+m_Z f_Z n_P(Z)=1*1*2+1*1*1=3`, and symmetrically for Q. Thus each coordinate degree in G08's identity (1) is `3+3=6`. The Euler identity gives `mu=1+e_D+e_Z=1+2+1=4` when the stipulated local excesses are zero. The target-polar sets and missing-prime set are disjoint in this assignment, and D is counted once. Formula (7) gives the same result: `mu+u_E d(E)=3`, plus the missing-prime contribution 3. No displayed G08 scalar identity is violated.

The exact freeze metadata are internally coherent as supplied: the candidate, base/context, patch digest, and listed inputs were frozen and controller-verified. I treated the listed G08 formulas as conditional on their reviewed source scope.

REPLACEMENT ARGUMENT: none.

CONDITIONAL SUFFIX THAT SURVIVES:
The scalar ledger is a consistent formal assignment for the cited identities and the branchwise local labels. It establishes only that those coefficient, gradient, Le–Weber, and full-normalizer scalar constraints alone do not force a contradiction for the G10b residual profile. G10b remains conditional, and no actual simultaneous realization of E, E', D, and Z is established.

UNNECESSARY DEPENDENCIES:
The global-source realization is not needed to establish formal compatibility with the listed scalar identities. G09's generic-direction consumer and any JC2 inverse conclusion are outside this review's scope.

NON-CLAIMS:
No global surface with simultaneous rational maps is constructed; the extra Z divisor is only ledger data; no actual polynomial Keller pair with this profile is produced; no counterexample or inverse identity is proved; G10b and JC2 remain open/conditional as stated.

REOPENING CONDITION:
Reopen only with a concrete additional global compatibility theorem, a violated source-side constraint on these assignments, or an actual global realization. The local branch controls must not be cited as such a realization.
