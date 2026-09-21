# UNION-CORE radial-corridor checkpoint

LIVE SHA: dependency refresh ea118a912e1cfb950374ce3def51fba4cc0391b9.
Initial source pin: a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784.
Owner: this radial-corridor-a6faf3ea-astra directory only.
TARGET: actual same-frame generating cores, charged once per component.
STATUS: AUTHOR-PROOF; independent review pending; universal parent OPEN.

NEW RESULT: proof.md gives an all-complex two-component generating theorem.
For Ci={y^ri=fi(x)}, select distinct exclusive unibranch zeroes ai of orders
ki coprime to ri. Set R=f0^r1/f1^r0, with reduced rational degree d. If
r1*k0+r0*k1>d, a generic nonpositive-axis ray has a lift joining the desired
finite endpoints. All original projection meridians have disjoint moving
radial stems along that arc, so the two actual local groups jointly generate.
C/287--288 excludes the complete source for every original field degree mu>1.
No deformed source or arbitrary rewhiskering is used.

For finite birational normalizations x=ai+t^ri,
y=gamma_i*t^ki*hi(ai+t^ri), let mi=deg(hi/gcd(h0,h1)). The exact condition
is k1>r1*m0 and k0>r0*m1. It covers every permitted complex coefficient,
repeated-root and gcd stratum, not just generic examples. A common polynomial
backbone B(x) is removed by a global target shear with its inverse supplied.
The common nonconstant multiplier case was already covered by the earlier
complete-union collapsed-fibre packet; it is not claimed new.

Consequences: all coprime r>k>=1 negative-contact pairs, including the
previously omitted k=1 endpoint and Fable's literal two-cubic test bed, are
excluded at author scope. A second all-degree family r<k<2r, with both
components carrying an intrinsic ordinary r-fold point, has equal infinity
polynomial parts and is also excluded. Its first infinity difference has
negative exponent k/r-2. No use is made of the pending contact-cover gluing
candidate or the failed AB4 endpoint-isotopy inference.

FIRST OPEN IMPLICATION: arbitrary unions can have more than two components,
lack the power-equation/common-backbone form, or fail the strict rational
valency condition at every eligible pair of cores. No universal adapter or
budget-compatible generating family for those cases is proved. The initial
multicore radial proposal was replaced by the complete two-core proof; it
is not silently treated as established. Fable's universal X_i^E stays OPEN.

CHECKS: check_odd_endpoint.py passed 136 assertions, 3003 budget regressions
and six mutation controls. check_rational_ray.py passed 135 assertions,
576 angular, 8569 endpoint-subset and 5184 integer-criterion regressions,
27 tied-infinity calibrations and eight mutation controls. Python 3.13.5 /
SymPy 1.14.0; both py_compile checks passed. See execution.md for the actual
commands, the initial checker repair and the finite-computation boundary.

COMMITS: first endpoint checkpoint 5334dce8cf8f1d76ac4e2db5548b244c01a148a4,
verified in main. The successor commit contains this exact file and the
frozen blobs in review-freeze.json. Non-force updates preserve concurrent
work. No shared PLAN/graph status is changed by this worker.

REVIEW REQUEST: fresh independent reconstruction of the rational-ray count,
common-zero avoidance, moving star and local inclusion, monic fibre
surjectivity, and identical-frame original-source budget. No independent
reviewer, repository gate or Lean run is claimed.
