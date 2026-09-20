# Fresh Luna review — general peripheral saturation

VERDICT: PASS (scoped)

REVIEWED SCOPE: the squarefree puncture bundle, the universal smooth
discriminant, normality of the fixed-fibre image, transverse meridians for
both boundary hypersurfaces, and the mixed-braid/cabling lift to the full
centralizer in B_n. The all-ordinary graph-dual family is covered when the
stated H_c-squarefreeness holds. This review does not infer injectivity of
the affine complement root map or any downstream Euler/T2/T3 claim.

FIRST BAD BRIDGE: none in the proof of (4) at the stated scope. The one
implicit bundle detail is that lifting a source base loop to a closed loop in
the circle bundle uses pi_2(F_c)=0; here F_c is C minus finitely many points,
so the correction is valid. The first application gap remains the separately
acknowledged full-complement root-map isomorphism.

EVIDENCE: exact replay of `/tmp/astra-general-peripheral-check.py` (exit 0);
direct polynomial division, derivative, discriminant, and infinity-leading
term calculations; the proper-complex-subset pi_1-surjectivity argument; and
an independent mapping-class collapse/cabling argument for the half-twist
centralizer. No Fable20 path-tree construction was used.

## Frozen inputs and source hashes

- Candidate: `/tmp/astra-general-peripheral.md`, SHA-256
  `3fd108e484906bfbde538a0e7f63f1b069f7f6715034c8c6f2774e794de71c2d`.
- Candidate checker: `/tmp/astra-general-peripheral-check.py`, SHA-256
  `bb945e97384a0a4ae8ac08c3e931675410f863f9a09af9f3a824504626f4f435`.
- Frozen research pin: `9fc218c26f730a7e47a3457654fce680b5850dbf`.
  The shared research checkout has unrelated edits, so cited packets were
  read with git show at this pin. The candidate's source snapshot was
  `/tmp/jc2-sol-wave-20260920`; no Fable20 path-tree result was imported.
- Relevant pinned SHA-256 values: C/21
  `74e0e005f1b2b93dbd0a99fa159dd6cc5eef4655d73bfe72e05d936e22eeb3de`,
  C/54 `0532479ead510d7247638746a3f34171d162f37b0bff66f18b01d676e1070733`,
  C/62 `36b9ec530abf2d7c8fde39f2688cbf07c5257d6a168ddb4c2e100039355a459e`,
  torsion/07 `3b452d9aba98f86f2b25c0764a18c24d209604fc882ae9b62a10c0c748de5ea1`,
  torsion/13 `63b9636a19c49fcaab8611214cd81d07f002a98abfa834bafad55ec197d0a90e`,
  and torsion/14 `c887d203d354b51b306c144866367d380ba930956eaf8d4d32c209b52e237341`.

## 1. Squarefree puncture dictionary and infinity control

For m=n-2, division gives

    q_(c,t)(z)=[f_c(z)-f_c(t)-f_c'(t)(z-t)]/(z-t)^2,
    q_(c,t)(t)=f_c''(t)/2.

At a simple flex, f_c''(t0)=0 and f_c'''(t0) is nonzero; the remaining
roots of q are simple, so J_c(t0)=disc_z(q) is nonzero. At a bitangent with
distinct parameters t0,u0, q_(c,t0) has one double root u0, and

    partial_t q(u0)=-f_c''(t0)/(u0-t0) is nonzero,
    partial_z^2 q(u0)=f_c''(u0)/(u0-t0)^2 is nonzero.

Thus the discriminant has a simple zero in t at each branch of every
ordinary node. A repeated flex, cusp/bitangent coincidence, triple contact,
or simultaneous extra collision makes H_c=f_c'' J_c nonsquarefree.
Conversely, under the stated ordinary-only geometry, these are all the zeros
and each is simple. Hence the squarefree condition is the correct algebraic
scope for the claimed family (affine singularities only).

At infinity, with z=tw,

    t^(-m) q_(c,t)(tw) -> Q_n(w),
    Q_n(w)=[w^n-nw+n-1]/(w-1)^2.

The numerator has no repeated root away from w=1; at w=1 it has exactly a
double root and Q_n(1)=n(n-1)/2 is nonzero. Therefore

    deg_t J_c=m(m-1),  lc(J_c)=disc(Q_n) is nonzero,
    deg_t H_c=m^2,     lc(H_c)=n(n-1)disc(Q_n) is nonzero.

No finite puncture escapes through infinity as c varies locally, and a
squarefree fibre has exactly m^2 punctures. The checker reproduced these
identities for n=4,...,9, including the quartic control and the monomial
nonsquarefree negative controls.

## 2. Universal bundle and normality of the fixed-fibre image

Let Y=C_t times Poly_m, with

    A={q(t)=0},  B={disc(q)=0},
    E=Y minus (A union B).

The map (t,q) -> (z-t)^2 q(z) identifies E with the smooth discriminant:
one distinguished double root and m unordered simple roots different from
it. Thus E is the mixed configuration space and pi_1(E)=B_(1,m). The
coefficients in degrees n-1,...,2 give a triangular polynomial coordinate
isomorphism Y = C_t times C_c^m, with inverse q_(c,t). Consequently

    E_W=E intersect (C_t times W) -> W,
    W={c: disc_t(H_c) is nonzero},

is locally a fibration with fibre F_c=C minus Z(H_c). Root discs give the
local trivializations; the constant nonzero leading term gives the required
control at infinity. A nonempty Zariski-open subset of C^m is path connected
for m>=2.

The omitted set E minus E_W is a proper complex algebraic subset. A based
loop in the smooth complex manifold E can be perturbed off it, so
pi_1(E_W) surjects onto pi_1(E). The fibration exact sequence makes the
fixed-fibre image normal in pi_1(E_W); its image N is therefore normal in
pi_1(E).

Both A and B are irreducible, distinct hypersurfaces: A is linear in the
constant coefficient of q, and B is the irreducible repeated-root
discriminant. Since Y=C^(m+1) is simply connected, its complement is
normally generated by meridians of these two components. A nullhomotopy disk
can be made transverse to their smooth loci and disjoint from their
singular/intersection strata.

For a fixed squarefree c, every simple flex gives a positive t-meridian of A
in F_c; every node parameter gives a positive t-meridian of B, by the two
nonzero derivatives above. There is at least one of each (m>=2 and
m(m-1)>0). Their conjugates lie in N, so normality gives

    image[pi_1(F_c) -> pi_1(E)] = pi_1(E)=B_(1,m).

This is the load-bearing all-degree saturation step, and it does not use a
path-tree assignment of individual node meridians.

## 3. Normal circle and the full centralizer

The unit normal circle bundle T of E=Delta^sm has the concrete local model

    (t,q,w) -> ((z-t)^2-w)q(z),  |w|=epsilon(t,q)>0.

One positive w-turn exchanges the two split roots once, hence maps to a
standard half-twist a_*=sigma_1 after choosing the base frame. The base
configuration has one distinguished point and m unordered ordinary points,
so its braid quotient is B_(1,m).

Independently, in the disk mapping-class model, a braid centralizing a_*
must preserve the regular-neighborhood curve of its supporting two-puncture
arc (square the half-twists and compare Dehn twists). The arc is unique in
that two-puncture disk, so the centralizer is the arc stabilizer. Collapse
that disk to one distinguished puncture. The exact sequence is

    1 -> <a_*> -> C_(B_n)(a_*) -> B_(1,m) -> 1.

The kernel is the two-puncture disk mapping class group B_2=<a_*>; cabling
mixed braids gives lifts of every quotient element. The kernel is central
because every arc stabilizer preserves the positive half-twist. Thus the
root image of T is exactly C_(B_n)(a_*), including the full center and all
internal framings. This verifies the mixed-braid cabling lift without
Fable20.

For the plane slice, varying the constant term by delta gives locally

    w=-delta/q_(c,t)(t)+O(delta^2),

with nonzero linear coefficient on F_c. The plane is therefore transverse to
the discriminant and its normal-circle map has degree one. The diagram
T_c -> T, F_c -> E has lower pi_1-map onto and fibre degree one. To make the
lifting argument explicit, F_c is aspherical, so the circle-bundle exact
sequence makes every source base loop lift to a closed total-space loop; a
fibre power corrects the remaining difference. Hence pi_1(T_c) -> pi_1(T)
is onto, and its root image is the full centralizer.

## Conditional suffix and non-claims

The result applies to every n>=4 with squarefree H_c, including the
all-ordinary simple-flex/simple-bitangent graph-dual family. It proves only

    root-image(peripheral normal bundle)=C_(B_n)(a_*).

If the affine complement root map is known to be an isomorphism, this becomes
an actual peripheral subgroup identification in the complement group. If a
source monodromy already factors through the root map, the same image theorem
is enough for the stated centralizer invariance. No injectivity is proved by
the packet, and no arbitrary complement action may be silently treated as a
braid action.

No source Euler identity, cusp compatibility, T2/T3 contradiction,
unrestricted JC2 conclusion, or singular/non-squarefree family is certified.

UNNECESSARY DEPENDENCIES: Fable20 path trees, individual Artin-word choices,
and a generic-plane Lefschetz theorem are not needed. The finite checker is
an algebraic control, not a proof of the topological bundle statements.

REOPENING CONDITION: reopen if a claimed application has n=3, a nonsquarefree
H_c, no literal root-map factorization, or a normal framing whose local split
coordinate is not degree one. For full complement claims, add an independent
injectivity proof before promoting the root-image result.
