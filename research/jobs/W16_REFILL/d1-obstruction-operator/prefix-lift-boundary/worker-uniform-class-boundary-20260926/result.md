# Uniform principal-part class test: precise block

**Result: scoped block with a hostile endpoint control; no general class exclusion or full-system survivor.** The first-face/common-root evidence admits a seven-dimensional principal-part class for the displayed divisor: five finite principal-part coefficients at `s=0` (multiplicity 6) and two boundary coefficients at `u=0` (multiplicity 3). The full-array evidence excludes one fixed nonzero-boundary representative, but does not parameterize arbitrary `P` in this class or derive an identity uniform in those seven parameters.

For the fixed representative

```text
r=s^6, (d,h,k)=(3,2,3),
H=s^6*t^3+t^2, E=s^2*t*(s^3*t+s)^3, P=H^2+E,
V=(A2-U^2)/(2r)=s^5/2, V_inf=u^3*V(1/u)=1/(2u^2), U=1,
```

successive full power rows force `q_9,...,q_3` and then

```text
q2=-3*(3s^15-40s^12-s^11+30s^8-12s^4+2)/(16s^2),
lim_(s->0) s^2*q2=-3/8.
```
Thus this complete `P` has no polynomial `Q` satisfying even the required power rows. This is an exact exclusion of that fixed `P`, not of all `P` realizing a nonzero class.

A stronger endpoint falsifier keeps the same `V_inf` and high arrays, but takes `P=P0+c`, `Q=Q0+t`, where `P0=H^2+E`, `Q0=H^3+(3/2)HE`, and `c=s^3*t+s` is the literal source generator. These complete arrays remain in the unchanged literal intersection and keep `t`-degrees 6 and 9 and the first-face `U=1`. Their low coefficients give the required endpoint determinant exactly `1`. Hence first-face divisibility, a nonzero boundary component, literal membership, and the low endpoint row coexist. The pair still fails the power row (`deg_t(Q^2-P^3)=14`, required degree 5) and constant-Jacobian condition (`[t^10]J=27s^27/2`). It is a control, not a Keller source.

**Missing implication:** derive a uniform consequence of the complete same-pair power and Jacobian rows, literal coefficient membership, and both endpoint rows that excludes every nonzero member of the common-root principal-part class, allowing `P` and its low rows to vary. The fixed-`P` recursion supplies no such quantifier; finite-root residues do not control the boundary summand; the endpoint row alone does not annihilate it. No admissible complete same-source array is exhibited here, and no `q=1` chart exclusion or W16 status follows.

The two existing exact reproducer scripts were inspected. An attempted local rerun could not start because this isolated environment's `python3` lacks SymPy; therefore this report relies on their checked-in symbolic certificates and makes no new computational claim. Base: `8af95932449fd1187abdad55987b1fd0f10f3bcd`; no source files were changed.
