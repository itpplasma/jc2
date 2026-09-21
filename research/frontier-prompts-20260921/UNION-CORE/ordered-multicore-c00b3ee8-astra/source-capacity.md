# A source-capacity certificate that bypasses based generation

21 September 2026. AUTHOR-PROOF; independent reconstruction pending.
Owner: UNION-CORE/ordered-multicore-c00b3ee8-astra only.
Source dossier: c00b3ee87ca731c3283ab6dac544fc3e75a7a97d.
Continuation after the ordered-core checkpoint 8f3094a606c4183f4eb13fb7deb2a18b49722d64.

## EXACT TARGET

Let D=union_(i=1)^h C_i be the COMPLETE reduced nonproper divisor of an
actual polynomial plane Keller map of original field degree mu>1. Every
C_i has its actual A1 normalization. Put

    I_i=sum_(finite analytic branches beta of C_i)(mult(beta)-1),
    I=sum_i I_i.

Only intrinsically singular branches contribute. An ordinary multiple point
with b smooth branches contributes b to a branch count but ZERO to I_i.
Let T be any finite set of actual points of D, and b_(y,i) the number of
analytic C_i branches at y. Suppose rational weights lambda_y>=0 satisfy

    sum_(y in T) lambda_y*b_(y,i) >= 1+I_i for EVERY i,
    L=sum_(y in T)lambda_y <=1.                              (C)

Theorem B. Such a source is impossible if I>=2; it is also impossible if
I=1 and L<1. This is a geometric certificate with no unknown group-
generation hypothesis, no assigned abstract defects and no bound on mu.
It applies to arbitrary complex coefficients, contacts, noncoprime degrees
and infinity when the literal finite-geometry inequalities (C) hold.
It does NOT prove existence of this certificate for arbitrary D.

The underlying local index/capacity bound is credited to BP21 and, in its
sharper form, R1-TUBE/source-equality-04b870fa-astra/proof.md, sections 1--4,
blob a8558e4c9406377d6f2f6934d29f9a583833ccaf. It is not claimed as new
here. Section 1 reconstructs the needed bound from the reviewed source
interface; the new step is its dual branch-incidence certificate and its
complex-family application, not a repeat of the one-cusp equality theorem.

## FIRST UNSUPPORTED BRIDGE

No arbitrary core is inferred from (C). The statement replaces that core
by two incompatible numerical evaluations on the SAME original source.
The full frontier remains the production of (C), or a different obstruction,
for configurations failing both this certificate and the ordered-core route.
The equality case I=1,L=1 is deliberately not declared excluded.

## 1. Source capacity, with all analytic branches retained

Use the actual finite normalizer, original mu-sheet action, missing primes
and C/126 distinguished-branch local-orbit assertion. Let e_i=mu-d_i>0
be the original total missing SHEET degree. For one positive component
meridian sigma_i put J_i=ind(sigma_i), counting fixed-point cycles too.
Retained sheets are fixed. Its missing cycles are nonempty, including
possible unramified missing one-cycles; hence

    0<=J_i<=e_i-1.                                          (1)

Fix a finite branch beta of multiplicity m on C_i. By a generic local
linear projection, the full analytic branch has a monic Weierstrass
polynomial of degree m. A small regular transverse fiber has m punctures.
A section on the vertical boundary extends over the whole base disk, so
van Kampen contracts the lifted base loop and gives m positive meridional
generators. They are conjugate because the punctured branch is connected.
This is an upper bound for the FULL branch group, not a substitution of a
first Puiseux pair or a claim about minimal meridional rank.

On a missing local orbit O assigned by C/126 to beta, all other branch
normals act trivially, so the action factors through that single-branch
group. It is still transitive. Write a_O=|O minus R_beta|, r_O=|O intersect
R_beta|, and j_O for the restricted meridian index. If m permutations act
transitively on O, their cycle trees form a connected graph, giving

    |O|-1 <= sum_(l=1)^m ind(sigma_l)=m*j_O.

Thus r_O<=m*j_O-a_O+1. Sum over the t_beta missing orbits assigned to beta.
Their missing sizes sum to e_i, and their indices sum to J_i. Each orbit
contains at least one missing meridian cycle, so

    t_beta<=e_i-J_i,
    sum_(O assigned beta)r_O <= (m-1)*J_i.                   (2)

This is exactly the weaker consequence of the cited source-index identity.
One fixed MERIDIAN cycle inside a nonsingleton orbit is not a source point.
It contributes to r_O and has not been incorrectly erased.

C/126 and C/31 partition the common retained intersection into actual
retained singleton orbits and these r_O contributions. Consequently

    Delta_y=sum_(missing local O at y)r_O,
    sum_y Delta_y <= sum_i I_i*J_i.                         (3)

For a polynomial finite birational normalization (p_i(t),q_i(t)), I_i is
also deg gcd(p_i',q_i'), since the order of that gcd at a parameter equals
the multiplicity of its analytic image branch minus one. This computation
must include every parameter above a multibranch point separately.

The independently reviewed C/287--288 ledger, applied ONLY to the original
complete source, is mu-1=sum_i e_i+sum_y Delta_y. Therefore

    mu-1 <= sum_i (e_i+I_i*J_i)
          <= sum_i (1+I_i)*e_i-I.                           (4)

Separately, at every finite y the SAME original ledger and retained tests
give n_y>=0, Delta_y>=0, and

    sum_i b_(y,i)*e_i <= mu.                                (5)

Here b is a count of analytic branches, NOT their multiplicities.

## 2. Proof of the dual certificate

Multiply (5) by its nonnegative lambda_y and sum. Condition (C) gives

    sum_i (1+I_i)*e_i <= sum_y lambda_y sum_i b_(y,i)*e_i
                       <= L*mu.

Together with (4),

    (1-L)*mu <= 1-I.                                       (6)

If I>=2 and L<=1, a nonnegative number is at most a negative number,
which is impossible. If I=1 and L<1, the left side is positive and the
right side zero. This proves Theorem B.

All target components must be covered by the column inequalities in (C).
A certificate for a proper subunion does not qualify. The weights do not
replace e_i or Delta_y by freely chosen numbers. No conjugation of local
groups, quotient sheet action, reconstructed source, or source Euler
characteristic assigned to a new model occurs anywhere in this proof.

## 3. All-complex application, including opposite-centre infinity walls

Fix h>=2, coprime r>k>=1, alpha=k/r, and DISTINCT NONZERO COMPLEX a_i.
Use the same normalized curves as Theorem A:

    (u,v)=(a_i+t^r, t^k*(t^r+(1+alpha)*a_i)).                (7)

Their A1 normalizations are finite birational. Each has exactly one
unibranch (r,k) germ and one ordinary r-fold point at (-alpha*a_i,0).
All analytic branches at the latter are smooth, and I_i=k-1. Coincidence
with a cusp of ANOTHER component is permitted: it adds another positive
branch entry and never removes the r branches of C_i.

The components really are distinct for arbitrary distinct complex a_i.
In f_a(u)=(u-a)^k*(u+alpha*a)^r, the coefficients of u^(r+k-2) and
u^(r+k-3) are respectively

    -k*(1+alpha)*a^2/2,    -k*(1-alpha^2)*a^3/3.

Both constants are nonzero for 0<alpha<1. Equality of two f_a would give
a^2=b^2 and a^3=b^3, hence a=b. The r+k=3 endpoint is included.

For k>=2 and h*k<=r, choose T={(-alpha*a_i,0)} and lambda_y=k/r at each
point. The points of T are distinct. Every column receives at least
r*(k/r)=k=1+I_i, and L=h*k/r<=1. Since I=h*(k-1)>=2, Theorem B excludes
(7) as a complete Keller nonproper divisor for EVERY mu>1.

This holds for ALL displayed complex parameters: no realification, generic
contact assumption or a_i^2!=a_j^2 restriction is imposed. In particular
a_j=-a_i and collisions between a selected r-fold point and another cusp
are covered. Those infinity and finite-contact walls are not crossed by a
deformation; they are handled directly on the source.

For k=1 a separate elementary endpoint gives exclusion whenever r>=h+1.
All analytic branches are smooth, so (3) gives every Delta_y=0 and
mu=1+sum_i e_i. At least one e_i>=2: otherwise every meridian has support
at most one and is identity, while one meridian per irreducible component
normally generates the full complement group. Normal generation here kills
IDENTITY images; it is not a replacement for ordinary core generation.
The normal-generation fact follows by filling a loop with a disk in C^2,
meeting the divisor transversely away from singular points, and excising
the intersection disks.

Let E=max_i e_i>=2. At that component's r-fold point, (5) gives
r*E<=mu=1+sum_i e_i<=1+h*E. Thus (r-h)*E<=1, impossible for r>=h+1.
No conclusion at r=h is asserted by this argument.

Example outside a real-centre requirement: r=7,k=2,h=3 and centres
1,-1,i are excluded by lambda=(2/7,2/7,2/7). The intrinsic point count and
the exact global source capacity, not a finite action search, prove it.

## 4. Equality and mutation controls

The condition I>=2 at L=1 cannot be weakened to I>=1 by this calculation.
The existing one-cusp/node equality record has h=1, I_1=1, b=2, lambda=1,
e>=2, J=e-1, mu=2e, Delta_cusp=e-1, n_cusp=1 and n_node=0. All inequalities
in this paper are equalities. This is a numerical/source-interface control,
not a realized Keller counterexample. It is exactly why the separately
owned R1 equality problem must not be relabelled as closed here.

A single cusp of multiplicity two is one analytic branch. In the local
cubic cusp cover the missing degree is 2 and the local orbit has 3 sheets:
using b=2 instead of b=1 would falsely demand 4<=3. Missing branch counts
and multiplicities therefore cannot be interchanged.

Completeness, nonnegative weights, full column coverage, and the minus I
in (4) are essential. A zero centre in (7) merges the two intrinsic points:
I_i becomes r-1 and the r-branch point disappears, so the all-complex
application explicitly excludes a_i=0. The ordered theorem treats that
case by a different geometric argument.

## Residual, provenance, and review

The universal UNION-CORE frontier stays OPEN. For (7), this proof leaves
k>=2,h*k>r and k=1,r<=h beyond its numerical scope; the ordered theorem
handles its nonnegative-real subfamily. Arbitrary complete divisors need
not have any weights satisfying (C). No unrestricted inverse identities
are asserted.

C/126 review ee7313cd1d7a4da094d91d0278128519ec0edad7, C/202 review
e6c763738a67c59bb47d75887cf32fa24b9e2dea, C/287 proof
0cdd83ccdd375743d361b5ec4d14ff4182b9513d and C/288 review
db6f86eafde5aef79f1e3ad05f3a415339578f3e retain their full actual-source
hypotheses. BP21 and the R1 source-index proof are credited above; their
review status is not upgraded by this author's reconstruction.

Fresh review must check the full-germ generator bound, orbit-to-Delta sum,
branch-count distinction, certificate direction and equality boundary,
complex intrinsic geometry including collisions, and the k=1 normal-
generation use. Checkers test exact algebra and finite mutations only.
Novelty beyond the inspected repository work remains unresolved. No
repository gate or Lean execution is claimed.
