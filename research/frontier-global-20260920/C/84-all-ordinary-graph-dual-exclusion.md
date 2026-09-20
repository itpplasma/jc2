# Exclusion of the all-ordinary polynomial graph-dual family

21 September 2026. INTEGRATION CANDIDATE / author composition, requiring
fresh review before promotion. Research target snapshot specified by the
controller: `origin/main@38a47ffc`. No repository edits or status changes.

## Theorem and exact scope

Fix `n>=4`, put `m=n-2` and `r=n-1`, and write

    f_c(z)=z^n+sum_(j=2)^(n-1)c_j z^j,
    D_c={(a,b): f_c(z)+az+b has a multiple root},
    q_(c,t)(z)=
      [f_c(z)-f_c(t)-f_c'(t)(z-t)]/(z-t)^2,
    H_c(t)=f_c''(t) disc_z(q_(c,t)).

Assume `H_c` is squarefree. Equivalently in the C/70--77 scope, `D_c` is
the irreducible affine dual of the polynomial graph and has exactly

    m=n-2 ordinary cusps,
    binom(m,2) ordinary nodes,

with no cusp/bitangent coincidence, multiple tangency, or other affine
singularity. Then `D_c` cannot be the complete nonproper divisor of a
nontrivial Keller source satisfying the reviewed retained-normal-generation
condition C4.

This is a theorem only for this all-ordinary graph-dual family. It says
nothing about nonsquarefree `H_c`, degenerate flexes/bitangents, other
irreducible curves, reducible divisors, or unrestricted JC2.

## 1. The actual marked braid group and peripheral subgroup

The all-ordinary marked-isomorphism packet and its fresh review prove, using
the generic seed C/76 and embedded-pair triviality over the full squarefree
locus, that the literal root map induces

    nu_*: pi_1(A2\D_c) ~=> B_n.                         (1)

A positive curve meridian maps to a positive half twist. This is an actual
marking through the polynomial roots, not merely an abstract isomorphism of
groups.

C/70 and C/77 prove for the same squarefree `H_c` that the root image of the
oriented normal peripheral group over `D_c^reg` is the entire half-twist
centralizer. Combining this with (1), and choosing the base meridian
`a=sigma_1`, gives

    Gamma=C_(B_n)(a).                                   (2)

Let `Omega` be the connected finite sheet set of an alleged source cover,
`mu=|Omega|>1`, and let

    R subset Fix(rho(a))

be the actual retained labels along the chosen smooth normal fibre. The
retained local system is invariant under actual peripheral monodromy, hence
under `rho(C_(B_n)(a))` by (2). For every conjugate half twist
`s=gag^-1`, define

    R_s=rho(g)R.                                        (3)

This is independent of `g`: two choices differ by an element of the full
centralizer, which preserves `R`. It is equivariant,

    rho(h)R_s=R_(hsh^-1),

and `R_s subset Fix(rho(s))`, with common cardinality `d=|R|`.

## 2. Actual local retained labels

We now verify the source-label premise left conditional in C/64--66. This
uses the actual normalization and paths; abstract pair conjugacy by itself
would not suffice.

Choose a singular point `q` and a small ball, with all paths transported to
one local sheet fibre. A local meridian around a smooth branch point is a
conjugate `s=gag^-1`, where `g` is represented by the path in `D_c^reg`
from the global normal basepoint to that branch point. Parallel transport of
the retained degree-one normalization components along this very path sends
`R` to `rho(g)R=R_s`. Thus (3), whose independence was established from the
actual peripheral group, is exactly the geometric branch label used by
C/31—not a newly assigned group-theoretic subset.

At an ordinary node there are two analytic branches with two normalization
parameters. Let their positive meridians be `s,t`. The literal polynomial
root model has two disjoint double-root collisions, so `s,t` are disjoint
half twists. C/31's local formula uses the two branch labels separately,
which by the preceding path argument are exactly `R_s,R_t`. Since each is
already fixed by its meridian,

    n_q=|Fix(rho(<s,t>)) intersect R_s intersect R_t|
       =|R_s intersect R_t|.                            (4)

At an ordinary cusp there is one analytic branch but a transverse slice has
two positive meridians `s,t`. In the polynomial-root `A_2` model they are
half twists sharing one endpoint. The two nearby slice points lift to two
points on the same punctured normalization branch. Transport between them
along that branch carries the actual retained local system from the
`s`-view to the `t`-view.

Let `F=Fix(rho(<s,t>))` and let `S_q` be C/31's single branch-retained set.
For a label in `F`, connector ambiguity disappears because the entire local
group fixes the label. Moreover C/31/C/62's finite-normalization argument
says that its degree-one section is a copy of the whole local ball; the
pullback missing divisor either contains the irreducible cusp branch or does
not. Hence retention is constant along its punctured smooth locus and at the
endpoint. Therefore, in the actual common frame,

    F intersect S_q = F intersect R_s = F intersect R_t. (5)

This is precisely C/64's cusp compatibility (C). It does not assert
`R_s=R_t` away from `F`. Since `R_s intersect R_t subset F`, (5) gives

    n_q=|R_s intersect R_t|                             (6)

also at a cusp.

The local `A_2` and `A_1 x A_1` root models further show that every cusp
ordered pair is ambient-conjugate to an adjacent Artin pair and every node
pair to a disjoint nonadjacent pair. Equivariance of (3) therefore makes the
cardinalities in (6) constant on cusps (`k_adj`) and those in (4) constant
on nodes (`k_dis`). No simultaneous assignment of all singularities to the
pairs of one fixed chain is assumed.

## 3. Euler characteristic becomes retained support weight

The normalization of `D_c` is `A1`. With `r=n-1`, its singularity data are

    number of cusps = r-1,
    nu=number of nodes=binom(r-1,2),
    beta=(r-1)+2nu=(r-1)^2.

Thus

    chi(D_c^reg)=1-beta,    chi(A2\D_c)=nu.

C/31, as repaired and reviewed in C/62, applies to the actual affine Keller
source and its finite normalization. With (4)--(6), its exact Euler equation
is

    1=mu*nu-r(r-2)d+(r-1)k_adj+nu*k_dis.                (7)

Choose any standard Artin chain `g_1,...,g_r` in the marked `B_n`, and put
`R_i=R_(g_i)`. Adjacent and nonadjacent standard pairs have the two displayed
intersection cardinalities, so

    sum_(i<j)|R_i intersect R_j|
       =(r-1)k_adj+nu*k_dis.                            (8)

For each `x in Omega`, let

    ell(x)=#{i:x in R_i},      s(x)=r-ell(x).

No point lies in every `R_i`, since it would be fixed by all standard
generators and hence be a singleton orbit in the transitive action of degree
`mu>1`. Thus `s(x)>=1`. Double counting memberships and pair intersections,
using

    binom(r-ell-1,2)
      =binom(r-1,2)-(r-2)ell+binom(ell,2),

turns (7)--(8) into the exact identity

    sum_(x in Omega) binom(s(x)-1,2)=1.                 (9)

This also handles `R=emptyset`: no nonemptiness is silently assumed.

Let

    t(x)=#{i:rho(g_i)x!=x}.

Because `R_i subset Fix(rho(g_i))`, every moving standard generator is an
unretained test, so `t(x)<=s(x)`. Therefore (9) gives

    W=sum_x binom(max(t(x)-1,0),2) <= 1.                (10)

## 4. Pure-braid contradiction

The Keller retained-sheet condition C2 makes `R` nonempty. For the point
stabilizer `H<B_n` of such a retained sheet, the actual Keller C4
condition says that `H` is normally generated by its retained meridian
lifts. These are a subset of the half twists lying in `H`. The braid-strand
obstruction C/22 (with its independent review C/23) consequently forces

    rho(P_n) transitive on Omega.                        (11)

C/60 and its PASS review C/61 prove for every finite nontrivial transitive
`B_n` action, `n>=4`, that (11) implies

    W>=2.                                                (12)

Equations (10) and (12) contradict one another. Hence no actual source in
the stated all-ordinary graph-dual family satisfies all the necessary Keller
conditions.

## Dependency and scope record

The logical chain is:

    C/76 + its PASS review
      -> all-ordinary marked-isomorphism packet + PASS review
      -> actual marked B_n complement (1);
    C/70 + C/77 -> actual peripheral centralizer (2);
    C/31 + C/62 -> local source labels and Euler;
    the local normalization argument above -> (4)--(6);
    C/64 + C/66 algebra -> W<=1;
    C4 + C/22--23 -> P_n transitive;
    C/60 + C/61 -> W>=2.

MODE / RESULT: INTEGRATION CANDIDATE / complete exclusion at the declared
all-ordinary squarefree scope.

FIRST GAP: none in the composition, subject to fresh review of this exact
local-label application and dependency pins.

NON-CLAIMS: no nonsquarefree member, no arbitrary dual curve, no reducible
nonproper divisor, no weakening of C4, and no unrestricted JC2 theorem.
