# Every proper fold-kernel lattice is excluded; perfect quotients remain

20 September 2026. **AUTHOR-PROOF, UNREVIEWED.** Astra discovery worker;
the characteristic-perfect control was also proposed independently by
the controller. No review, integration, geometric realization, or JC2
conclusion is claimed. Base main before writing:
`fa9684b40c82fa15566c113b09be5da2fed1eb1a`.
Dependency C/29 SHA-256:
`028e91ebdffd518793ec188c57d644cf73d7a642cf95791f6e7e967ed9eb2245`.
C/29 is an author proof, so the exclusion below remains conditional on
its independently reviewed validity. The cocycle calculation and perfect
control are separate self-contained author arguments.

## Exact statement

Let G=B4=F(x,z) semidirect B3(a,b), with the fold map phi:G->B3 and

    x=ca^-1, z=(bxb^-1)x^-1,
    alpha(x)=x,     alpha(z)=x^-1 z,
    beta(x)=zx,     beta(z)=z.

Let H<G have finite index, phi(H)=B3, and L=H intersect F. Write
M=ab(L) subset F_ab=Z^2. Then M=nZ^2 for a unique integer n>=1.
If n>=2, the quotient of H by the normal closure of every contained
ambient half-twist has a nonzero rational character. Thus C4 forces

    ab(H intersect ker(phi)) = Z^2.

No hypothesis that H contains the B3 section is required. Full ordinary
strand image is also not needed for this new exclusion.

The final section constructs proper finite-index H satisfying this last
condition, both full-image conditions, and containing half-twists.
Indeed no solvable quotient of F distinguishes its L from F. This is
an exact control of the proposed induction, not a C4 survivor.

## 1. The lattice and its affine graph

Since HF=G, [F:L]=[G:H] is finite; hence M has finite index in Z^2.
L is normal in H. Conjugation by any lift in H of a or b acts on
F_ab by the same matrices as the section, since inner automorphisms of
F act trivially on abelianization. In the ordered x,z coordinates these
matrices are

    A = [[1,-1],[0,1]],      B = [[1,0],[1,1]].

Thus M is invariant under A,B and their inverses. For (r,s) in M,
subtracting its A and B images gives (s,0),(0,r) in M, up to sign.
Applying the other transvection also gives (0,s),(r,0). If n is the
positive gcd of all coordinates of all vectors of M, integer linear
combinations give (n,0),(0,n) in M. Every coordinate is divisible by n,
proving M=nZ^2. In particular n^2 divides [F:L].

Assume n>=2 and put R=Z/n. Under the quotient map

    q:G -> R^2 semidirect B3,

the subgroup q(H) projects onto B3 and intersects the translation subgroup
trivially: an H element above the identity in B3 belongs to L and its
abelianization vanishes modulo n. Therefore q(H) is the graph of a
uniquely defined crossed homomorphism

    tau:B3 -> R^2,   tau(st)=tau(s)+s*tau(t).

Put u=tau(a), v=tau(b). The braid relation gives exactly

    (I+AB-B)u + (A-I-BA)v = 0.

The two coefficient matrices are

    [[0,-1],[0,1]],       [[-1,0],[-1,0]],

so u_2=v_1=epsilon and 2epsilon=0 in R. There is no restriction on
u_1 or v_2. Conjugating the graph by a translation t changes u,v by
(I-A)t and (I-B)t, respectively. Since

    (I-A)t=(t_2,0),       (I-B)t=(0,-t_1),

choose t_2=-u_1, t_1=v_2. The normalized cocycle has

    u=(0,epsilon),        v=(epsilon,0),   2epsilon=0.

These equations work over R without dividing by 2, so include even n.

## 2. A contained half-twist kills the exceptional cocycle

The action of R^2 semidirect B3 on R^2 defined by

    (f,s)*w = f+s*w-tau(s)

is a group action, by the crossed-homomorphism identity, and its stabilizer
of zero is exactly graph(tau). Its translations act transitively.
In this action the standard generator (0,a) sends w to A*w-u. Its fixed
point equation is

    (A-I)w=u.

The second coordinate of the left side is zero. Hence if epsilon is
nonzero, a has no fixed point anywhere. The same is then true of every
conjugate of a: a permutation and its conjugate have corresponding fixed
sets. Since graph(tau) fixes zero, it cannot contain such a conjugate.
Consequently H contains no ambient half-twist when epsilon is nonzero.

If H contains a half-twist, epsilon=0. After the translation conjugacy,
q(H) is the zero section. Every translation modulo n lifts to an element
f in F. With a suitable choice of direction for f this gives

    H subset f H_n f^-1,
    H_n = K_n semidirect B3,
    K_n = ker(F -> (Z/n)^2).

This proves the promised overgroup reduction, including even modulus.
If H has no half-twist at all, the braid exponent is already a nonzero
character of H/N_half: a finite-index H contains a positive power of a.

## 3. Restriction retains a nonzero C/29 character

C/29 constructs a character chi_n:H_n->Q annihilating every ambient
half-twist contained in H_n, with

    D=x^-1 z^-1 xz,       chi_n(D)=n^2-1.

Conjugate this character to f H_n f^-1 and restrict it to H.
Every ambient half-twist in H is also one in that overgroup, so is
annihilated. Finite index supplies k>0 with f D^k f^-1 in H: apply
the pigeonhole principle to its powers acting on the finite coset set.
The restricted character takes value k(n^2-1), which is nonzero.
Thus it descends nontrivially to H/N_half. Restriction alone, without
this power witness, would not suffice.

## 4. A proper characteristic kernel invisible to every solvable quotient

Let E be the finite nonempty set of epimorphisms F(x,z)->A5 and define

    L_* = intersection_(e in E) ker(e).

Nonemptiness follows, for example, from the usual generating pair
(12345),(123) of A5. Conjugating the latter by the former gives the
adjacent three-cycles, which generate A5. There are at most 60^2 maps
from the two-generated free group, so L_* has finite index. It is proper
because E is nonempty. Every automorphism of F permutes E by
precomposition, hence L_* is characteristic.

The quotient Q=F/L_* embeds as a subdirect product of the copies of A5
indexed by E: each coordinate projection is onto. It is perfect. Here
is the short induction proving this last fact, without assuming that
an arbitrary subgroup of a product of perfect groups is perfect.
For a subdirect subgroup of S^m with S nonabelian simple, project onto
the first m-1 coordinates and call the image Q'. The kernel is a
subgroup of the last S factor, normal in S because the last projection
is onto. It is either trivial or S. In the first case the subgroup is
isomorphic to Q'; in the second it is Q' times S. Induction proves
perfectness (and an abstract direct-product decomposition). Apply with
S=A5, using its elementary simplicity and perfectness.

Since Q is perfect,

    F = L_* [F,F],

so ab(L_*)=Z^2. Set H_*=L_* semidirect B3 inside G. This is a proper
finite-index subgroup, projects onto B3, and contains a and b.
It has full ordinary strand image as well. Indeed pi(F)=V4: x and z
map to two independent double transpositions. This map factors through
F_ab modulo 2, and ab(L_*)=Z^2 implies pi(L_*)=V4. The section a,b
maps onto the subgroup S3 fixing the fourth strand. Together V4 and
this S3 generate S4, so pi(H_*)=S4.

Finally, for every homomorphism psi:F->S with solvable image, psi(L_*)
equals psi(F). To see this, psi(L_*) is normal and psi(F)/psi(L_*) is
both a quotient of the perfect Q and a solvable group; it is therefore
trivial. Equivalently L_* F^(j)=F for every term F^(j) of the derived
series: Q^(j)=Q for all j. Thus an induction through derived or other
solvable quotients cannot force a proper visible image for every proper
finite-index L. The failure is structural, not a missing bound in an
enumeration.

This does not determine H_*/N_half or its rational homology. A boundary
character or another non-solvable invariant could still exclude H_*.
In particular the example does not refute the desired universal B4
non-generation theorem, and no geometric source is attached to it.

## Verification and handoff

All-degree algebraic author proofs are given above; no subgroup search,
giant finite quotient construction, or homology computation was run.
The decisive independent checks are the graph action sign convention,
the even-modulus cocycle, the power witness for restriction, and the
subdirect-perfect induction. C/29's own proof and all its dependencies
remain separate review obligations. The remaining universal sector has
ab(L)=Z^2; the characteristic perfect control shows why a solvable
quotient iteration alone cannot empty that sector.
