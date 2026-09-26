VERDICT: PASS

REVIEWED SCOPE:
The frozen claim at base `8d79d4c75b1371c08145689836c485408e20c8ab`, patch SHA-256 `8dad679e712f1a5437a77d160494ac25ffca2861c08d254f45798ef4eb5a063f`, proof SHA-256 `1845a4d95459ac97a5131bc8d9c4a0bbfde48976119c31ea492a29f512dd21a0`: for the specified `F` in `B2`, there is no finite native `G` with nonzero constant bracket. This does not address arbitrary plane mates or unrestricted JC2.

FIRST BAD BRIDGE: none.

EVIDENCE:
The Laurent bracket formula gives output exponent `i+j+1` and coefficient `iAB'-jA'B`. For output exponent `j-1`, the `H`, `K`, and `L` terms are exactly `D_j`, `-R_j` (with the packet's `R_j` convention), and the constant target; equivalently the packet recurrence has the stated signs and `+[j=1]kappa`. I independently expanded the bracket from its defining differential expression and checked this row identity on five generated finite Laurent inputs over all rows in a range containing every contributing exponent. A deliberate sign mutation of the `L` term was rejected. Direct controls confirmed `{F,F}=0` and `{F,G-2F^2}={F,G}`.

For positive top exponent `n`, only the `L g_n` contribution reaches exponent `n+4`. Its equation is `3L g'_n-nL'g_n=0`, whose nonzero rational solutions are scalar multiples of `L^(n/3)`. Since `L` has degree two and is nonconstant, its roots over `C` have multiplicity one when `d!=0`, and multiplicity two when `d=0`; polynomiality in either case forces `3|n`. Thus `n=3m` and the top term is a scalar multiple of the unique top term of `F^m`. Subtraction preserves the bracket and native membership and strictly lowers the finite top exponent. Repetition terminates after finitely many positive integers, leaving a nonzero mate with top exponent at most zero.

For top exponents `-1,-2,-3`, the unique top row forces a fractional negative power of `L`, which has a pole at a root, so polynomiality excludes it. At `n=-4`, the top row is the constant row; `3Lg' + 4L'g` has degree `e+1` and leading coefficient `c(3e+8)z` for nonzero `g` of degree `e` and leading coefficient `z`, so it cannot equal nonzero `kappa`. For `n<=-5`, every bracket exponent is negative. These exhaust negative top exponents.

After normalization the top exponent is zero. The row at exponent four forces `g_0` constant. The next three rows force `g_-1,g_-2,g_-3` to be scalar multiples of `L^(-1/3), L^(-2/3), L^(-1)`, respectively; their poles exclude nonzero polynomial solutions, including the double-root case. The constant row then again requires `3Lg'_-4+4L'g_-4=kappa`, contradicted by the same degree-leading-coefficient argument (or immediately if `g_-4=0`).

Native membership is preserved: `F` is native by the given expression `q^-2H=lambda*r*w^2` and the other two terms are polynomial Laurent terms; sums, scalar multiples, and products remain in `B2`. Every subtraction is therefore legal. The finite Laurent representation and polynomial coefficient condition suffice throughout; no unsupported support cutoff is used.

Independent behavioral oracle: symbolic direct-bracket row identity passed for five generated inputs; mutated `L` sign failed as expected; self-bracket and `F`-power subtraction controls passed. The supplied frozen patch digest recomputes to the stated SHA-256. The candidate path is introduced by this patch and is absent at the base commit, as expected.

REPLACEMENT ARGUMENT: none.

CONDITIONAL SUFFIX THAT SURVIVES: not applicable; the stated native-family conclusion follows.

UNNECESSARY DEPENDENCIES: The specific quadratic profile of `K` and its parameters are unused beyond its being a finite Laurent coefficient at the intermediate row offsets. The essential terminal obstruction uses `L=c(w-v)^2+d`, `c!=0`. The coefficient `lambda` and detailed `H` profile ensure the stipulated native family, while the proof's descending top-row mechanism uses only that `F` has the stated finite support and that its `q^3` coefficient is this `L`.

NON-CLAIMS: No exclusion of plane mates that do not descend to `B2`; no claim about unrestricted JC2.

REOPENING CONDITION: No mathematical reopening is indicated for this exact claim. Broader scope requires a separate argument connecting arbitrary plane mates to native `B2` mates.
