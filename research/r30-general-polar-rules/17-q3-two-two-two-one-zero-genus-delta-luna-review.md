# R30 note 17 — Luna review of the q3 one-zero genus/delta bridge

19 September 2026. **PASS AFTER SCOPED CHECKER REPAIR, EXACTLY ONE-ZERO
STRATA.** The candidate is frozen at
`2af122d1505599d29846a03e2329080dfd8f93da`, based on
`2e0585549634bf89e5fef9d516416d1abb285b82`.

The note digest is
`231f89eaba030bec2364eca18380bd09d87af52d59b7195403a33fb8fc955d6e`.
The original checker digest was
`39f808cb24d16d6d1f0885a3099be44ac585bae3946b9aa88227bb90bcf86245`.
I made a scoped checker repair adding explicit nonzero assertions for the
root-separation and exactly-one-zero factors; the repaired checker digest is
`9112f18585612a380c6aa2f19bc7076f9796d25f64008b7c97ae6b9b409e8521`.

## Replay

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_one_zero_genus_delta.py

PASS R30 q3 [2,2,2] one-zero genus/delta bridge checks
packet fiber bidegree=(4,6), arithmetic genus=15, corner delta=6
simple zero: B'(alpha) is the horizontal-component pivot
double zero: D'(alpha)=-beta is the horizontal-component pivot
budget forces I_zero>=22, hence delta_zero>=11>10 away-from-corner capacity
scope: exactly one B0 zero among three double roots; two-zero/full strata open
```

## Audit and verdict

**PASS at the stated scope after the checker repair.** The literal packet
reconstruction has exact bidegree `(4,6)` for
`f_K=Psi-K*s^4`, with no boundary line component: the `s^4` coefficient is
the monic degree-four polynomial `E0-K`, and the `u^6` coefficient is one.
Thus `p_a=(4-1)(6-1)=15`. At the unique `u=infinity` corner the checked
identity gives `H(X,X^2)=X^12(-K+lambda*X+...)`, `H_V=O(X^8)` on that
curve, and `H_VV(0)=2`. The implicit critical graph is
`V_*(X)=X^2+O(X^8)`, so the local fiber is Morse-equivalent to
`Y^2+X^12` or `Y^2+X^13`; in both cases `delta_infinity=6` and there are at
most two local branches.

At the two roots where `B0` is nonzero, the first graph coefficient is
`3*B0(rho)`, hence each local polar contribution is exactly one. The fixed
24-unit budget therefore forces the unique zero root to have
`I_alpha>=22`. The horizontal-component exclusions are legal and
position-honest: at a simple zero `[x^3]P_y=B0'(alpha)!=0`, while at a double
zero `[x]P_y=D0'(alpha)=-b2!=0`; the latter uses the literal packet relation
`D0=d0-b2*u` and `b2!=0` for a nonzero quadratic double zero. Nonzero-B roots
already have a nonzero `x^3` coefficient in `P-K`.

With no horizontal components, every global component has nonconstant `u` and
therefore meets the unique corner. The corner has at most two branches, so
the number of global components is at most two. The normalization exact
sequence then gives
`sum_{p!=infinity} delta_p <= 15+2-1-6=10`.

Along the smooth critical graph, `G=4*phi-s*phi'`. With
`K=[s^4]phi`, all coefficients below `I_alpha` vanish in
`f_K=Psi-K*s^4`; hence `I_alpha>=22` yields local Morse form
`Y^2+s^I*unit` and `delta_alpha=floor(I/2)>=11`, contradicting the away-
from-corner capacity. The finiteness of `I` follows under submersion because
an infinite graph contact would give a common component of `Psi_u` and `G`,
hence an affine critical component.

The original checker reconstructed the packet and the numerical identities,
but did not explicitly assert the localization factors for distinct roots or
for the “exactly one” simple/double zero patterns. The repair adds those
assertions; all algebraic and scope claims remain unchanged. This is a
conditional fixed-24-budget bridge for exactly one `B0` zero only. Two-zero
and full `[2,2,2]` strata, later contacts, and unrestricted JC2 remain open.
No PLAN or graph file was edited.
