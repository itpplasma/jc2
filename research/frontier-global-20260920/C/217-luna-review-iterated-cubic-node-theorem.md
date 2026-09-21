# Independent audit: iterated-cubic uniform node theorem

VERDICT: PASS (scoped to the stated target-curve theorem)

REVIEWED INPUT:

- `/home/ert/proj/jc2-scratch.WuqWEE/sol-iterated-cubic-node-theorem.md`
- SHA-256 `431ee9863a9e571b23f23ef9ad768a9d8a627f8e2e6dd5a3bf13bfdd8f9cedb3`

I audited the recurrence, endpoint branches, the cubic inverse-branch ODE
and monodromy residual argument, the Wronskian exclusion of triple points,
and the projective infinity delta calculation.  No source, complement-group,
Keller, or marked-path claim was used.

FIRST BAD BRIDGE: none in this scope.

## Recurrence and endpoint germs

The degree induction is correct: multiplication by `p'` raises degree by two
and integration raises it by one, so `deg(F_k)=3k+1` with nonzero leading
coefficient.  Since t satisfies the monic cubic

    t^3-(3/2)t^2-3p(t)=0,

the map to its image is finite.  This does not require a separate properness
assumption.

Repeated integration by parts gives, for `p(a)=p(b)=u`,

    F_k(b)-F_k(a)=(-1)^k/k! * integral_a^b (p(t)-u)^k dt.

Every boundary term has a factor `p-u`, and the last derivative is
`F_0'=1`, so the displayed identity has the correct sign and factorial.
At `u=0`, `p(t)` has constant nonzero sign on `(0,3/2)`; at `u=-1/6`,
`p(t)+1/6=(t-1)^2(2t+1)/6` has constant nonzero sign on `(-1/2,1)`.
Thus the third root is not the endpoint image, for every `k`.

Near either critical parameter the two coalescing roots have `p-p(c)` of
order two, while the same integral over the short interval has a nonzero
term of order `2k+1`.  After subtracting the analytic function of the first
coordinate represented by the even/tangent part, the primitive branch has
orders `(2,2k+1)`.  Hence each endpoint is a unibranch `A_{2k}` with
`delta=k`.  The endpoint no-extra-branch assertion is exactly what the
two finite integrals establish.

## ODE and residual-polynomial step

The substitution `x=12u+1`, `z=t-1/2` gives `4z^3-3z=x`.  Its inverse
branches satisfy

    L0=(1-x^2)D^2-xD+1/9.

Along a branch, `D F_m(t_i)=F_{m-1}(t_i)/12`, hence
`D^k Y_ij=12^{-k}(t_i-t_j)`.  The operator identity

    D^k L_k = L_0 D^k,
    L_k=(1-x^2)D^2+(2k-1)xD+(1/9-k^2)

checks coefficientwise: the `D^{k+1}` coefficient is `-x`, and the
`D^k` coefficient is `1/9`.  Therefore `D^k(L_kY_ij)=0`, so on a simply
connected branch domain `L_kY_ij` is a polynomial of degree at most `k-1`.

The monodromy point is sound and does not silently assume a common basis.
The cubic map has monodromy `S3`; for each pair there is a based loop whose
permutation is that transposition.  Continuation sends
`Y_ij` and `L_kY_ij` to their negatives.  The latter, already a polynomial in
the single-valued coordinate `x`, analytically continues to itself.  Thus it
equals its negative and is zero.  This is the needed residual-polynomial
argument; no assertion that all monodromy is trivial on a free basis is made.

There is also a useful dependency-minimizing check (not needed to validate
the printed proof).  Directly,

    D L_k = L_(k-1) D.

For `V_k=F_k(t_i(x))` and `R_k=L_kV_k`, this gives
`R_k'=R_(k-1)/12`, while `R_0=L_0(t_i)=1/18`.  On the branch tending to
`t=0,x=1`, `V_k(1)=V_k'(1)=0` and
`(1-x^2)V_k'' -> 0`; hence `R_k(1)=0`.  Induction yields the
branch-independent identity

    R_k=(x-1)^k/(18*12^k*k!)=p(t_i)^k/(18*k!).

Thus one may replace the S3 residual step by this direct identity if desired;
the frozen monodromy proof remains valid as written.

## Finite collisions and Wronskian

Away from `x=+-1`, the ODE is regular.  A zero of `Y_ij` with also
`D Y_ij=0` would force the solution to vanish identically by second-order
ODE uniqueness, contradicting
`D^kY_ij=12^{-k}(t_i-t_j)`.  Thus every non-endpoint collision has distinct
tangent slopes (`D Y_ij` is the corresponding slope difference divided by
12) and is an ordinary node.

For triple collisions, `Y_12` and `Y_13` are independent solutions of the
same `L_k` equation.  Near an endpoint where branches 1 and 2 coalesce,
`Y_12` tends to zero while `Y_13` tends to the nonzero endpoint difference
proved above.  Hence no constant linear dependence is possible.  Abel's
identity then makes their Wronskian nonzero at every ordinary point in the
continued branch domain.  A triple collision would make both solutions zero
at one such point, forcing the Wronskian to vanish, a contradiction.

Since p has at most three roots in every fibre, these statements exhaust
finite singularities.  They also imply generic injectivity: a generic image
point cannot have two preimages, since that would be a persistent collision;
equivalently, the finite map is birational.  The endpoint images have no
third preimage by the earlier integral calculation.

## Infinity and node count

With `n=3k+1`, the projective parametrization has one point at infinity,
because the degree-n homogenizations have the unique value `[0:1:0]` at
`t=infinity`.  In the chart there, with `tau=1/t`, the two local coordinate
functions have valuations `n-3` and `n`.  Their gcd is
`gcd(n-3,n)=gcd(3k-2,3k+1)=1`, so this is one plane branch with one
characteristic pair and

    delta_infinity=((n-3)-1)(n-1)/2=(n-4)(n-1)/2.

The projective image is irreducible and, after the preceding birationality,
has degree n; its normalization is P1.  The arithmetic-genus formula then
gives finite total delta

    (n-1)(n-2)/2 - delta_infinity = n-1 = 3k.

The two endpoint branches contribute `2k`.  All remaining finite
singularities are ordinary nodes and have delta one, so their number is
`3k-2k=k`.  The infinity contribution is thereby neither omitted nor
double-counted.

CONDITIONAL SUFFIX THAT SURVIVES:

The complete target-curve theorem in the packet follows for every `k>=1`.
Its stated non-claims remain necessary: this audit supplies no complement
group, marked source, Keller, or JC2 conclusion.

UNNECESSARY DEPENDENCIES:

No finite-group classification, Artin presentation, or source Euler input is
needed.  The printed proof uses only cubic monodromy as a permutation fact,
elementary ODE uniqueness/Abel identity, and the standard plane-branch
genus/delta formulas; the direct identity above can remove even that small
monodromy dependency.

NON-CLAIMS / REOPENING CONDITION:

Reopen if the recurrence, endpoint no-extra-branch calculation, the claimed
finite-map hypotheses, or the one-place infinity valuation changes.  No
repository or Git state was edited.
