# A deepest member with no smooth ramification, and an actual rotational multi-core

21 September 2026. Author: Codex special-infinity worker. **AUTHOR-PROOF**;
fresh independent review required. Research base:
`41532917e118acf92b36458a76da0586e16f6b2e`.

Prompt 2: "Special infinity: actual N-sheet corridor/core theorem."
There are two separate results. Sections 1--3 refute the universal fixed-p
ONE-local-root smooth-block forest, even after allowing arbitrary smooth
ramification indices. Sections 4--6 replace it by a conditional all-even-N
rotational multi-core theorem and verify that theorem for the exact control.
This closes that complete-divisor source class at author scope. It does not
produce a core for arbitrary deepest members or prove unrestricted JC2.

## 1. Literal deepest (4,14) member

Set

    p=t^4+t,
    q=t^14+(7/2)t^11+(35/8)t^8+(35/16)t^5+(35/64)t^2.    (1)

With the monic Laurent branch w=p^(1/2),

    q=Pol_(>=1)(w^7+(35/128)w).

This follows by expanding `(t^4+t)^(7/2)`: its last positive term is
`(35/128)t^2`, and `Pol_(>=1)(w)=t^2`. By the corrected C277 normal form,
(1) is deepest of type `(m',r,s)=(2,2,7)`. The actual p-fibre has FOUR
normalization sheets.

For the divided differences A=(p(t)-p(u))/(t-u), B=(q(t)-q(u))/(t-u),

    Res_u(A,B)=(4t^3+1)^2 R(t)/2^18,
    R=3584t^18+21504t^15+52672t^12+66112t^9
                         +44504t^6+16144t^3+3375.        (2)

This is nonzero, so the divided differences have no common factor over
C(t). Hence `C(p,q)=C(t)`. Monicity of p proves finiteness, so C[t] is
the actual affine normalization. The polynomial parametrization has one
point over infinity. No reduced degree is substituted for its degree four.

## 2. All ramification is singular; every local cluster is proper

The derivative quotient is the exact polynomial

    q'=A_0 p',       p'=4t^3+1,
    A_0=(7/32)t(16t^9+40t^6+30t^3+5),
    A_0' mod p'=-35/16.                                 (3)

Each of the three p-critical parameters a has p''(a)!=0 and

    (p''q'''-q''p''')(a)=315a/2 !=0.

Its branch is an ordinary cusp. There are no other zeros of p', hence no
finite smooth projection-ramification point of ANY index.

There is also no local cluster containing all four fibre punctures. The
only critical values are c=3a/4 with 4a^3+1=0. For every c, exact division
gives

    q mod(p-c)=(c^2/2)t^3+(c^3+15/64)t^2-(c/16)t+3c^2/8. (4)

On a regular fibre, constancy on its four distinct roots would make this
remainder constant. Its t-coefficient first forces c=0, where its
t^2-coefficient is 15/64, a contradiction.

At c=3a/4, the distinct roots of p-c are the roots of

    S_a(t)=(t-a)(t^2+2at+3a^2)=t^3+a t^2+a^2 t+3/4,
    p-c=(t-a)^2(t^2+2at+3a^2).

Their q-value at a is 57a^2/256. Formula (4) implies

    256(q-q(a)) mod(p-c)=72a^2 t^3+33t^2-12at-3a^2.

If all three distinct roots had that value, the displayed cubic would be
72a^2 S_a. But its t^2 coefficient is 33, whereas that of 72a^2 S_a is
72a^3=-18. Again impossible. Thus no finite fibre is a single image point,
which also excludes a local cluster whose local degrees sum to four.

It follows that a one-local-root ordered forest built ONLY from actual
smooth ramification blocks cannot exist in this p-projection. The root
cluster is proper and there is no smooth block to attach, even with repeated
transport paths. This does not refute changed projections or local-group
surjectivity by some other relations.

## 3. Complete finite profile and an empty radial corridor

The polynomial R in (2) is squarefree and coprime to p'. Therefore its
eighteen simple roots give nine ordinary nodes, and the three p-critical
points give the three ordinary cusps already found. Here is why the
resultant supplies this complete list. Each cusp accounts for precisely the
displayed double resultant factor. An extra branch at that cusp would add
a further collision factor, which is absent. Away from the cusps both
parameters of a collision are p-unramified. A simple resultant root then
means exactly one other parameter and a transverse intersection: two other
parameters or a tangent intersection would give multiplicity at least two.
No derivative common zero or other collision remains.

Let F(x,y)=Res_t(p(t)-x,q(t)-y). Birationality makes F the monic reduced
equation of y-degree four. Its exact discriminant is

    disc_y F=-(256x^3+27)^3 E(x^3)^2/2^72,
    E(z)=12845056z^3+11948032z^2+3800000z+421875.         (5)

Put b=4^(-1/3), x_c=-3b/4. For x_c<=x<=0,
`-27/256<=x^3<=0`. The quadratic E' has positive leading coefficient
and discriminant -14712678907904<0, so E is strictly increasing on R.
Moreover E(-27/256)=8891505/64>0. Thus the open real corridor `(x_c,0)`
contains no multiple-image value and no projection-critical value.

The covariance and base-fibre values are

    p(zeta*t)=zeta*p(t), q(zeta*t)=zeta^2*q(t), zeta^3=1,
    p^-1(0)={0,-1,-zeta,-zeta^2},
    q(0)=0, q(-zeta)=15zeta^2/64.                        (6)

They will give all four actual punctures in one based star.

## 4. General rotational-core theorem (conditional geometric hypotheses)

Let N>=4 be EVEN, let p=t^N+t, and let q in R[t] give a finite birational
normalization of an irreducible curve C. Assume:

(a) For every zeta^(N-1)=1, q(zeta*t)=zeta^d q(t), with
    gcd(d,N-1)=1; q(0)=0 and q(-1)!=0.
(b) Each p-critical point a_zeta=-b*zeta, b=N^(-1/(N-1)), maps to a
    point with exactly one normalization preimage, either smooth or
    unibranch singular. All remaining finite singularities are ordinary
    nodes. Distinct p-critical points have distinct image points.
(c) No multiple-image point of C has first coordinate in `(x_c,0)`,
    where x_c=-(N-1)b/N.

Then the local groups at the p-critical image points, using connectors in
ONE actual normal tube from the smooth point parametrized by t=0, jointly
generate pi_1(A2-C). If at least one of those points is singular, C284--285
excludes C as the COMPLETE irreducible nonproper divisor of a degree>1
polynomial Keller map. The same exclusion holds when they are all smooth,
because the generated group then fixes every retained sheet, and C2 supplies
one. This statement concerns a given curve satisfying (a)--(c); it does not
assert these hypotheses for all deepest curves.

## 5. Actual disks and SAME-tube connectors in that theorem

For real x in `(x_c,0)`, the equation t^N+t=x has exactly two real roots:

    t_-(x) in (-1,-b),       t_+(x) in (-b,0).

Indeed t^N+t has a unique real critical point -b, a strict minimum, since N
is even. Its other N-2 roots are nonreal conjugate pairs. The two real
q-values are distinct by (c). Every nonreal root has nonreal q-value:
otherwise its distinct conjugate would give the same image, violating (c).
Therefore the real chord between q(t_-) and q(t_+) meets no other fibre
puncture. It shrinks at x_c into the local two-sheet disk at a_1=-b.
The endpoint point is unibranch by (b), so a sufficiently small such disk
lies in its local ball. Following these actual chords transports that local
disk to the regular x=0 fibre, where its spine is [0,q(-1)].

Rotate this construction by `(x,y)->(zeta*x,zeta^d*y)`. Covariance (a)
makes this an automorphism of the same curve, not a deformation. The N-1
transported disk spines in x=0 are the segments

    [0,zeta^d q(-1)].                                    (7)

Their endpoints are distinct by the coprimality in (a), and their interiors
are pairwise disjoint. Take thin disks about them with a common small
central disk around the puncture 0 and otherwise disjoint. Their union is
a disk containing all N punctures. Each punctured disk group lies in the
associated transported local image, so van Kampen proves that those local
images generate the whole fibre-group image. The direct monic affine
fibre-surjection lemma used in C267/C293 makes that image pi_1(A2-C).

The connectors can be chosen in the actual normal tube, as follows. For
each spoke, follow on C the branch parametrized by zeta*t_+(x), from t=0
to a point sufficiently close to a_zeta. These arcs have disjoint interiors
on the normalization. They have disjoint images too: their x-coordinates
lie on distinct open rays, and (c) excludes other branches along each ray.
They lie in C^o before their endpoints in the small local balls.

Since p' is nonzero along each truncated arc, the vertical complex line
is a transverse normal direction there. Use sufficiently small vertical
normal circles, with radii varying continuously and shrinking as necessary
near the local endpoint. They can be chosen inside the transported disk
neighborhoods near the distinguished puncture q(zeta*t_+(x)). At x=0 all
circles are the same circle around 0, and fix one common basepoint on it.
This gives the whisker for each local disk by a path in the same normal
circle bundle over the union of these arcs. Extend that tube to C^o if
desired; only this finite compact set of truncated arcs is used.

Thus the based local images in the disk-generation argument are literally
the normal-tube local images in C284. They are not first generated with
arbitrary whiskers and subsequently conjugated independently. If a smooth
critical point occurs, its local image is the positive normal-meridian
group and fixes all retained labels in this tube. The bad unibranch local
images have a common retained fixed sheet by C284's source-Euler theorem.
Together all these generating groups fix that sheet, contradicting
transitivity for mu>1. This proves the source assertion in section 4.

## 6. Exact application and remaining frontier

For (1), sections 1--3 verify (a)--(c) with N=4 and d=2. There are three
ordinary cusps and nine nodes; every p-critical point is one of the cusps.
The three disks (7) are a genuine same-tube multi-core. C284--285 therefore
excludes (1) as a COMPLETE irreducible Keller nonproper divisor in every
covering degree mu>1, subject to independent review of this new producer.

The companion exact checker verifies the series, derivatives, resultant,
squarefreeness, all-value noncollapse, discriminant and corridor polynomial
inequality. It does not infer topology from a group fingerprint. No Sage
complement computation is used by the proof. A deliberate q+t mutation
breaks p' divisibility and is rejected by the no-smooth-block check.

The result changes the producer required by prompt 2: fixed-p smooth-block
forests are not universal, whereas several singular local groups can form
the needed actual common-tube core. Conditions (a)--(c), especially the
empty corridor and its covariance, still need replacement or production
for a general deepest member. Changed-projection forests and unrestricted
multi-core generation remain open. No universal special-infinity or JC2
closure is asserted.

Frozen source-consumer imports: C284 SHA256
`0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7`;
C285 review SHA256
`8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5`.
