# D0-28: cubic saturation forces a single unibranch singularity

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
No unrestricted JC2 conclusion is claimed.

## 0. Setup

Assume the all-n cubic pseudo-covering setup of D0/27:

    [K:E]=3, [L:K]=n, [L:E]=N=3n,

with unique cubic branch curve D and decoded-plane missing dicriticals above D.
Write these missing components as

    E_j -> D^nu ~= A1,

with generic transverse index e_j and finite curve-map degree f_j.

D0/27 proves

    sum_j e_j f_j = 2n,                                (0.1)

and exact Orevkov saturation

    d_q=e_j ell_q                                      (0.2)

at every finite point q of every E_j, where ell_q is the local degree of
E_j->D^nu and d_q is the local finite-normalizer multiplicity.

Every e_j is at least two because the underlying cubic missing prime has
ramification index two.

## 1. D has no normalization collision

Let p be a finite target point of D and suppose its normalization has b>=2
distinct points

    t_1,...,t_b in D^nu

above p.

For a fixed missing component E_j and a fixed t_i,

    sum_(q over t_i) ell_q = f_j.

By saturation (0.2), the total local fibre length contributed by E_j over
all b normalization branches at p is exactly

    b e_j f_j.

Summing over j and using (0.1), the missing part of the finite fibre over p
already has length

    b * 2n >= 4n.                                      (1.1)

But the full finite normalization has degree N=3n. This is impossible.

Therefore:

**Theorem UC.** The normalization map

    nu:D^nu=A1 -> D

is injective on finite points.                               (1.2)

Thus every finite singularity of D is unibranch. In particular D has no
node, tacnode with two normalization branches, or self-intersection.

## 2. A singular normalization value forces simultaneous tangential ramification

Fix t in D^nu. Suppose some q in E_j above t has

    ell_q=1.

Then (0.2) gives d_q=e_j. Orevkov Lemma 5.2 says the composed map from the
dicritical component E_j to the target is a nonsingular local embedding at q.

Because E_j->D^nu is also unramified at q, the normalization map
D^nu->D must be a local embedding at t. Hence D is smooth at nu(t).

Contrapositively:

**Theorem SR.** If nu(t) is singular on D, then for EVERY missing component
E_j and EVERY q above t,

    ell_q >= 2.                                        (2.1)

So a singularity of D is visible as simultaneous total tangential
ramification in every decoded missing dicritical.

## 3. There is at most one finite singular point

For a polynomial map

    a_j:E_j=A1 -> D^nu=A1

of degree f_j, affine Riemann--Hurwitz gives

    sum_q (ell_q-1)=f_j-1.                             (3.1)

At a singular normalization value t, condition (2.1) implies that if s_j(t)
is the number of points of E_j above t, then

    s_j(t) <= f_j/2,

and its ramification contribution is

    sum_(q over t)(ell_q-1)
      = f_j-s_j(t)
      >= f_j/2.                                        (3.2)

If D had two distinct finite singular normalization values, (3.2) at both
would spend at least f_j ramification, exceeding f_j-1.

Therefore D has at most one finite singular point.

## 4. D is not smooth, hence has exactly one unibranch singularity

If D were smooth, Theorem UC and D^nu=A1 would make D isomorphic to A1.

The classical no-A1-component theorem for the nonproper-value set of a
noninvertible polynomial Keller map excludes this.

Consequently:

**Corollary CUSP.** D has exactly one finite singular point p_*, and it is
unibranch.                                                       (4.1)

For every j, every point of E_j over its normalization value t_* is ramified.

In particular

    f_j>=2 for every j.                                 (4.2)

This is stronger than merely knowing D is a singular polynomial curve.

## 5. Numerical consequences

Since e_j>=2 and f_j>=2,

    e_j f_j >=4.

Together with sum e_jf_j=2n, the number of missing components above the cubic
branch is at most

    floor(n/2).                                         (5.1)

For n=2 this leaves one component with e=f=2, exactly the last local case
eliminated in D0/26.

For n=3, the equality 2n=6, e_j even at the cubic ramification layer, and
f_j>=2 force a UNIQUE component with

    e=2, f=3.                                           (5.2)

The degree-three polynomial map E=A1->D^nu=A1 has total finite ramification
two. Since every preimage over t_* is ramified, the fibre over t_* can only be

    one point q_* with ell_(q_*)=3.                    (5.3)

Thus saturation gives

    d_(q_*)=e ell=6.                                   (5.4)

After affine changes of coordinates on E and D^nu, the map E->D^nu is
therefore z->z^3.

So the first unresolved n=3 cubic decoder has one missing dicritical of
transverse index two, cubically ramified over the unique unibranch target
singularity, with local finite multiplicity six.

## 6. Local monodromy control for n=3

In the nine-sheet decoded plane cover, the generic branch meridian around D
has natural cycle type

    (2,2,2,1,1,1),                                     (6.1)

because e=2,f=3 and the retained decoder block has three fixed sheets.

At the singular point p_*, the local finite component containing q_* has
degree six by (5.4). Its local monodromy subgroup therefore has an orbit of
size six and is normally generated by conjugates of the generic branch
meridian.

Unlike the n=2 case, this is group-theoretically possible: three shifted
reflections on two 3-element decoder blocks can generate a dihedral/S_3-type
subgroup acting transitively on six points. Therefore (6.1)--(6.4) are a
sharp residual control, not a contradiction.

This explicit positive group control is retained to prevent an invalid copy
of the D0/26 transposition-orbit argument to n=3.

## 7. Location of the finite identification cycle

The curve D itself has injective normalization by Theorem UC, so it contributes
no finite normalization-identification cycle to the nonproper curve.

D0/27 says the entire nonproper divisor is

    D_0 union D.

The independently reviewed finite-cycle theorem requires the identification
graph of this union to contain a cycle. Therefore every required finite cycle
must use:

- a self-identification of D_0, or
- intersections between D_0 and D,
- or both.

The decoded source-line argument already forces D_0 to have a normalization
collision, so the requirement is compatible. No contradiction is inferred.

## 8. Exact next target

For n=3,m=3 the surviving source record is now extremely rigid:

- decoded degree N=9;
- exactly two nonproper components D_0 and D;
- D has one unibranch singularity;
- one missing E over D with e=2,f=3, totally ramified ell=3 there;
- local degree six at that singular point;
- all Orevkov excess is zero;
- D_0 carries the decoder missing weight two and the finite identification
  cycle.

The next closure must couple the local degree-six singular fibre to the
decoder cyclic C_3 block structure and the D_0 collision on the SAME finite
normalization.

## 9. Fresh-Luna obligations

1. Rebuild the collision length estimate (1.1) from the finite-flat fibre.
2. Check the use of Orevkov Lemma 5.2 in section 2.
3. Verify the ramification count (3.1)--(3.2), including multiple preimages.
4. Check the no-A1 consumer at the exact nonproper-curve scope.
5. Reconstruct the n=3 arithmetic (5.2)--(5.4).
6. Verify that the degree-six local monodromy control is genuinely possible;
   do not promote it to an exclusion.
7. Keep finite-cycle topology separate from local cover monodromy.

Executed: exact local/global degree reasoning and live GitHub synchronization.
Not executed: CAS, Lean, repository gate, or independent review.
