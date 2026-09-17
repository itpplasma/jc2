# R22 coupled A<B checker repair: working packet

Mode: REPAIR, then REVIEW.

TERMINAL CLAIM: At the first A<B oblique step, with a simple nonzero root
`C(alpha)=0`, determine exactly what the coupled native rows imply for the
special case `(r,s)=(2,3)`, and record only the finite-row statement supported
by the repaired checker. The JC2 target remains open.

ESTABLISHED:

* The native row identity is
  `E_k = sum_{i+j=k} ((AA-i)p_i q_j' - (BB-j)p_i' q_j)`.
* The R20 residue relation is `Delta(alpha) = p1(alpha) C''(alpha) -
  p1'(alpha) C'(alpha) = 0`; its survivor family is locally
  `p1=lambda*C'`.
* For the oblique chart, the same row identity applies with
  `AA=r*delta`, `BB=s*delta`. Rows 1 and 2 are homogeneous when
  `(r+s)delta-1 >= 3`.
* At a simple root, `C=c1*zeta+c2*zeta^2+...` with `c1 != 0`; polynomiality
  of `Q` means each native coefficient `q_j(C)` is regular in `zeta`, hence a
  `Qm1/zeta` term in `q2` is forbidden.

FIRST GAP: The committed R21 checker reports 11/17 because four symbolic
substitutions/controls are defective, and its row-2 solve allows a Laurent
pole without separately checking the pole-free polynomial case. The first
unsupported mathematical implication is therefore whether the pole-free row-2
constant term forces `p1(alpha)=0` after the exact oblique exponents are
substituted.

FALSIFIER: An exact pole-free row-2 solution with `p1(alpha) != 0`, or a
counterexample to the claimed coefficient `Qm1=3*beta*q0^2/(8*c1)` in the
Laurent diagnostic, kills the proposed vanishing gain. A valid control failure
also blocks promotion.

FORBIDDEN INFERENCES:

* A finite row computation is not a universal JC2 proof.
* A Laurent `q2` pole is not permitted for polynomial `Q`; it is only a
  diagnostic for the obstruction.
* Do not identify source Puiseux ramification with target image degree.
* Do not promote `p1(alpha)=p1'(alpha)=0` beyond the scoped `(r,s)=(2,3)`
  simple-root, homogeneous-row setting.

CHECK: Repair `check_coupled.py` without changing expected mathematics; add an
independent symbolic row-2 pole-free and Laurent-coefficient oracle, rerun the
identity/rational/r=1 controls, write a scoped note and verification digest,
and leave the result AUTHOR PROOF/OPEN pending independent review.
