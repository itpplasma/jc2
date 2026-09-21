# A signed global Seifert/canonical balance and a finite filling-shape reduction

21 September 2026. DISCOVER / AUTHOR-PROOF. Independent review pending.
Initial source: jc2@c197f231a19bc6fd164c80aa492cc6a3024b991a.
Refresh before this checkpoint: 9200b4c720ce261d2d2eb70fef146a05d18756f8;
none of the T123 inputs changed. This is a conditional source consumer,
not a fresh review of actual-gluing/02, /04, or /05, and not a JC2 proof.

## Synchronization correction: parallel transfer theorem now on main

Before local publication, the refresh at
`0e348a3958ee89dbb8a64d15a4e4fb229be8a2ff` revealed the concurrent packet
`../actual-gluing/07-global-transfer-and-six-cap-patterns.md`, blob
`15ad30cadbd9dff2cec78a9417a75058decd0e2e`. It independently derives the
same simultaneous balance by homological transfer, and gives a stronger
cap-count and tail-length bound. It is now the canonical upstream location
for that six-case reduction. This file is retained as a source-pinned
independent derivation and sign check, NOT as a second new discovery or
an independent review. Our explicit full-inherited-cone corollary below,
the signed degree-ten control in 02, and the extensions in 03 are the
bounded contribution beyond the common reduction. No other agent's file
is replaced. The refresh to `9d06a04a990d057460894dcef871c0bbe28d598e`
changed only other lanes; those T123 premises were unchanged.

## 1. Exact input and independent derivation

Let 2 <= p < q be coprime, and write L=p+q. Use the WHOLE actual target
(p,q)-torus-knot exterior, not a Seifert subpiece of a larger graph manifold.
Let its connected finite cover have degree mu, trivial regular-fibre
monodromy N=1, and the actual source-end cap decomposition stipulated in
T123/actual-gluing/02--05. Supply the common oriented meridian/fibre marking.

The retained caps have meridian h_0, normal ramification one, and there
are d of them. Every missing cap j has a positive normal degree e_j and
primitive meridian

    lambda_j = a_j h_0j - alpha_j h,
    e_j*a_j = L*alpha_j - 1,     alpha_j >= 1, a_j >= 1.       (1)

Here h_0j is the lift of the POSITIVE target meridian to the e_j-fold
boundary cycle; h is the positive regular fibre. The cap topology is an
actual solid torus. These are the source/canonical conclusions of the
cited author packets, with their full hypotheses left visible. The claim
that those premises hold for an actual source still needs independent review.
There is no arbitrary choice of filling slopes in this input.

Because N=1 and the boundary longitudinal degree is one, the boundary
cycles consist of d retained singletons and the missing cycles. Hence

    mu = d + sum_j e_j.                                    (2)

The common step combines (1) with BOTH the relative Seifert Euler number and
the orbifold Euler characteristic of the same complete filling. No finite
singularity classification, finite-action classification, or source
Euler descent to a quotient is used in this step.

## 2. Fix the sign before doing any arithmetic

Choose integers beta_p,beta_q with

    q*beta_p + p*beta_q = 1.

Use the actual Seifert presentation

    h central, x^p h^beta_p=1, y^q h^beta_q=1,
    m=(xy)^(-1),

where m is the positive knot meridian and h has linking number pq.
One obtains this presentation from u^p=v^q=h by setting
x=u^(-beta_p), y=v^(-beta_q). The standard meridian is conjugate to
v^beta_q u^beta_p. The two Betti/Bezout relations must be matched to the
actual peripheral marking; an abstract equality x^p=y^q alone is not enough.

Define the SIGNED relative rational Euler sum in this convention. The target
sum with boundary section m is

    E_target = beta_p/p + beta_q/q = 1/(pq).                (3)

This is an explicitly specified convention, not an assertion that all
Euler-number sign conventions in the literature coincide with it.
Reversing h requires reversing the corresponding coefficients and (1),
not changing the sign in (3) while keeping the cap slopes unchanged.

For the lifted boundary sections h_0j (including retained singletons),

    E_cover = mu/(pq).                                     (4)

Here is a direct verification of the relative assertion. Cut out the two
exceptional fibres so the fibration is a trivial circle bundle over a
pair of pants, with its fixed section. Since h has trivial monodromy,
the cover is pulled back from a base cover. A cycle of x of length l|p
has lifted pair (p/l,beta_p); its contribution is beta_p*l/p. Summing over
all x-cycles gives mu*beta_p/p. The analogous sum over y-cycles gives
mu*beta_q/q. Include order-one pairs: removing them shifts an integer
coefficient and must NOT discard their contribution. Lifts of the third
boundary section are exactly the meridian powers m^e. The pulled-back
pair-of-pants section supplies the product/handle relation without an
unrecorded fibre power. This proves (4). Equivalently it is the usual
relative Euler-class pullback law at base degree mu and fibre degree one.

Let Z be the actual filled manifold. Its signed Euler sum is consequently

    E_Z = mu/(pq) - sum_j alpha_j/a_j.                      (5)

Retained regular fillings contribute zero in these sections. This formula
keeps all section twists; replacing the relative Euler sum by only the
fractional parts of the surviving cone coefficients would be incorrect.

## 3. The global identity

Write chi_orb for the Euler characteristic of the CLOSED filled base
orbifold. The cover of the disc with its two cones has orbifold Euler
characteristic mu*(1/p+1/q-1). A retained cap restores an ordinary disc;
a missing cap adds a disc with cone order a_j. Therefore

    chi_orb = mu*(1/p+1/q-1) + d + sum_j 1/a_j
            = mu*L/(pq) - sum_j e_j + sum_j 1/a_j.          (6)

Multiplying (5) by L, and using (1), gives

    L*E_Z = mu*L/(pq) - sum_j e_j - sum_j 1/a_j.

Thus

    chi_orb - L*E_Z = 2*sum_j 1/a_j.                       (G)

This exact identity applies before declaring that Z is a sphere. The two
terms on its left are different invariants; neither is the surface Euler
characteristic chi(X). The use of source T2 was upstream, to obtain N=1
and the stated source premises. The factor 2 in (G) is essential.

## 4. T3 turns (G) into a bounded list of filling shapes

There are no fibre slopes, since all a_j are positive. If Z is S3, the
closed base is a sphere with at most two genuine cones. Write their orders
as A,B, padding with 1 if there are fewer than two. Then

    gcd(A,B)=1,
    chi_orb=(A+B)/(AB),
    E_Z=epsilon/(AB), epsilon in {+1,-1}.                  (7)

The last equality is the signed abelian-presentation determinant for a
sphere with at most two cones (a lens space); both signs are possible.
There is no general justification for choosing epsilon=+1.

Let k be the number of REGULAR missing caps (a_j=1). Set delta_A=1 when
A>1 was introduced by a missing cap, and zero when A is inherited from
the exterior or is the padding value 1. Define delta_B similarly. Each
missing exceptional cap contributes exactly one of these two cone slots.
Then (G) gives the integral identity

    epsilon*L = A+B - 2*k*A*B - 2*delta_A*B - 2*delta_B*A.  (T)

All inherited cone orders divide p or q and hence are at most q. Write
s for their number, and j for the number of exceptional missing caps.
For at least one missing cap, the complete possibilities from (T) are:

| s | j | Orders / parameters | Forced relation |
|---|---|---|---|
| 2 | 0 | A,B inherited; k>=1 | epsilon=-1; 2kAB=L+A+B |
| 1 | 0 | B inherited; A=1; k>=1 | epsilon=-1; 2kB=L+B+1 |
| 1 | 1 | A new, B inherited; k=0 | epsilon=+1; A=L+B |
| 1 | 1 | A new, B inherited; k>=1 | epsilon=-1; (2kB-1)A=L-B |
| 0 | 0 | A=B=1; k>=1 | epsilon=-1; 2k=L+2 |
| 0 | 1 | A new, B=1; k=0 | epsilon=+1; A=L+1 |
| 0 | 1 | A new, B=1; k>=1 | epsilon=-1; (2k-1)A=L-1 |
| 0 | 2 | A,B new; k>=0 | epsilon=-1; A+B+2kAB=L |

Proof: substitute the indicated delta-values into (T). In the two-inherited
case, 2AB>A+B; in the one-inherited cases B<L. These inequalities settle
the signs and eliminate the omitted alternatives. For example k=0 with
one new and one inherited cone gives epsilon L=A-B, so the negative
choice would require the inherited B to exceed L. The other cases are
immediate integer rearrangements. The padding value 1 is not a real cone.

Consequences for FIXED p,q:

* Each cone order is at most L+q.
* k <= floor((L+2)/2). Consequently there are at most
  floor((L+2)/2)+2 missing caps (a deliberately nonsharp bound).
* There are finitely many (A,B,origins,k,epsilon) patterns, independent
  of mu. The table is a proved coverage statement in this exact category,
  not a pattern guessed from a finite scan.

For the k bound, in the first row use
k=L/(2AB)+1/(2A)+1/(2B), and A,B>=2. In the second use B>=2.
In the other positive-k rows, solve for k and use A>=2 and B>=2
when present. The largest displayed bound is attained in
the zero-cone row. The order bound is immediate from the table.

This is NOT a finite list of Keller maps or even of complete source records.
For fixed cap orders, alpha_j, normal degrees and mu can remain unbounded.
Their exact remaining arithmetic includes

    alpha_j L = 1 (mod a_j),
    e_j=(L alpha_j-1)/a_j,
    mu=pq*(sum_j alpha_j/a_j + epsilon/(AB)).              (8)

The original finite monodromy and all source conditions remain necessary.
For (p,q)=(3,4), the inherited (A,B)=(3,2), k=1 row permits
mu=12t-2, e=7t-1, d=5t-1, alpha=t for every t>=1 at the numerical level.
No all-t cover or source realization is asserted by this observation.

## 5. A uniform excluded subfamily

Suppose the lifted exterior contains surviving cone orders p AND q.
T3 leaves no space for a new cone, so every missing cap is regular and
A=p,B=q. Equation (T) becomes

    epsilon*(p+q) = p+q-2kpq, k>=1.

If epsilon=+1 it forces k=0. If epsilon=-1 it forces
k=(p+q)/(pq), strictly between zero and one for coprime 2<=p<q.
Both are impossible. If there are no missing caps, (2) and N=1 make all
meridian cycles singletons; since a knot meridian normally generates its
group, the connected cover has mu=1.

Thus a nontrivial source satisfying all these hypotheses and T3 cannot
retain both full target cone orders in its exterior cover. The conclusion
is uniform in mu and in the finite analytic singularities of D. It does
NOT exclude the cases where cone orders split or disappear. Packet 02
constructs a degree-ten topological control in exactly that remaining case.

## 6. Source applicability and imports

The source contribution of T1/T2, the whole-exterior marking, the actual
solid-cap identification, and (1) are precisely the separate author
premises in T123/actual-gluing/02, /04, /05. This note does not repair or
promote those premises by citing its own consequence. It supplies a conditional
consumer once they are independently validated. In particular this theorem
cannot be applied to an arbitrary Seifert subpiece, to a fictitious cap,
or to special nonprimitive infinity without a new source adapter.

Classical input checked in primary mathematical sources during this session:
Allen Hatcher, Notes on Basic 3-Manifold Topology, section 2.1, pp.25--26
(section/slope conventions) and p.31 (at most two cones gives a lens space;
unimodular gluing gives S3). Those pages were read, including screenshots
of pp.25 and 31. URL: https://pi.math.cornell.edu/~hatcher/3M/3M.pdf
The determinant and the signed pullback calculation used here are derived
above in a single convention, rather than importing an unchecked sign.
Gareth Wilkes, Profinite rigidity for Seifert fibre spaces, Geometriae
Dedicata (2017), Proposition 4.1, records the standard Euler pullback law;
its statement was inspected, but the relative proof above is independent.
DOI: 10.1007/s10711-016-0209-6.

Novelty: NOVELTY-UNRESOLVED. No independent review, source construction,
Lean proof or unrestricted JC2 conclusion is asserted.
