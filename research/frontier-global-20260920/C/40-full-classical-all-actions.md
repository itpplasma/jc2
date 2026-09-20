# All permutation actions of full classical Burau images

21 September 2026. **AUTHOR PROOF; independent review pending.** Three
Sol-low discovery tasks supplied the primitive reduction and split/unitary
bounds; the controller repaired the small-field treatment, checked the
primary statements, and integrated this proof. Base: `1a06e620`.

## Theorem

Let G be a finite image of the three-dimensional reduced Burau
representation of B4 with parameter t satisfying t^4!=1. Assume either

* G contains SL3(F_q), with t in F_q and q>=7; or
* G preserves a nondegenerate Hermitian form over F_(s^2), contains
  SU3(F_s), and t has norm one, with s>=4.

For every nontrivial finite transitive G-set Omega and standard meridian a,

    |Omega|-3|Fix_Omega(a)| >= 2.                         (1)

Consequently none of these actions is canonical-quartic Keller monodromy:
C/31 would give 1=|Omega|-3d+sum n_p, where d<=|Fix(a)| and n_p>=0.
No assumption of C4, a natural vector orbit, or a parabolic stabilizer is
needed for (1). C/39 supplies actual infinite families meeting the image
hypotheses. This theorem does not assert that all Burau images meet them.

## Primitive quotient and scalar kernel

Write Omega=G/H and choose a maximal proper subgroup K containing H.
For Lambda=G/K and k=[K:H], C/37 gives

    |Omega|-3|Fix_Omega(a)|
       >= k (|Lambda|-3|Fix_Lambda(a)|).                  (2)

Work with the faithful primitive image Gbar on Lambda. Let S denote the
contained SL3 or SU3. It is quasisimple, its central quotient P is
nonabelian simple in the stated ranges, and G/S is cyclic by determinant.

If the image of S is trivial, Gbar is cyclic. A nontrivial faithful
primitive cyclic group acts regularly with prime degree. The meridian
normally generates Gbar, since its conjugates generate B4. It is therefore
nonidentity and fixes no point. The right side of (2) is at least two.

Suppose instead that the image of S is nontrivial. A nontrivial central
subgroup of a faithful primitive group is regular: centrality makes it
semiregular, and normality makes its orbits blocks. The centralizer of a
regular abelian permutation group is itself, so the whole group would then
be abelian. This is impossible in the presence of the nontrivial perfect
image of S. Hence the scalar center Z of G dies in Gbar. Its kernel R
satisfies S intersect R=Z(S), since a proper normal subgroup of a
quasisimple group is central.

For r in R and u in S the commutator belongs to Z(S), so conjugation by r
acts trivially on P. Such an r is scalar. Indeed, a matrix inducing the
identity on P conjugates each u to u times a scalar; these scalars define
a homomorphism from the perfect group S to an abelian group and are all
one. It therefore centralizes S. The natural SL3 and SU3 modules are
absolutely irreducible, and their matrix centralizer consists of scalars.
Thus R=Z. In particular

    PSL3(q) <= Gbar <= PGL3(q), or
    PSU3(s) <= Gbar <= PGU3(s).                           (3)

There are no field or graph automorphisms in (3). This also proves the
faithfulness and almost-simple hypotheses needed below, rather than
assuming them for the original G-set.

## Uniform fixed-point input

Use Burness--Guralnick, *Fixed point ratios for finite primitive groups
and applications*, Adv. Math. 411 (2022), 108778, DOI
`10.1016/j.aim.2022.108778`. Primary text:
https://seis.bristol.ac.uk/~tb13602/docs/BG_fpr_final.pdf.

Lemma 4.11 gives fpr(y)<=1/(r+1) for prime-order r elements in primitive
non-subspace actions with socle L3^epsilon(u). Its proof, using Theorem 4.5,
records fpr(y)<=4/(3u) for u>16, with no exceptional L3^epsilon entries
in that range. Both statements and their scope were read directly.
The argument below does not require an unread small-field exception list
from Liebeck--Saxl (1991).

The meridian has projective eigenvalues 1,1,-t, with -t!=1. In (3) its
order is the multiplicative order of -t. A prime-order power y of a fixes
every point fixed by a. If its prime order r is odd, the preceding bound
gives fpr(a)<=1/4. Any faithful action of a nonabelian simple group has
degree at least five, since S4 is solvable. Thus

    |Lambda|-3|Fix_Lambda(a)| >= |Lambda|/4 > 1.           (4)

For field size u>16, the uniform bound instead gives at least
|Lambda|(1-4/u)>=15/4>1. Integers then give (1) on Lambda.

At field size 16 use (4), not the subsidiary uniform estimate. In the
split case ord(-t) divides 15 and is nontrivial; in the unitary case it
divides 17 and is nontrivial. Each has an odd prime divisor, so (4)
applies. This separates the endpoint not covered by the cited u>16 bound.

In the split fields 7,8,11,13, the order of -t divides respectively
6,7,10,12. Since t^4!=1, it must have an odd prime divisor. In the unitary
fields 4,5,8,9,11,13, the corresponding divisors are 5,6,9,10,12,14,
and the same conclusion holds. These are all smaller prime powers in
the theorem except split q=9 and unitary s=7, treated below.

Subspace maximal subgroups in (3) give projective lines or planes in the
split case, or isotropic/nonsingular projective points in the unitary case.
The exact C/37--39 differences are respectively q^2-2q-5,
(s-2)(s+1)^2, and (s^2-3)(s^2-s+1). They exceed one throughout this
theorem's ranges. Thus all subspace cases are already covered.

## The two small-field non-subspace cases

Here PGL3(9)=PSL3(9) and PGU3(7)=PSU3(7). The fourth power of the
order-eight meridian is an involution y. In a transitive coset action,

    fpr(y,Gbar/K)=|y^Gbar intersect K|/|y^Gbar|.           (5)

For PSU3(7), the involution class has size 2107. The non-subspace maximal
subgroups have orders 384, 336, and 129. Hence (5) is at most
384/2107<1/3.

For PSL3(9), the involution class has size 7371. Its non-subspace maximal
subgroups are U3(3), L3(3), and groups of orders 720,384,273. The first
two contain respectively 63 and 117 involutions, so (5) is at most
720/7371<1/3.

These complete maximal lists are taken from the ATLAS-origin GAP character
table library records:
https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbltoc/data/U3(7).html
and
https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbltoc/data/L3(9).html.
They are finite classification inputs, not a scan of covering degrees.
The class sizes also follow by centralizing the reflection: they are
u^2(u^2-u+1) in the unitary case and u^2(u^2+u+1) in the split case.
Over F3 these give the unique involution counts 63 and 117 above.

Since y is an involution, |Lambda|-|Fix(y)| is even. The strict ratio
bound makes |Lambda|-3|Fix(y)| positive and even, hence at least two.
The inclusion Fix(a) subset Fix(y) proves (1) on Lambda. Equation (2)
finishes the proof for every original transitive action.

## Verification and scope

`check_classical_exception_counts.g` replays all four involution counts
from GAP's character table library and checks the strict rational bounds.
It checks the imported numerical data, not completeness of the published
maximal-subgroup lists. Those lists, the Burness--Guralnick theorem, the
primitive reduction, and the source adapter require independent
applicability review before this packet is promoted.

This eliminates all subgroup actions of every full classical image meeting
the hypotheses. Proper finite Burau images, other B4 representations,
higher braid groups, and the remaining geometric source classes are not
covered. The universal C incompatibility and unrestricted JC2 remain open.
