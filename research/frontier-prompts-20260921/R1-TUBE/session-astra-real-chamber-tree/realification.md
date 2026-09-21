# Fixed-Chebyshev exact-profile realification, with the original source retained

21 September 2026. **AUTHOR-PROOF; independent review pending.** This is
part of `proof.md`, not a claim that any equisingular moduli space is
connected or that an arbitrary p can be made Chebyshev.

## 1. Exact scope

Fix a real polynomial p affine-equivalent over the reals to T_r and a monic
polynomial q of degree s>r, with gcd(r,s)=1. Suppose the finite birational
image of (p,q) has only ordinary nodes and unibranch singularities. We prove
that the marked projective pair (P2,C union L_infinity) is ambient isotopic to
the pair for (p,q_R), with q_R real and the same finite singularity profile.
The isotopy carries positive normal meridians, local group inclusions, the
normal tube, and any given complement covering with its retained markings.

The critical parameters a_1,...,a_(r-1) of p are fixed, real and simple.
Every nonimmersive parameter must be one of them. If q'(a)!=0 the branch is
smooth; its image can be an ordinary node, and this is NOT excluded.
If q'(a)=0, the image is unibranch by hypothesis and has type A_(2h_a) for
some h_a>=1. Let B be the set of these marked bad parameters. No unseen
nonordinary multibranch point is permitted by the premise.

## 2. The full fixed-profile equations are real linear

At a critical parameter a let A_a=p''(a)/2 != 0 and set

    z=(t-a)*sqrt((p(t)-p(a))/(A_a*(t-a)^2)).

Choose the unit square root with constant coefficient 1. This is a
convergent invertible local coordinate with real coefficients, and
p(t)-p(a)=A_a z^2. Its inverse t=t_a(z) has real coefficients. Write

    q(t_a(z)) = sum_(j>=0) c_(a,j)(q) z^j.

For fixed p, every c_(a,j) is a real affine-linear function of the free
coefficients of monic q. At a in B impose

    c_(a,1)=c_(a,3)=...=c_(a,2h_a-1)=0.              (2.1)

Let W be the affine space cut out by all (2.1) and the fixed leading
coefficient. It is defined over R and contains the original complex q, so
it is the complexification of a nonempty real affine space. Linear
constraints may be dependent; no expected-rank assumption is used.

Require c_(a,2h_a+1)!=0 for a in B, and q'(a)!=0 for the other critical
parameters. At a bad parameter these conditions say exactly that, after
subtracting the even part, the odd part of q is z^(2h_a+1) times a unit in
z^2. Dividing by that unit proves that the full local algebra is
C[[z^2,z^(2h_a+1)]], not merely that a finite jet has the right order. In
particular its conductor exponent is 2h_a.

## 3. Exact residual-node locus, including nodes at smooth folds

Define

    R_q(t)=Res_u((p(t)-p(u))/(t-u), (q(t)-q(u))/(t-u)),
    H(t)=product_(a in B) (t-a)^(2h_a).

Both divided differences are polynomials. The first is monic up to a
fixed nonzero constant in u. The degree of R_q in t is exactly
(r-1)(s-1) and its leading coefficient is a fixed nonzero constant. Indeed
at infinity its r-1 roots in the first divided-difference equation have
u/t tending to the nontrivial r-th roots zeta of unity. The leading factors
of the second divided difference are (1-zeta^s)/(1-zeta), all nonzero by
coprimality. This also proves that residual intersection parameters cannot
escape to infinity in a bounded coefficient family.

For each a in B the local companion root of p(u)=p(t) is given by the
involution z -> -z. The second divided difference on this root has order at
least 2h_a by (2.1). The product formula for the resultant therefore proves
that H divides R_q for every member of W. Write R_q=H D_q; the coefficients
of D_q are polynomial functions on W.

Define U in W by the nonvanishings in Section 2, together with

    D_q(a)!=0 for all a in B,       Disc(D_q)!=0.      (3.1)

For a nonzero constant D_q, use discriminant 1. Its leading coefficient
is fixed nonzero, so its degree cannot drop. Crucially we impose NO condition
D_q(a)!=0 at a smooth critical parameter outside B: such a condition would
wrongly remove allowed ordinary nodes with one projection-critical branch.

Here is why (3.1) is an exact condition, not merely generic nodality.
The quotient by the first divided difference is finite free over C[t].
The resultant is the determinant of multiplication by the second divided
difference. Localizing at a simple residual root t0, the cokernel has
length one over the local base DVR. Thus there is exactly one partner u0,
and the local intersection length is one. Away from B the parametrization
is immersive: either p' is nonzero or the required q'(a) is nonzero. Hence
u0 cannot equal t0. The Jacobian of the two divided-difference equations at
(t0,u0) is a nonzero scalar multiple of

    p'(t0) q'(u0)-q'(t0) p'(u0).

Length one makes it nonzero, so the partner is a unique transverse branch,
with no third preimage. Conversely a transverse pair contributes one simple
residual root at each of its parameters. This remains valid when p'(t0)=0:
the other derivative q'(t0) is then nonzero, and an ordinary node requires
p'(u0)!=0. Two critical vertical branches cannot form a transverse node.

At a in B, D_q(a)!=0 and the first nonzero odd coefficient ensure exactly
its prescribed unibranch germ and no extra partner. Every nonimmersion or
multiple image has been accounted for by the derivative and divided-
difference tests. Consequently U parametrizes precisely the prescribed
unibranch types and an otherwise nodal curve; the number of nodes is the
constant deg(D_q)/2. The original q belongs to U, so U is nonempty.

## 4. Real member and a path without changing the profile

All defining equations and nonvanishings are real. The real points of a
nonempty real affine space are Zariski dense in its complexification.
Since U is a nonempty Zariski open subset of W, it contains a real q_R.
This includes dim(W)=0, when its single point must already be real.

U is path connected. Explicitly, on the complex affine line joining two
of its points, each defining nonzero polynomial remains nonzero at the
endpoints and has only finitely many zeros unless constant. A path on that
line avoiding these finitely many points joins the endpoints. The same
argument works after choosing affine coordinates on W. Thus choose a
piecewise analytic path in U from q to q_R. Along it all bad parameters,
all full local types, the number of ordinary nodes, and the degree at
infinity remain fixed.

The path need not keep a projected-node discriminant squarefree: two distinct
nodes may share a projection value, or a node may pass through a smooth
critical parameter. Neither event changes the curve's ordinary-node
singularity type. Requiring generic projection values here would incorrectly
exclude cases admitted in `proof.md`, Section 4.3.

## 5. Proper marked ambient transport and infinity

We give the compactification check rather than infer an unmarked abstract
group isomorphism from connectedness. Along a sufficiently short piece of
the path, the simple residual roots of D_q can be labelled analytically.
The partner relation and each node image then vary analytically; different
nodes and bad unibranch images cannot meet without violating the simple-
root or D_q(a)!=0 conditions. The bad parameters are fixed and their
images move analytically.

Near a bad image, the coordinates in Section 2, subtraction of the even
part, and division by the odd unit give its uniform A_(2h) model. Its finite
point-blowup resolution has a constant sequence of multiplicities and
analytic centers. At an ordinary node, the two transverse branches and
their intersection vary analytically; one blowup separates them, including
when their projection happens to be critical.

At infinity write z=1/t and use the chart with q as nonzero homogeneous
coordinate. The parametrization has

    xi=p/q = c*z^(s-r)(1+O(z)),
    eta=1/q = z^s(1+O(z)),        L_infinity={eta=0},

with c fixed nonzero and gcd(s-r,s)=1. This is one branch with one coprime
characteristic pair and contact s with L_infinity. The Euclidean-algorithm
point blowups for these two orders, with the strict transform of eta=0
kept, give a constant resolution pattern. Their centers vary analytically
with the coefficients: before the terminal separation each is the unique
point of the relevant strict transform on the exceptional component, and
the fixed first coprime characteristic coefficient prevents a new collision.
When s-r=1, the branch is smooth and the same statement is just the fixed
order-s tangency to the infinity line. No additional characteristic exponent
can occur after the gcd has already become one.

Perform these finitely many relative point blowups in the compact family
P2 over the short parameter interval. The total surface family and every
stratum of the resulting reduced normal-crossing divisor are submersions
over that interval. Near a crossing there are relative coordinates in which
the divisor is {zw=0}; a lift of the interval vector field may be chosen
tangent to both components. Similar coordinates apply on a single component
and off the divisor. A partition of unity patches these lifts while keeping
their projection equal to the interval vector field and keeping them tangent
to every divisor component. Compactness makes their flow complete for the
short interval. The flow gives a homeomorphism (in fact a diffeomorphism on
the resolved fibers) preserving each marked exceptional component and the
strict transforms of C and L_infinity.

It descends through the point blowdowns: the connected exceptional
configuration above each original point is mapped to its corresponding
configuration, precisely the nontrivial fibers collapsed by the blowdown.
A continuous bijection of the resulting compact quotient pairs is a
homeomorphism. Patch finitely many such short intervals along the chosen
coefficient path. The resulting ambient isotopy preserves the infinity
line, so it restricts to an affine-complement homeomorphism and carries the
local inclusions, normal tubes and positive meridian orientation. Arbitrary
monodromy around a closed coefficient loop is irrelevant: a path with its
markings, not a canonical trivialization around all loops, is used.

This is the simultaneous-resolution proof for this fixed family. The
literature comparison Parusinski--Paunescu, Adv. Math. 309 (2017), 254--305,
DOI 10.1016/j.aim.2017.01.016, concerns Zariski equisingularity and local
arc-wise analytic triviality; its abstract alone is not used as a theorem
that proves this global infinity/blowdown assertion. The repository's
C/258--260 adapter is the analogous reviewed two-cusp trigonal packet;
this arbitrary-finite-profile extension requires its own independent review.

## 6. Pull the real tree back to the original source

Let h be the marked pair homeomorphism just constructed. Apply the real-
chamber construction of `proof.md` to the real target pair, and pull its
paths, disks, tubes and edge groups back by h^-1. Equivalently transport the
original cover action and retained labels by h while doing the construction.
The sheet set is the original Omega; the source counts n_i and d are the
original integers. Local point labels, branch incidence, peripheral retained
transport, and positive normal meridians are preserved. So are the original
Euler and ordinary-node interfaces.

No new holomorphic or polynomial Keller map with target q_R is asserted.
Only the marked target geometry is transported, and the resulting retained
edge tree is evaluated on the original source passport. The tree lemma
therefore contradicts the original action's transitivity. This completes
the complex-coefficient extension of Theorem C, at author-proof status.

## 7. First gap beyond this theorem

An arbitrary canonical R1 p has not been shown to admit a Chebyshev chamber,
a deformation to one preserving the full marked profile, or another actual
retained edge tree. Critical points of multiplicity greater than one and
higher-multiplicity unibranch germs are not produced by the Chebyshev
construction. Nothing here is a termination/exhaustion theorem for those
remaining profiles. The unrestricted R1 producer remains OPEN.
