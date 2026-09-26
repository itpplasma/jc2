# q=3, e=1 finite-support specialization

Consumer: W16_SCOPE_ASSEMBLY. Scope: one actual missing prime, q=3, e=1,
with the normalized support contained in {2,3,5}, b_1=0 and at least one of
b_2,b_3 nonzero. The chart and source are unchanged:

    x=u^-3,  y=u^4(c-beta(u^-1)),  P,Q in C[x,y], J(P,Q) in C*.

This is a specialization of the reviewed conjugate-infinity theorem, not a
fresh review or a source/cover transfer.

## Exact budget and terminal consequences

For support {2,3,5}, descending gcd drops are computed from n=4. A supported
5 makes the drop 3->1 at k=5 and costs 5(3-1)=10. Supported 3 then 2
make no further drops. If 5 is absent and 3 is present, the first drop is at
3 and costs 3(3-1)=6. If the only supported index is 2, its cost is 2(3-1)=4.
Thus

| support condition | B_beta | s=3 | bound for F, D=deg_y F, A=deg_x lc_y F |
|---|---:|---:|---|
| b_5 != 0 (with b_2 or b_3 required by admission) | 2 | 3 | 9A <= 2D |
| b_5=0, b_3 != 0 | 6 | 3 | 9A <= 6D |
| b_5=b_3=0, b_2 != 0 | 8 | 3 | 9A <= 8D |

At equality, 3 divides D. The last row is permitted by the stated support
condition. All rows have B_beta>0, so the positivity obstruction does not
exclude any of these profiles by itself.

For terminal degrees deg_y(P)=d h, deg_y(Q)=d k, gcd(h,k)=1, h,k>=2,
with common leading factor rho of degree R, the same full-source bound gives
9R<=B_beta*d, with equality forcing 3|d. The existing terminal adapter's
G=gcd(d,R)>=3 implies R>=3, hence only the coarse lower bounds d>=14,
5,4 in the three rows above. These are necessary conditions, not
contradictions.

## Falsifier check and remaining obstruction

The exact support restriction and B_beta positivity do not establish a
singleton exclusion: the scalar terminal constraints remain consistent. For
example, in the B_beta=2 row, d=15,R=3,h=2,k=3 has G=3 and 9R=27<=30;
this is only a scalar control and is not claimed to come from source
polynomials. It shows why another leading-coefficient estimate of this same
form cannot close the capsule without a new coefficient-array or endpoint
condition.

The required next discriminator is therefore still source-level: use the
same finite P,Q arrays and all literal membership conditions at c=0 and the
u=0 reduction, together with exact nonzero J, to rule out or contract the
positive-budget profiles. No such contraction is proved here. The existing
bound remains valid for r=1 and does not assume a second prime; it supplies
no inference r>=2.

Status: precise block for the requested exact-J step; the q=3 specialization
and its complete scalar consequences above are established conditional on
the reviewed theorem. No graph/queue state or parent status is changed.
