VERDICT: PASS
REVIEWED SCOPE:
The frozen scoped no-go in `source-row-block/result.md`: whether the five selected quotient rows, the initial linear quotient, and substitutions `b4_0=b4_11=b4_12=0` force the nilpotent-coordinate conclusion `F in N`, and whether the stated control is correctly limited to that block. No claim about the full 50-variable ideal is reviewed as established.

FIRST BAD BRIDGE:
None in the stated scoped no-go. The first unsupported bridge for any stronger conclusion would be from this selected row block to membership of a power `F^m` in the complete 50-variable unsaturated ideal. The result explicitly identifies this as open and makes no such inference.

EVIDENCE:
- Recomputed the result freeze: current `HEAD` equals base `7e1db32b30944d129a72fed76bbfc66fb66c661d`; candidate result SHA-256 and concatenated patch digest match `freeze.json`; every listed input hash matches.
- Independently inspected the pinned 59-variable quotient. Its selected rows are exactly: `79 = -b5_13^2/3`; `81 = 2*b4_12 - 2*b5_11*b5_13/3 - b5_12^2/3`; `97 = -2*b5_3*b5_5/3 - b5_4^2/3`; `99 = -b5_3^2`; `122 = 2*b4_11*b5_13 - 8*b4_12*b5_12/3 - 8*b4_12*b5_13/3 - 6*b5_13^2`. These agree with `verify_nilpotents.py`'s exact checks. The substitutions yield `b5_13^2=0`, `b5_3^2=0`, `b5_4^4=0`, and `b5_12^6=0` modulo the selected block; the bundled exact checker completed with `NILPOTENCE_CHECK=PASS` and ideal exponent 11.
- Evaluated the 53-variable packet's pre-elimination unit rows (74 for gamma, 92 for kappa) at the advertised assignment. They give `gamma=-13`, `kappa=-1`, hence `F=13`. In the 59-variable quotient, all five selected rows evaluate to zero, and `b5_13=b5_3=b5_4=b5_12=0`. Therefore the point witnesses that the selected rows plus `N` do not force `F` to vanish and cannot alone certify `F in N`.
- This is not a point of the full ideal. In particular, the 53-variable file also contains `kappa*gamma*rho-1`; with the stated all-other-variables-zero assignment, `rho=0` and that row evaluates to `-1`. This confirms the control must be read exactly as scoped. It does not weaken the selected-block counterexample and does not supply a full-system membership or nonmembership result.
- No saturation/Rabinowitsch premise is used in the selected-block argument. The unsaturated 50-variable quotient record says the unique Rabinowitsch row (178) was removed, leaving 177 generators. The separate 53-variable packet contains a Rabinowitsch row, but the control is not claimed to satisfy that packet or its Rabinowitsch condition. In particular, its failure of that row is not used to infer anything about the unsaturated ideal.

REPLACEMENT ARGUMENT:
None needed for the scoped no-go. A full power-membership conclusion would require an explicit multiplier/certificate in the complete 50-variable unsaturated ideal (or a different valid argument).

CONDITIONAL SUFFIX THAT SURVIVES:
The exponent-11 transfer remains valid conditionally: if `F^m` is proved in the complete 50-variable quotient by the nilpotence ideal, then `(gamma*kappa)^(11m)` lies in the original 296-row unsaturated ideal, as stated in the frozen source result. This audit does not establish the antecedent.

UNNECESSARY DEPENDENCIES:
None for the selected-block counterexample beyond the pinned quotient, exact substitutions, and exact unit-row evaluation.

NON-CLAIMS:
No point of the full 177-generator ideal; no membership or nonmembership verdict for `F^m`; no saturation consequence; no result beyond the fixed profile/block; no source admission or JC2 conclusion.

REOPENING CONDITION:
Provide a fresh exact identity or multiplier proving a power of `F` in the complete 50-variable unsaturated ideal, with the source-to-equations map and freeze preserved.
