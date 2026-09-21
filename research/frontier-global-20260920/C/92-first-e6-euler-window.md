# First nonordinary graph-dual stratum: exact obstruction

21 September 2026. FALSIFY/REPAIR packet at research main `32db1437`.
No repository edits, fingerprint scans, or promotion. Scope: one double root
of `f''` (one `E_6` branch), all other flexes and bitangencies ordinary and
separated.

## Outcome

The literal polynomial-root map remains surjective onto `B_n` under a mild
generic-fibre hypothesis, but it need not be injective on a degenerate
slice. The control `f(z)=z^n` already has torus-knot complement group
`<x,y | x^(n-1)=y^n>`, mapping onto `B_n`, and is not `B_n` for `n>=4`.
Thus C/79's marked isomorphism cannot be continued across the nonsquarefree
boundary by deformation alone.

For the first `E_6` stratum, the source Euler equation has an exact repaired
form. Relative to the ordinary retained support sum, it subtracts the number
of sheets failing all three retained tests in the local three-half-twist
cluster. This destroys the implication `W<=1`; a new **punctured support
theorem** would be required. The ordinary C/60 theorem does not supply it.

## 1. Geometry of a double flex

Write

    f(z)=z^n+sum_(j=2)^(n-1)c_j z^j,
    h(t)=(-f'(t),t f'(t)-f(t)),
    n>=4,   r=n-1.

Suppose `t=0` (after translation) is a double root of `f''`, with

    f''(0)=f'''(0)=0,       f''''(0)!=0,                (1)

and no simultaneous bitangent or higher degeneracy there. In the standard
target coordinates used for ordinary cusps, the normalization has leading
terms

    X=lambda t^3+O(t^4),       Y=kappa t^4+O(t^5),
    lambda*kappa!=0.                                      (2)

It is therefore the unibranch `(3,4)` singularity, analytically `E_6`.
Its delta invariant is `3` and it has one normalization point.

A small smoothing of (1) gives two ordinary cusps and one ordinary node.
Their total delta invariant is `1+1+1=3`, and their normalization-point
count is `1+1+2=4`. Thus the degeneration preserves arithmetic genus but
reduces the number of punctures of the affine normalization by three. If the
ordinary graph-dual had

    r-1 cusps,       nu=binom(r-1,2) nodes,

the first degenerate stratum has

    r-3 ordinary cusps,   nu-1 ordinary nodes,   one E_6. (3)

Accordingly

    chi(A2\D)=nu-1,
    beta'=(r-1)^2-3,
    chi(D_reg)=1-beta'=4-(r-1)^2.                        (4)

These are topological changes, not a constant-ledger deformation.

## 2. The local root braid and retained label

At the `E_6` point the polynomial acquires one root of multiplicity four.
A transverse generic `b`-line has three meridians whose root braids are a
three-edge vanishing tree on those four roots. After a local braid marking
write them as an adjacent Artin triple

    a_1,a_2,a_3 in B_4 subset B_n.                      (5)

The local group is the image of the `(3,4)` torus-knot group; its root map
onto this `B_4` subgroup is not an isomorphism in general.

Assume, only for the Euler calculation below, that the global action factors
through a marked `B_n` root map and that full-centralizer transport supplies
equivariant retained sets `R_s`. Let `R_1,R_2,R_3` be those for (5). The
`E_6` singularity has one analytic branch. C/31's finite-normalization
argument extends verbatim to any irreducible branch: on a sheet fixed by the
full local group, retention is constant along its punctured normalization.
Therefore its actual local count is

    n_E=|R_1 intersect R_2 intersect R_3|.               (6)

Indeed the intersection is already fixed by all three generators; conversely
the one branch-retention condition agrees with each transported `R_i` on
the local fixed set. This is the three-meridian analogue of C/67's repaired
ordinary-cusp compatibility.

## 3. Exact degenerate Euler identity

Choose a standard Artin chain `g_1,...,g_r` in the ambient marked `B_n` so
that the local cluster is `g_p,g_(p+1),g_(p+2)`. Put `R_i=R_(g_i)`, all of
cardinality `d`. Define

    s(x)=#{i:x notin R_i},
    T=sum_x binom(s(x)-1,2),
    C_E=|Omega \ (R_p union R_(p+1) union R_(p+2))|.    (7)

In the ordinary family, C/64's algebra gives

    T=mu*nu-r(r-2)d+sum_(i<j)|R_i intersect R_j|.       (8)

For the degeneration, (4) changes the two smooth coefficients by

    mu*nu -> mu*(nu-1),
    -r(r-2)d -> -r(r-2)d+3d.                           (9)

The two cusp counts and one node count belonging to the cluster disappear;
their three pair intersections are replaced by (6). All other ordinary
local terms remain. Hence C/31's exact source Euler equation becomes

    1=T-[mu-3d
          +|R_p intersect R_(p+1)|
          +|R_p intersect R_(p+2)|
          +|R_(p+1) intersect R_(p+2)|
          -|R_p intersect R_(p+1) intersect R_(p+2)|]
     =T-C_E.                                             (10)

The bracket is exactly `C_E` by inclusion--exclusion. Equivalently, (10) is
the pointwise nonnegative identity

    1=sum_x [binom(s(x)-1,2)
             -1_{x fails all three E_6 retained tests}]. (11)

Nonnegativity holds because the subtracted indicator can be one only when
`s(x)>=3`, whose binomial contribution is at least one.

Equation (10) is the precise failure of the ordinary proof. It gives

    T=1+C_E,

not `T=1`; since ordinary moved support weight is only bounded above by `T`,
C/60 no longer contradicts it. For `n=4` (`r=3`) the summand in (11) is
identically zero, so the Euler equation is immediately impossible. For
`n>=5`, other standard generators can contribute positive weight and no
contradiction follows from C/60 alone.

## 4. Surjectivity survives; injectivity does not

For any fixed `f` for which a generic `a` gives `n-1` simple critical points
with distinct critical values, project the plane complement to the `a`-line.
The meridians in a generic `b`-fibre map under the literal root map to the
half twists along a distinguished vanishing tree on the `n` roots. Half
twists along the edges of any spanning tree generate `B_n`. Therefore

    pi_1(A2\D_f) ->> B_n                               (12)

is surjective. This argument includes the first `E_6` stratum and also
`f=z^n`: degeneracy occurs only at exceptional `a`, while generic `a` has
simple critical points and a spanning vanishing tree.

Injectivity cannot be inferred. For `f=z^n`,

    D_f: const * a^n + const * b^(n-1)=0

is a weighted homogeneous `(n-1,n)` cusp. Radial weighted retraction gives

    pi_1(A2\D_f)=<x,y | x^(n-1)=y^n>,                  (13)

the `(n-1,n)` torus-knot group. Its root map onto `B_n` is the standard map
from the braid group at infinity (periodic elements to roots of the full
twist). For `n>=4` it is not an isomorphism: the torus-knot group has
cohomological dimension `2`, whereas `B_n` has cohomological dimension
`n-1>=3`. Thus its kernel is nontrivial.

Locally, an `E_6` point carries the same `(3,4)` torus-knot-to-`B_4`
surjection. Smoothing it into two cusps and a node adds the relations that
turn that local vanishing configuration into the ordinary braid relations.
There is no general reason the remaining global ordinary singularities kill
the local kernel. The `n=5` sampled fingerprint is evidence that they do in
that one example, not a proof for the entire stratum.

## 5. Exact next theorem needed

There are two distinct possible repairs:

1. **Marked group repair.** Prove by a stratum-level van Kampen argument that
   the other ordinary singularities normally kill the kernel of the local
   `T(3,4)->B_4` map, yielding the global marked isomorphism with `B_n` for
   every point of the one-`E_6` stratum. Equisingular triviality can then
   propagate within that stratum, but not across to the ordinary locus.
2. **Weighted support repair.** For finite transitive `B_n` actions with
   transitive pure-braid image, prove the punctured inequality

       sum_x [binom(max(t(x)-1,0),2)
              -1_{the three selected generators all move x}] >=2, (14)

   or a retained-set variant strong enough for (11). C/60 proves the same
   inequality without the subtraction and therefore does not imply (14).

Either repair is new. The present packets supply neither.

## 6. Consecutive-window obstruction outside the `B_5` residue

Using all consecutive triples at once closes `n=4` and every `n>=6`. The
single residual finite-action case `n=5` is assigned to a separate worker and
is not claimed here.

### Theorem

Let `rho:B_n->Sym(Omega)`, `n>=4`, be a finite nontrivial transitive action
whose pure-braid image is transitive. Put `r=n-1`. Suppose there is a
`B_n`-equivariant family of equal-cardinality subsets

    R_s subset Fix(rho(s))

indexed by conjugate half twists. For a standard chain write `R_i=R_(g_i)`,

    s(x)=#{i:x notin R_i},
    T=sum_x binom(s(x)-1,2).

For any consecutive triple put

    C_j=Omega \ (R_j union R_(j+1) union R_(j+2)).

Then, if `n=4` or `n>=6`,

    T-|C_j| != 1.                                      (15)

Thus the exact first-`E_6` Euler equation (10) is impossible in those degrees
once the action really factors through the marked `B_n` and C4 supplies
pure-braid transitivity.

### Counting all consecutive windows

All ordered consecutive Artin triples are conjugate in `B_n`. Equivariance
therefore gives a common cardinality

    |C_1|=...=|C_(r-2)|=:c.                             (16)

For a point failing `s=s(x)` retained tests, the number `q(x)` of consecutive
length-three windows contained in its failed-index set satisfies

    q(x)<=max(s-2,0)<=binom(s-1,2).                     (17)

The first inequality is sharp only when the failed indices form one run;
splitting them into several runs decreases the number of contained windows.
Double counting `(x,j)` with `x in C_j` gives

    (r-2)c=sum_x q(x)<=T.                               (18)

If `T-c=1`, then

    (r-3)c<=1.                                         (19)

When `r>=5`, (19) forces `c=0`, hence `T=1`. Since
`R_i subset Fix(g_i)`, the ordinary moved support weight `W` is at most `T`.
This contradicts C/60--61, which gives `W>=2` from pure-braid transitivity.

When `r=3`, there is only one triple. Pointwise,

    binom(s(x)-1,2)=1_{x in C_1},

because `s(x)<=3`; hence `T-c=0`, not one.

For `r=4` (`n=5`), (19) leaves exactly the boundary `c=1,T=2`; no conclusion
about that boundary is retained in this packet.

### Consequence for the first degeneration

Under the conditional marked assumptions of Sections 2--3, the exact source
Euler equation is `T-C_E=1`, while `C_E` is one of the `C_j`. C2--C4 and
C/22 give pure-braid transitivity, so the theorem contradicts that equation
for `n=4` and every `n>=6`.

This closes those degrees without local triple transitivity. It does **not**
settle the `n=5` boundary, show that an arbitrary complement action factors through the
root quotient, that the degenerate peripheral image is the full centralizer,
or that the root-map kernel acts trivially. Those are precisely the remaining
geometric/group-marking obligations.

## Frontier record

MODE / RESULT: FALSIFY/REPAIR. Root-map surjectivity survives the first
degeneration. The modified support-weight exclusion is proved for `n=4` and
`n>=6`; `n=5`, marked factorization/isomorphism, and peripheral transport are
separate obligations.

FIRST GAP: control the kernel contributed by the local `E_6` torus-knot
group and prove the needed degenerate peripheral transport; separately close
the assigned `n=5` finite-action boundary.

SURVIVING CONDITIONAL SUFFIX: if a marked `B_n` factorization/isomorphism and
peripheral-centralizer transport are independently proved on the one-`E_6`
stratum, (10)--(11) and Section 6 exclude the source for `n=4` and `n>=6`.

NON-CLAIMS: no fingerprint theorem, no equisingular crossing of strata, no
unconditional first-`E_6` exclusion, no multiple-bitangent result, and no
unrestricted JC2.
