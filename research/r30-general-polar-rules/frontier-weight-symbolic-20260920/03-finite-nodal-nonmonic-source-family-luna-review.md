# Independent Luna Max review: finite nodal nonmonic source family

Reviewed against main@e2f41c3b3e21fd802948df3ab54e7889878e68c6.

Status: INDEPENDENT-PASS-WITH-SCOPE.

The norm and valuation finiteness argument and the Smith-normal-form degree
calculation support degree 6M. The generic fibre is a field because it is a
finite domain over the base fraction field. The nodal parametrization and
index-four calculation are consistent. Independently, the boundary value
reduces to
32 w^2 (16 w^4 + 4 w^2 - 1)
= 8 t^2 (t^4 + t^2 - 1),
giving value 8 at t=+1 and t=-1.

Note SHA256:
c60f56bc1d9a80f5b1e7525a07a70eb2137d40542034ee71d7d7383110492ce0

Scope is conditional on the reviewed rank-six/full-normalizer surface input.
This is an explicit non-Keller calibration, not a universal contradiction.
First unsupported bridge: any implication from this finite family to a
Keller-source exclusion or to all nonmonic sources.
