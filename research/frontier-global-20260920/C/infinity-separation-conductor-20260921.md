# A larger infinity-preserving family from exact conjugate separation

21 September 2026. Author: GPT-6 Astra, lane 3. AUTHOR-PROOF;
fresh independent review required. Continuation of the protected-direction
dictionary, whose `s>=2n` silence theorem motivates this DIFFERENT family.
No PLAN, graph, or promotion is performed by this worker.

Consumer: original-source cyclicity through the reviewed C/290 marked
parallel-slice argument and C/122 directional line lemma. This replaces the
literal infinity-ring condition of C/298 by an exact discriminant-index
condition; it is not a new proof of that unchanged condition.

## 1. Original source and finite separation data

Let p,q in C[t] be monic, with 1<=n=deg p<s=deg q and C(p,q)=C(t).
Let I subset C[t] be the subring preserving the ORIGINAL completed local
algebras at every finite singular point other than an ordinary node, exactly
as in C/265. No restriction to unibranch singularities is imposed here.

There is a unique formal Laurent series tau(z)=z+O(1) with

    p(tau(z))=z^n.

It follows by recursively inverting the series p(t)^(1/n)=t+O(1). Put
Q(z)=q(tau(z)). For each divisor d>1 of n define

    e_d=max{k : [z^k]Q(z) != 0 and d does not divide k}.   (1)

Every e_d is a finite integer, possibly NEGATIVE: otherwise Q would be
invariant under a nontrivial d-th root of unity, contradicting primitivity.
For every root of unity zeta of order d,

    deg_z(Q(z)-Q(zeta*z))=e_d.                           (2)

Here degree means the largest exponent of a nonzero Laurent series. Define
the linear direction space

    V_inf={m in C[t], deg m<s :
      [z^k]m(tau(z))=0 whenever k>=e_d and d does not
      divide k, for every d|n with d>1},
    V=V_inf intersect I,       L=q+V.                    (3)

There are finitely many conditions in (3), since k<=s-1 for a direction.
All polynomials in p of degree below s belong to V_inf and I. In contrast
to the radial protected space, higher p-shears are retained.

## 2. Every parameter is birational and has the SAME finite delta

**Theorem A.** Every member q_lambda in the full affine space L is monic of
degree s and satisfies C(p,q_lambda)=C(t). Moreover

    sum_(finite P) delta_P(Gamma_lambda)
       = (sum_(d|n,d>1) phi(d)*e_d - n + 1)/2.           (4)

The right side uses the ORIGINAL separation orders and is constant for every
parameter, not merely for generic parameters.

**Proof.** For a root zeta of order d, (3) leaves the leading coefficient at
e_d of Q(z)-Q(zeta*z) unchanged and inserts no larger nonzero exponent.
Consequently all n Laurent values q_lambda(tau(zeta*z)) are pairwise distinct.
These are the n conjugates over C(p). Thus q_lambda has minimal polynomial
of degree n over C(p), proving primitivity. Integrality of t over C[p]
then makes C[t] the actual finite normalization of C[p,q_lambda].

Write R=C[u]=C[p], B=C[t] and A_lambda=R[q_lambda]. The rings B and A_lambda
are free R-modules of rank n, with bases respectively

    1,t,...,t^(n-1);       1,q_lambda,...,q_lambda^(n-1).

For the second basis, integrality and normality of R put the coefficients of
the monic minimal polynomial in R. Let T_lambda be the inclusion matrix
A_lambda -> B in these bases. It is a square polynomial matrix with nonzero
determinant. Smith normal form over C[u] gives

    dim_C(B/A_lambda)=deg_u(det T_lambda).                (5)

This length is exactly the sum of affine delta invariants, including every
finite branch and collision. Change of basis in the trace form gives

    Disc(A_lambda/R)=(det T_lambda)^2 Disc(B/R).          (6)

The discriminant of B in its displayed basis is that of p(T)-u. It has
degree n-1 in u: its resultant with p'(T) has n-1 factors, counted with
multiplicity, and nonzero leading coefficient. This remains true when
critical points or critical values collide.

The discriminant of A_lambda is the product of squared differences of its
n conjugate q-values. For each of the n choices of initial conjugate, the
other conjugates contribute degrees e_d with multiplicity phi(d). The
ordered product therefore has Laurent degree n*sum_d phi(d)e_d in z.
Since u=z^n, its polynomial degree in u is sum_d phi(d)e_d. Equations
(5)--(6) prove (4). Signs and nonzero scalar factors do not change degrees.
No projective-genus or Puiseux-equisingularity theorem is needed. QED.

## 3. Actual finite profile and the actual member

At an original Bad point P, every m in V belongs to its full original
completed local algebra. Hence its marked normalization parameters still
map to one point, and the new marked local algebra is a subring of the old
one. Its delta is at least the original delta. The marked branch
multiplicities persist near the actual parameter, since their nonzero leading
coefficients persist. Every original ordinary node persists by the analytic
implicit-function theorem. Distinct original image points remain separated.

At the original parameter these contributions exhaust (4); they are lower
bounds for all nearby parameters. The constant exact total in (4) forces
equality: no extra finite singularity or branch appears, every node remains
ordinary, and each marked completed local algebra equals the original one.
This is the same finite-profile argument as C/265, with (4) replacing its
coprime-degree genus calculation. It concerns a neighborhood in the FULL
affine V, not an exact-type open subset substituted for V.

The actual-member transfer is now applicable with its source verified anew.
Choose a generic finite eta for the original member and coordinates
v'=v-eta*u, l=u. The dual-curve calculation in C/298 section 5 applies to
every primitive polynomial parametrization. It gives finitely many excluded
directions and simple distinct smooth-tangency values. If G is the sum of
finite branch multiplicities minus one, the bifurcation count is

    N0=#Sing(Gamma)+(s-1)-G.

The fixed finite profile and fixed leading coefficient of q_lambda imply
that these N0 values remain disjoint local analytic graphs, with no extra
finite singularity and no critical root escaping to infinity. The literal
resultant

    Res_t(q_lambda(t)-eta*p(t)-v', p(t)-l)

is monic of degree s in l up to a fixed nonzero scalar. EVERY member is
primitive by Theorem A, so no whole v'-line lies in its discriminant support.
The actual parameter is off the leading-coefficient and discriminant locus
of C/122. Its reviewed line lemma therefore identifies the ACTUAL inclusion

    pi1(A2\Gamma) -> pi1(Y_L)                            (7)

as an isomorphism. This imports the same precise line lemma as C/298; no
generic family member is substituted for the original curve.

## 4. Uniform source exclusion and the enlarged rigid residue

**Theorem B (with the cited reviewed topology inputs).** If

    V contains m not in C[p],                            (8)

then pi1(A2\Gamma)=Z. Thus Gamma cannot be the COMPLETE reduced nonproper
support of a polynomial Keller map of generic degree greater than one.

To check the input transfer: every parameter of q+tau*m is primitive by
Theorem A, and the actual neighborhood has no new nonnodal finite point by
section 3. These are precisely the two family hypotheses of C/290's
no-persistent-triple argument. Its marked parallel-product and block-fusion
proof then makes pi1(Y_(q+tau*m))=Z. The fibre surjection to Y_L and (7)
give the original complement Z. The reviewed cyclic source consumer uses
the original retained meridian and original transitive covering action.

Write kappa_inf=codim(V_inf in C[t]_(<s)) and
delta_bad=sum_(P Bad) delta_P. Since finite local membership has codimension
at most delta_bad on V_inf,

    dim V >= s-kappa_inf-delta_bad.

Its shear subspace has EXACT dimension h=1+floor((s-1)/n). Therefore

    kappa_inf+delta_bad < s-1-floor((s-1)/n)              (9)

forces (8) and excludes the actual complete irreducible Keller support.
A nonabelian survivor must satisfy the reverse weak inequality. This is an
explicit all-member source exclusion, not a claim that (9) always holds.

## 5. Two universal specializations

If gcd(n,s)=1, every e_d=s. All conditions in (3) are empty for deg m<s,
so V_inf=C[t]_(<s). The original full canonical conductor family and its
reviewed floor bound are recovered EXACTLY. In particular no protection
artefact remains in the coprime silent cone s>=2n.

Suppose g=gcd(n,s)>1 and the coefficient of z^(s-1) in Q(z) is nonzero.
For d not dividing s one has e_d=s. For d dividing g one has e_d=s-1,
because gcd(d,s-1)=1. Thus (3) imposes exactly ONE coefficient condition:

    V_inf=C[t]_(<=s-2),        kappa_inf=1.

For all such noncoprime degrees, including s>=2n and arbitrary m', every
complete irreducible actual Keller support with

    delta_bad < s-2-floor((s-1)/n)                       (10)

is excluded. This allows arbitrary nonordinary and multibranch finite Bad
points subject to the exact delta bound. C/145--146's ordinary generic-
infinity class is a prior closed region; (10) is the new conductor-budget
extension, not a rebranding of its node/cusp conclusion.

## 6. Controls and remaining boundary

For p=t^4+t, q=t^6+(3/2)t^3 one has e_4=6 and e_2=-3. The negative exponent
is essential: m=t^2 has a z^(-1) term after substitution and violates (3).
Dropping the negative tail would introduce extra finite delta and make the
member argument invalid. The exact separation space here is span(1,p).

For the same p and q=Pol(p^(5/2)) of degree 10, e_4=10 and e_2=-5.
The space is span(1,p,p^2), still rigid. The repaired protection therefore
does not magically remove the deepest source problem.

For p=t^4+t and q=t^10+t^9, the two separation orders are 10 and 9. The
infinity space has dimension 9 and contains many non-shear directions,
whereas the literal-ring protected space has dimension 2 by the silence
theorem. This is a strict enlargement in the desired noncoprime cone.
The last assertion concerns direction spaces; finite Bad membership must
still be checked before declaring this particular member excluded.

## 7. A strict nonordinary, noncoprime source calibration

Take the exact pair

    p=t^4+t^2,       q=t^10+t^9+t^2,       m=t^2.         (11)

Its separation orders are e_4=10, e_2=9: the inverse tau(z) is odd, so the
even part of q gives even exponents and t^9 gives the nonzero z^9 term.
Thus V_inf consists of all polynomials of degree at most 8. Formula (4)
gives total affine delta 13. At zero, put h=t*sqrt(1+t^2), so p=h^2.
The even part of q is a formal function of p. Removing it leaves t^9,
which equals h^9 times an invertible series in h^2. Thus the exact local
ring is C[[h^2,h^9]], an A8 cusp of delta 4, and m=t^2 belongs to it.

The only common derivative zero is zero. No distinct opposite parameters
t,-t have the same image, since q(t)-q(-t)=2t^9. Every fibre of p consists
of two opposite pairs, so no three distinct nonzero parameters have one
image. On the exceptional fibre p=0, the parameters 0,i,-i have different
q-values. Therefore all other finite singularities are double points.

The exact off-diagonal coincidence equation, after the opposite pairs have
been excluded, is

    C(x,y)=x^2+y^2+1=0,
    D(x,y)=(q(x)-q(y))/(x-y)=0.

The checker verifies over Q that each of the two ideals

    (C,D,x-y),
    (C,D,p'(x)q'(y)-q'(x)p'(y))

is the unit ideal. Thus all such points are ordinary nodes; there are nine,
by the exact total delta 13. It independently computes the inclusion-matrix
determinant, up to sign, as

    u^4*(u+1)^2*(4u^7+60u^6+324u^5+852u^4
                  +1088u^3+704u^2+220u+25),

of degree 13. This is a separate index computation, not the Laurent formula
repeated as an oracle.

Consequently m belongs to V but not C[p], so Theorem B excludes (11) as a
complete irreducible Keller nonproper support. The numerical bound also
applies: 4<10-2-floor(9/4)=6. The radial protected space remains exactly
span(1,p). This exhibits a real advance past its kernel-zero obstruction,
without substituting generic nodes for the original A8 point.

An infinite family is available as well. Fix a!=0 and k>=3, and set

    p=t^4+a*t^2,
    q=t^(2k-1)+R(t^2),  R monic of degree k.

On the nonempty open parameter set where the other finite singularities
are nodes, zero has type A_(2k-2) and m=t^2 belongs to its local algebra.
Generic infinity has e_d=2k-1 for d|gcd(4,2k), so m is in V_inf. Theorem B
excludes every member of that open set, at every source covering degree.

To verify that this open set is nonempty, vary the coefficient lambda of u
in R(u). The only possible extra derivative zeros occur at the two nonzero
critical points of p; each excludes a single lambda. A triple image is
impossible because three roots in a p-fibre contain an opposite pair, and
q(t)-q(-t)=2t^(2k-1). For remaining pairs on
x^2+y^2+a=0, the equation q(x)-q(y)=0 is affine-linear in lambda with
coefficient x^2-y^2. Where that coefficient vanishes, either the pair is
diagonal or opposite; the latter has nonzero q-difference. Away from these
points, solve for lambda as a rational function on the smooth conic.
If it is nonconstant it has only finitely many critical values; if constant,
all but that value give no pairs. Avoiding those finitely many values and
the finite critical-fibre coincidences gives only transverse double points.
Thus this is an all-parameter-open proof, not an extrapolation of (11).

## 8. Remaining boundary

What remains OPEN is the actual source obstruction when the enlarged V
consists only of shears. Negative-tail conditions can exhaust all useful
directions, as the two deepest controls show. Same-tube/corridor generation
or another global source theorem is still needed there. No universal
coverage, finite final case list, independent review, or JC2 proof is claimed.
