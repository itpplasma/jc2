# Affine B4 residual-sector control

20 September 2026. This is a bounded exact control for the affine actions
specified in the task. It is not a geometric source construction and it is
not a universal obstruction for B4 actions.

## Frozen inputs and result

The task-start repository HEAD was frozen before reading the candidate source
at

    e145c6222a27ecc428df3f59e0f3014339a0ba2d

The coordinator advanced the shared branch to 682c65de while this uncommitted
work was being checked; no authoritative files were changed here. The replay
uses the exact checker hash below and is independent of that unrelated
advance.

The context obstruction C/22 was byte-stable at

    205dffd6f24004504ababc53dc50b38af2548f38db3ba1f05bb0426d674a95b9

The exact checker written with this ledger is

    check_affine_braid_residual.py
    SHA-256 c28abfd57c3992e10589a540f515d30e6162c499747a4b94ea905d1da1dd4351

Let

    G = B4 = <a,b,c | aba=bab, bcb=cbc, ac=ca>.

For an odd prime p, use the action on Omega_p = F_p^2

    a(x,y)=(x,y+x),
    b(x,y)=(x-y,y),
    c(x,y)=(x,y+x-1).

Let s0=(0,0), H_p=Stab_G(s0), and let N_allfixed be the normal closure
in H_p of every lift t g t^{-1}, for g in {a,b,c}, for which t^{-1}s0
is fixed by g. The exact bounded results are

| p | |Omega_p| | Schreier generators | fixed lifts | H1(H_p/N_allfixed; Z) |
|---:|---:|---:|---:|:---|
| 3 | 9 | 19 | 9 | Z |
| 5 | 25 | 51 | 15 | Z |

Thus the all-fixed quotient has nonzero abelianization for both tested
actions. In particular C4, which would require the normal closure of the
retained fixed lifts to be all of H_p, fails for these two canonical
presentation/action inputs: the retained normal closure is contained in
N_allfixed, so its trivial quotient could not surject onto the displayed
nontrivial quotient.

This is a negative C4 test, not a claim that either action is realized by a
Keller source. A zero computation here would not prove C4, since a quotient
could have zero first homology while remaining nontrivial.

## Exact action checks

With homogeneous column coordinates, the three integral affine matrices are

    A = [[1,  0, 0], [1, 1, 0], [0, 0, 1]],
    B = [[1, -1, 0], [0, 1, 0], [0, 0, 1]],
    C = [[1,  0, 0], [1, 1,-1], [0, 0, 1]].

Direct integer matrix multiplication gives

    ABA=BAB,  BCB=CBC,  AC=CA.

The checker also evaluates every relator on every state for p=3,5, so the
finite action is not being inferred just from the matrix identities. The
fixed sets are exactly

    Fix(a) = {(0,y): y in F_p},
    Fix(b) = {(x,0): x in F_p},
    Fix(c) = {(1,y): y in F_p}.

They therefore contribute 3p fixed-lift filling cells.

For the folded-kernel and pure-image conditions, direct composition gives

    a c^(-1)(x,y)=(x,y+1),
    (a c^(-1))^2(x,y)=(x,y+2),
    b^2(x,y)=(x-2y,y).

Here pi(a)=(12) and pi(c)=(34), so u=a c^(-1) has permutation (12)(34)
and is not itself pure. It is in the folded-kernel ker(B4 -> B3) obtained
by imposing a=c. Its conjugate by b is also in that normal kernel, and

    b u b^(-1)(x,y)=(x-1,y+1),
    (b u b^(-1)) u^(-1)(x,y)=(x-1,y).

Thus u and its b-conjugate generate all translations of F_p^2, proving that
the folded-kernel image is transitive for every p. The square u^2 is pure,
as is b^2. Starting at (0,0), powers of u^2 reach y=2, powers of b^2 then
change x by multiples of -4, and powers of u^2 finish at any prescribed y.
Since p is odd, 2 and 4 are units in F_p. Hence the pure image is transitive
for every odd p. The checker independently confirms this pure-orbit
statement for p=3,5 using the two pure words and their inverses; the
folded-kernel statement is the displayed elementary translation calculation.
Together these verify the two necessary transitivity restrictions used in
C/22, while the homology calculation below detects a surviving C4 failure.

## The finite presentation and N_allfixed

The presentation 2-complex has one vertex, three oriented 1-cells, and the
three relator 2-cells. The transitive action gives the cover corresponding
to the right cosets H_p backslash G. A state is represented by t with

    q=t^(-1)s0.

Appending a letter g sends q to g^(-1)q, which is the inverse-letter
transition used by the checker. A loop t g t^(-1) lies in H_p exactly when
q is fixed by g. Consequently attaching one 2-cell along every such fixed
loop is precisely quotienting H_p by the normal closure N_allfixed; no
subgroup list is enumerated.

### Schreier calculation

Breadth-first traversal of the p^2-state graph supplies a transversal t_q.
For each oriented edge q -> q' labelled g, the corresponding Schreier
generator is

    t_q g t_q'^(-1),

unless the edge is in the chosen tree. The number of non-tree generators is

    3p^2-(p^2-1)=2p^2+1,

namely 19 and 51 for p=3 and p=5. The rows are the exponent-sum vectors of
t_q r t_q^(-1) for all three relators r and of t_q g t_q^(-1) for all
fixed states q and g. Smith normal form gives the following exact integer
data:

| p | relation rows | columns | integral row rank | Smith quotient |
|---:|---:|---:|---:|:---|
| 3 | 36 | 19 | 18 | Z |
| 5 | 90 | 51 | 50 | Z |

There are 3p^2+3p rows: three lifted relators at every state and the 3p
fixed fillings. The Smith diagonals have no nonunit torsion factors.

### Independent cellular boundary calculation

The checker separately builds the lifted cellular chain complex. It has

    C0 = Z^(p^2),       C1 = Z^(3p^2).

It forms the exact incidence matrix d1, chooses an undirected spanning tree,
and uses the resulting fundamental cycles as an integral basis of ker(d1).
This basis has 2p^2+1 columns. Each lifted relator boundary and each
fixed-edge loop is checked to lie in ker(d1), converted to tree-cycle
coordinates, and passed to an independent Smith-normal-form computation.
Its invariant factors agree with the Schreier calculation in both rows of
the table. Thus the Z result is from the cover-cell boundary matrix as well
as from rewriting, not from a synthetic rank assertion.

## Scope and remaining cautions

The checker runs only p=3 and p=5. The elementary action and pure-orbit
argument was proved for all odd p, but no all-prime formula for
H1(H_p/N_allfixed; Z) is asserted. The coincidence of free rank one at the
two tested primes is not extrapolated. In particular, no puncture-orbit or
cover-of-a-torus heuristic replaces the boundary matrix; extension and
transgression effects are exactly what the two calculations retain.

No subgroup enumeration, prime growth scan, C4/C5 universal claim, geometric
monodromy adapter, or positivity statement is supplied here. The actions
pass the stated necessary transitivity tests, but that does not make them
actual plane/Keller covers. Conversely, their exact nonzero H1 is already
enough to rule out C4 for these finite presentation/action instances.

This group calculation also supplies no plane Euler identity or intersection
rank formula. The plane gate still requires the separate identity

    chi(W_tilde)=1-chi(Sigma)=mu chi(W),

and C3 alone does not identify
2c-chi(Sigma)-b1(boundary W) with the rank of an intersection map.

## Replay

From the frozen checkout, run

    python3 -m py_compile research/frontier-global-20260920/C/check_affine_braid_residual.py
    python3 research/frontier-global-20260920/C/check_affine_braid_residual.py

The bounded replay exits 0 and prints

    p=3: vertices=9, cycle/Schreier generators=19, H1(H/N_allfixed) = free_rank 1, torsion ()
    p=5: vertices=25, cycle/Schreier generators=51, H1(H/N_allfixed) = free_rank 1, torsion ()
    PASS: affine B4 relations and transitivity for p=3,5; independent Schreier and cover-cell H1 matrices agree.
