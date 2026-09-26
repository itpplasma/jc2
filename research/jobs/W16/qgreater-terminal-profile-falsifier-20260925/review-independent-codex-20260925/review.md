# Independent review: q>1 terminal profile arithmetic

**Verdict: PASS WITH SCOPE.** I independently checked the stated tuple and the full stated family against every scalar/profile restriction listed in the frozen result. The checks are exact integer arithmetic. This verdict certifies arithmetic compatibility only; it does not construct or certify a Keller pair, complete coefficient array, or geometric/chart realization.

## Tuple check

For `(q,e,d,R,h,k,beta)=(2,1,3,3,2,3,w^2)`, `n=q+e=3`, and the sole nonzero coefficient is `b_2=1`. Thus support is nonempty, its index satisfies `1<=2<3`, and `b_e=b_1=0`.

The gcd index set is `{n-j}={1}`, so `g=gcd(2,1)=1`. Hence `gcd(g,e)=gcd(1,1)=1`, and the stabilizer alternative holds by `g=1`. Also `gcd(h,k)=gcd(2,3)=1`, while `G=gcd(d,R)=gcd(3,3)=3`.

The top bound is `qR=2*3=6 <= nd=3*3=9`. The only nonzero residue component is `beta_0=w^2`; its residue `0` differs from `n mod q = 1`. Its degree is 2. The two required bounds are `2+q*h*R=2+2*2*3=14 <= n*d*h=3*3*2=18`, and `2+q*k*R=2+2*3*3=20 <= n*d*k=3*3*3=27`. There are no other nonzero residue components to check.

The stated coordinate minima also hold: `q>=2`, `e>=1`; `gcd(d,R)>=3` forces `d,R>=3`; and the smallest lexicographically ordered coprime pair `h,k>=2` is `(2,3)`. At `q=2,e=1`, the only interior index `1<=j<3` left after excluding `j=e=1` is `j=2`, so degree two is minimal for nonempty support.

## Family check

Fix `(q,e,d,R,beta)=(2,1,3,3,w^2)` and let `m>=2`, `h=m`, `k=m+1`. Then `n=3`, `b_1=0`, support remains `{2}`, and `g=1`, so both gcd/stabilizer conditions hold. Consecutive integers give `gcd(m,m+1)=1`; `G=gcd(3,3)=3`; and the top bound remains `6<=9`.

The sole off-residue component remains `beta_0` with degree 2 and residue `0 != 1`. The first off-residue bound is `2+6m <= 9m`, equivalent to `3m-2>=0`, which holds for every `m>=2` (indeed the difference is at least 4). The second is `2+6(m+1) <= 9(m+1)`, equivalent to `3m+1>=0`, also true for every `m>=2`. Thus every member satisfies all listed restrictions and yields distinct profiles `(p,s)=(3m,3m+3)`.

## Frozen review inputs

The packet's `freeze.json` lists the result, candidate patch, and source inputs by SHA-256. I recomputed every listed hash; all match. In particular, `result.md` hashes to `0fcd420ea86edf114c7c28bf7d2c528b4017bef2494f738bd7b4ada9d8036eac`, and `candidate.patch` to `0a68fa0c08657cc2c7276247a7ea5752cd34eab42baf6d2919b253284c32ae8f`. The frozen base commit `d9fd00023db469d5b3df17c13dc46b6fa1ae01a0` exists. Review was performed in worktree HEAD `107132bda1cfc9f85fab2b3e7a4468c36c4b3212`; unrelated worktree changes were left untouched.
