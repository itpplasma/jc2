# Independent check of the disjointness-only countercontrol

I checked the §4 construction directly from its displayed polynomials. Write
`f_{a,b}(Y)=Y^4-(4/3)Y^3+4a^2Y-b` and
`g_a(Y)=a^2+Y^3-Y^2`. The scheme fibre of `pi` is the roots of `f`, with
multiplicity; deleting `M` removes exactly those roots at which `g=0`.
Consequently the complete set-theoretic retained fibre, at every target
including collision and boundary-intersection strata, is

    { (a,y) : f_{a,b}(y)=0, g_a(y)!=0 },
    n(a,b) = sum over distinct roots y of f_{a,b} of 1_{g_a(y)!=0}.

This is a uniform exact count, not a count inferred from generic degree. At
`(a,b)=(0,0)`, `f=y^3(y-4/3)` and `g=y^2(y-1)`: the distinct root 0 is
omitted and `4/3` is retained, so `n=1`. At a target outside `pi(M)`, none
of the four roots is omitted; outside the branch locus they are distinct,
giving `n=4`.

The boundary parametrization checks by substitution: for
`x=t(1-t^2), y=1-t^2`, `R=x^2+y^3-y^2=0` and
`Q=(1-t^2)^3(9t^2-1)/3`. The parametrization is birational onto `M`:
`x^2=y^2(1-y)` is irreducible over `C(y)` since `1-y` has odd valuation
at `y=1`; away from `x=0` the sign of `t` is determined by `x/y`, and the
only duplicated parameter values are `t=1,-1`, both mapping to `(0,0)`.
The partial derivatives `R_x=2x`, `R_y=y(3y-2)` show that `(0,0)` is the
only affine singularity. Thus its normalization has one node and
`chi(M)=chi(A1)-1=0`; additivity gives `chi(A2\\M)=1`.

On the normalization, `deg_t x=3` and `deg_t Q=8`; the generic degree of
the map to `D=pi(M)` divides both, hence is one. At the generic boundary
point, `Q_y=4R` vanishes simply in the normal direction (the boundary is
reduced and smooth there), so the omitted point has ramification index two.
The other two sheets are retained generically; hence generic retained count
is two. Together with the target-origin count one, this falsifies only the
proposed divisibility consequence from disjoint missing primes, `chi(U)=1`,
and even generic retained count.

Scope check: `U` is `A2\\V(R)`, not the original plane; `M` is nodal, not a
smooth `A1`; this is one missing prime and therefore does not address a
requirement `r>=2`. It is not a Keller source. No stronger source claim is
deduced.

Provenance: reconstructed from `research/coord-20260926/connector-global-bridges/proofs.md`
§4 at base commit `ed9230009c89fd517192009ba057ac9b87f4ecdd`; source file
SHA-256 `7f79b5109e504c8595a33b6c02d6de3ed37401623d0cdb5738871e4ed689ed96`.
