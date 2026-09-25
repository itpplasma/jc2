# Independent review: fixed-profile nilpotence packet

## Review verdict

The exact narrowing is supported as stated: the coordinate ideal is nilpotent with exponent at most 11 in the original coefficient quotient, and either proposed power-membership certificate would transfer to a power in the original 296-row ideal. The packet does not establish such membership or emptiness. Both Singular runs timed out before returning a standard basis or target remainder, so neither timeout supplies a positive or negative verdict.

## Freeze and source audit

- The frozen base resolves to `770d870f66b58c6869f3ddec12554760425113af`.
- All 21 candidate-file hashes in `freeze.json` and all 14 input hashes match the files reviewed.
- Recomputing the documented concatenated sorted `git diff --no-index --binary /dev/null <candidate>` patches gives `sha256:073b2ea898629fb9abb9dbf814aee6fa0d445ef0befbadec579904abaccadc78`, matching the freeze.
- The 296-row source hash matches the pinned input. `build_linear_quotient.py` identifies 37 actual homogeneous linear source rows; their exact rational coefficient matrix has rank 16. Substitution by the 16 RREF pivots kills all 37 rows and yields the stated 59-variable, 239-generator quotient. This is quotienting by actual generators, not saturation.
- The later reduction inputs are hash-pinned. The linear substitutions and eliminations of `gamma` and `kappa` use exact unit-coefficient source equations. The sole Rabinowitsch row is removed before the 50-variable power-membership query; the resulting ideal is unsaturated.

## Nilpotence calculation and transfer

The independent run of `verify_nilpotents.py` returned `NILPOTENCE_CHECK=PASS`, with coordinate exponents `2,2,4,6` and exponent sum 11. Direct inspection confirms the checker parses the frozen 59-variable quotient rows, checks their pinned hash and selected identities, and uses exact Groebner remainders over `QQ` for the power implications:

- rows 79 and 99 give `b5_13^2 = 0` and `b5_3^2 = 0` modulo the full ideal;
- rows 97 and 99 give `b5_4^4 = 0`;
- rows 81 and 122, together with `b5_13`, give `b5_12^3 in (b5_13)`, while rows 79, 81, and 122 give `b5_12^6 = 0`.

These identities imply `N^11 = 0` for `N = (b5_13, b5_3, b5_4, b5_12)`: any degree-11 monomial in the four generators has an exponent at least one of `2, 2, 4, or 6`, respectively. Thus `N^11 subset I` in the 59-variable quotient, and hence in the original quotient by the 16 linear source generators.

The subsequent exact substitutions present the target image `F` of `gamma*kappa` in the quotient by the same equations plus `N`. If `F^m` belongs to that reduced ideal, its lift says `(gamma*kappa)^m in I + N` in the original quotient. Raising to the 11th power gives `(gamma*kappa)^(11m) in I`, since `N^11 subset I`. This is a valid conditional transfer; the packet has not found an `m`.

## Computation status and scope

Both scripts query exact characteristic-zero `modStd(I,1)` computations and request a lift certificate only after a zero remainder. `runs.json` records exit 124, 120-second limits, and empty stdout for both the direct 59-variable query and the reduced 50-variable query. There is no basis, target remainder, membership certificate, unit certificate, or emptiness verdict. In particular, timeout does not imply nonmembership, nonnilpotence, or nonemptiness.

The review supports only this fixed profile and the stated exact reductions. It supplies no universal statement over profiles and no source-level theorem beyond the conditional ideal transfer.
