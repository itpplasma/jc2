# Escaping-orbit collision producer: scoped no-go

Worker result, not controller promotion. Consumer: `VALUATIVE_DYNAMICS`.
Base inspected: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
Mode: FALSIFY, then REPAIR. Outcome: two tested insufficient producers;
the entire Keller source remains an unresolved hypothesis.
Author lemmas A and B1 are used only conditionally, pending fresh review.

## Terminal claim and first gap

Let F=(P,Q):A2_C -> A2_C be an entire polynomial Keller map, with
mu=[C(x,y):C(P,Q)]>1. Let C be an actual irreducible nonproper-value
component whose normalization is A1, and C_n=F^n(C). The requested
producer is

    there exist n>=0 and p!=q in C_n with F(p)=F(q).             (T)

Here p and q are distinct points of the original affine plane, not merely
distinct parameters of a singular curve normalization. No proof or
counterexample to (T) is supplied. The gap is exactly the intersection

    E_F intersect (C_n x C_n) != empty for some n,
    E_F={(p,q): F(p)=F(q), p!=q}.

Degree mu>1 makes E_F nonempty and two-dimensional: restrict to an open
target where F is finite etale of degree mu, and take the off-diagonal
part of the finite etale fiber product. Both E_F and C_n x C_n have
dimension two inside A4. This does not force an affine intersection.

## Tested version 1: degree and dimensions

Take H(x,y)=(x,y^2) on the actual affine plane, and L={y=1}. Then H has
field degree two, is etale at every point of L, and fixes L pointwise.
Its off-diagonal fiber product is

    u=x, v=-y, y!=0

in source-pair coordinates ((x,y),(u,v)). Its closure does not meet
L x L: there y=v=1 would imply 2=0. The orbit consists only of L;
there are no new source-point identifications, even though both relevant
sets have dimension two. H is finite, so L is not a nonproper component.
Thus this control rejects only the degree/dimension inference.

## Substantive repair: require actual nonproperness and orbit etaleness

The repair retains an actual polynomial map on one A2, requires that the
chosen curve be its actual nonproper component, and imposes etaleness at
every point of the entire forward orbit. It is still insufficient.

Use the single map

    G(x,y)=(x, x*y^2+y),        C={x=0}.

All claims below refer to this same G and C; no carriers are combined.

1. **Field degree two.** Writing target coordinates as (X,Y), a generic
   preimage satisfies X*y^2+y-Y=0. Its discriminant 1+4XY has a simple
   prime divisor in C[X,Y], hence is not a square in C(X,Y). The generic
   polynomial is irreducible, so the field degree is two.
2. **Quasi-finite and surjective.** Above (a,b), x=a and a*y^2+y=b.
   For a!=0 this is quadratic; for a=0 it is linear. Thus every fiber
   is finite and nonempty.
3. **Exact nonproper set S_G=C.** On X!=0, y satisfies the monic equation
   y^2+X^(-1)y-X^(-1)Y=0, so G restricted above this open set is finite.
   There are no nonproper values off C. For every b in C, put

       x(s)=b*s^2-s, y(s)=1/s, s!=0.
       G(x(s),y(s))=(b*s^2-s,b) -> (0,b) as s->0.

   The source escapes because |y(s)| tends to infinity. Thus every
   point (0,b) is a nonproper value, proving S_G=C, with no omitted
   exceptional target values.
4. **Whole-orbit data.** G(0,t)=(0,t), so C_n=C for every n, the
   normalization is A1, and each coordinate algebra is C[t]. The
   normalization maps are identities and every affine delta is zero.
5. **Etaleness along the whole orbit.** J_G=1+2xy, hence J_G(0,t)=1.
   Moreover DG^n(0,t)=[[1,0],[n*t^2,1]], so every iterate is etale there.
6. **Exact absence of collisions.** Equality G(x,y)=G(u,v) gives

       u=x, (v-y)*(x*(v+y)+1)=0.

   Distinct source points therefore require u=x,
   x*(v+y)+1=0, and v!=y. On C x C this would say 1=0. Even the
   off-diagonal closure has empty intersection with C x C.

Consequently, generic degree two, an actual A1-normalized nonproper
component, polynomiality on A2, quasi-finiteness, and etaleness at every
point of every C_n do not imply (T). This is a scoped no-go for that
repaired producer. It is not a Keller counterexample.

## The missing global source datum is explicit

G fails the Keller hypothesis precisely on Crit(G)={1+2xy=0}, which is
disjoint from C. The generic other preimage of a point (x,y) with x!=0
is (x,-y-1/x); it escapes at x=0 instead of producing a pair on C.
For fixed target Y=b, the critical-value equation is 1+4Xb=0; its
closure misses C as well. The ramification is entirely away from the
marked orbit, yet is essential to this control.

For an actual Keller F, the diagonal is open (F is etale) and closed
(F is separated) in A2 x_F A2. Hence E_F itself is closed in A4 and
is disjoint from the diagonal. For G the closure is

    W_G={u=x, x*(v+y)+1=0},

and W_G intersects the diagonal exactly at Crit(G). This is a concrete
global datum excluded by entire etaleness and absent from the control.
It does not itself prove intersection with any C_n x C_n.

## Exact source-point producer for the next test

Conditionally on A, choose the compatible primitive parametrizations
gamma_n(t)=(a_n(t),b_n(t))=F^n(gamma_0(t)), on one common A1. In C[s,t]
write

    D_n=(a_n(s)-a_n(t), b_n(s)-b_n(t)),
    K_n=D_(n+1) : D_n^infinity.

Then (T) is exactly: K_n is a proper ideal for some n. Equivalently,
V(D_(n+1)) minus V(D_n) is nonempty. Saturation removes the full
pre-existing source equivalence relation, not only the parameter
diagonal s=t. Saturating only by s-t can count old singularities.

An executable certificate may instead use the two ideals in C[s,t,w]

    (D_(n+1), w*(a_n(s)-a_n(t))-1),
    (D_(n+1), w*(b_n(s)-b_n(t))-1).

At least one must be proper. The two charts are needed because distinct
source points may differ in either coordinate. No uniform bound on n,
degree, or required computational search follows from this formulation.

## Surviving conditional suffix, nonclaims, next distinct test

If A and B1 survive independent review, then
delta_aff(C_(n+1))-delta_aff(C_n)=dim_C(A_n/A_(n+1)) is nonnegative,
and is positive exactly at a collision in (T). Our repaired control has
A_n=C[t] for every n, so even actual nonproperness and local orbit
etaleness supply neither positivity nor an upper bound. One positive
increment would still not be a contradiction without a separate bound
or an additional producer of continuing increments.

The next distinct test must use global entire etaleness away from C_n,
for example the closed off-diagonal correspondence together with the
actual missing-sheet compactification, to prove some K_n is proper.
It must retain the same F, actual nonproper component, and every branch.
The precise requested new input is an intersection theorem with these
source hypotheses, not a dimension estimate, periodicity assumption,
or conductor renaming. No such theorem is proved here.

No periodicity is deduced from finite boundary data. No surrogate is
transferred to the Keller source. No collision on an unrelated curve is
used as an ancestral collision of C_n. No growth bound, inverse theorem,
literature novelty, or controller promotion is claimed. After these two
tested versions, the degree/dimension producer and its local-orbit
repair should be retired at this scope, subject to fresh review.

## Evidence and freeze

The supplied author proposal was read at SHA256
`4b039cc4ae0f7f52e331ba9b447234ddb59ffa3fc3f20861ce8382ded0c6ed89`;
the mathematical contract at SHA256
`9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
No torus control or archived formula is needed for this result.
`certificates/exact_control.py` checks the displayed polynomial
identities, the escaping family, negative intersections, and positive
and mutated collision controls using exact arithmetic. The universal
nonproper-set and degree claims have the proofs above; finite checks
are only arithmetic verification. `certificates/freeze.json` identifies
the base and exact local payload hashes and patch digest for review.
