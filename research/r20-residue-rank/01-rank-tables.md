# R20: rank tables

EXACT-COMPUTATION-SCOPED. All numbers below are produced by
`check_residue_rank.py` (`verification.json`, `status: PASS`, 13/13 checks,
runtime 10.8 s). `U = x - y` at every point (see `00-setup.md` section 2).

Columns: `M` = max weight power tested (`h=P^m`, `m=0..M`); `homog rank` =
rank of the homogeneous matrix (rows `(gamma,h)` for `m=0..M` on both places
at infinity, columns = all mate monomials in the RNS rectangle); `cols` =
column count (`|supp V|`); `Lambda(P^m)` = the scalar, mate-independent
value on each branch; `aug rank` = rank of the matrix augmented with the
inhomogeneous target `kappa*Lambda_gamma(P^m)` (Rouche-Capelli: `aug rank >
homog rank` means the system built from weights `0..m` is inconsistent for
any nonzero `kappa`, i.e. the candidate is excluded).

Full-rectangle homogeneous check: **0 nonzero entries found**, out of
`2 * (homog_weights+1) * column_count` entries tested per point (270, 690,
440 entries respectively, weights `m=0..4`, both branches) -- confirming the
zero-matrix theorem of `00-setup.md` section 4 computationally at every
tested `(m,a,b)`.

## Point 1: (u,v;r,s) = (1,2;2,3) -- task's assigned starting point

`ru,rv = 2,4`. Column count = 27. y-steep `(A,B,N)=(3,2,5)`, x-steep
`(P2,Q2,N2)=(4,1,5)`.

| M | homog rank | cols | y-steep Lambda(P^m) | y aug rank | x-steep Lambda(P^m) | x aug rank |
|---|---|---|---|---|---|---|
| 0 | 0 | 27 | 0 | 0 | 0 | 0 |
| 1 | 0 | 27 | 0 | 0 | 0 | 0 |
| 2 | 0 | 27 | 0 | 0 | 0 | 0 |
| 3 | 0 | 27 | -1 | **1** | 0 | 0 |
| 4 | 0 | 27 | 0 | 1 | 0 | 0 |
| 8 | 0 | 27 | 4/3 | 1 | 0 | 0 |
| 10 | 0 | 27 | 0 | 1 | 0 | 0 |

y-steep first exclusion at `m=3` (`Lambda(P^3)=-1`). x-steep: no exclusion
found for `m=0..10`.

## Point 2: (u,v;r,s) = (2,3;2,3) -- reproduces the referee's own example

`ru,rv = 4,6`. Column count = 69. y-steep `(A,B,N)=(5,4,9)` (identical to
the source note), x-steep `(P2,Q2,N2)=(2,1,3)`.

| M | homog rank | cols | y-steep Lambda(P^m) | y aug rank | x-steep Lambda(P^m) | x aug rank |
|---|---|---|---|---|---|---|
| 0 | 0 | 69 | 0 | 0 | 0 | 0 |
| 1..6 | 0 | 69 | 0 | 0 | 0 | 0 |
| 7 | 0 | 69 | **-7** | **1** | 0 | 0 |
| 8..10 | 0 | 69 | 0 | 1 | 0 | 0 |

`Lambda(1)=0`, `Lambda(P^7)=-7` -- exact match to
`01-native-moments-and-fibre-torsion.md` equation (14). y-steep exclusion at
`m=7`, same index the referee used. x-steep: no exclusion found for
`m=0..10`.

## Point 3: (u,v;r,s) = (1,2;3,4) -- varies r as well

`ru,rv = 3,6`. Column count = 44. y-steep `(A,B,N)=(5,3,8)`, x-steep
`(P2,Q2,N2)=(3,1,4)`.

| M | homog rank | cols | y-steep Lambda(P^m) | y aug rank | x-steep Lambda(P^m) | x aug rank |
|---|---|---|---|---|---|---|
| 0 | 0 | 44 | 0 | 0 | 0 | 0 |
| 1..5 | 0 | 44 | 0 | 0 | 0 | 0 |
| 6 | 0 | 44 | **-3** | **1** | 0 | 0 |
| 7..10 | 0 | 44 | 0 | 1 | 0 | 0 |

y-steep exclusion at `m=6`. x-steep: no exclusion found for `m=0..10`
(separately re-checked to `m=20` in development, still all zero; not
re-run here to keep the deliverable script's scope fixed).

## Pattern across the three points

At every point, on both branches, at every `M` tested: **`homog rank = 0`**,
strictly below `column count`, from `M=0` on. It never climbs. The only
thing that moves is the scalar `Lambda_gamma(P^m)` sequence, which is
independent of the column count and of `s` entirely (it depends only on
`(u,v,r)` through the branch, not on the mate's rectangle at all).
