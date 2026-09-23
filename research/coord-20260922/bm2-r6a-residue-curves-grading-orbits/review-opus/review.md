# Review: id-12 residue curves are grading orbits (bm2-r6a-residue-curves-grading-orbits)

    1 VERDICT   INDEPENDENT-PASS-WITH-SCOPE (fresh reviewer, not the author); no bad bridge.
    2 LEMMA     phi_l=(l^4x,l^6y) maps C_(s,m,k) onto C_(ls,l^2m,l^3k); F is weighted-homogeneous of degree 24 (exact, 172/172).
    3 ORBIT     On id-12, {m=cs^2, s!=0} is ONE C^*-orbit of (1,c,6(1+c)), so pi_1 is constant by an explicit isomorphism.
    4 EXCLUDE   Full punctured curves c=-2,4/3,-32,-3/4 fall to the IPWS abelian consumer; level EXACT-COMPUTATION-SCOPED.
    5 BASE      pi_1=Z is sirocco ZvK (bl4 2-engine, author, and this review at new orbit points with new projections).
    6 NOT       c=8/81,-12 stay nonabelian (consumer silent); the s=0 orbit is non-Z (consistent with B_3); ids 7,8 untouched.
    7 NOVELTY   The isomorphism is already in bb6 s.1 and bl4 used it; the full-curve corollary (withheld by bl4) is new.
    8 DEFECTS   rerun_zvk.log lacks the claimed contpath grep; the claimed F-match with bl4 is not scripted (non-decisive).
    9 CONTROLS  3D, fold cusp, Briancon, C*xC, RK, Danielewski fail at the consumer/plane input; s=0 is never an orbit member.
   10 BASE      befbc3aa; sha256[:16] proof 71350cbc, grading.py f42e6fd5, .sage c649d77f, rerun_zvk.sage 1916b41d, log 7a0116d2.

## 1. Reconstruction of the decisive step

In the weights (t,s,m,k)=(1,1,2,3), every monomial of p has weight 4 and every monomial of q has
weight 6 (for example s m t: 1+2+1; m k t, s k t^2, m^2 t^2: 6). So p_(l.a)(lu)=l^4 p_a(u) and
q_(l.a)(lu)=l^6 q_a(u). Since u -> lu is a bijection of C, C_(l.a)=phi_l(C_a) as sets; the image
is closed because deg p>0. For l!=0, phi_l is a linear automorphism of C^2, so the complements are
diffeomorphic. id-12 is invariant because k-6s(s^2+m) is homogeneous of weight 3. On m=cs^2, the
map s -> s.(1,c,6(1+c)) is a bijection from C^* onto the punctured curve, so each curve is one
orbit. Neither Lemma LC nor any discriminant pattern is used. Membership conditions (c!=1/4, i.e.
t1!=t2; birationality) are orbit-invariant, but the exclusion is pointwise and does not need them.

## 2. Own oracles (different code paths; files in this directory)

* `oracle_weights.py` (sympy). p and q are obtained by integrating bb6's stated p' and q', not
  copied. F=Res_t(p-x,q-y) is formed symbolically in Q[x,y,s,m,k]: all 172 monomials have
  4a+6b+c+2d+3e=24, and F(l.a)(l^4x,l^6y)-l^24 F(a)(x,y) expands to 0. This is a complete proof.
  The author's engine-2 check (5 (x,y) samples per trial) does not determine a bidegree-(6,4)
  identity on its own, but it was never decisive, since engine 1's p,q identity proves the set claim.
* `oracle_zvk.sage` computes F by Sage resultant at the numeric point. The default input is the
  swapped projection F(y,x) (6 strands over the y-line); "shear" means F(x+y/5,y). bl4 used X-Y/3
  and the author used no change, so both inputs are new. pi_1 is evaluated at orbit points that
  bl4 and the author did not use. Every run checks id12-defect=0 and the value of c, and takes 8-52 s.

| curve | orbit point (s,m,k) | input | simplified gens/rels | abinv | reading |
|---|---|---|---|---|---|
| cA c=-2   | (-2,-8,48)     | swap  | 1/0 | [0] | Z |
| cC c=4/3  | (-1,4/3,-14)   | swap  | 1/0 | [0] | Z |
| cC c=4/3  | (2,16/3,112)   | shear | 1/0 | [0] | Z |
| cD c=-32  | (1/2,-8,-93/4) | swap  | 1/0 | [0] | Z |
| cE c=-3/4 | (2,-3,12)      | swap and shear | 1/0 | [0] | Z |
| cB c=8/81 (control) | (3,8/9,178) | swap | 3/4 | [0] | nonabelian, same shape as bl4 |
| s=0 (control) | (0,4,0)    | swap  | 2/1 | [0] | non-Z; F is not squarefree (2:1) |

The cA shear run hit the 120 s timeout (logged); the swap run covers that point. The lemma's
prediction holds: Z appears at new orbit points with new braid-monodromy input, and neither
control collapses to Z. The group type at s=0 was not identified here.

## 3. Defects (non-decisive)

* s.3 says rerun_zvk.log records a source grep showing that ZvK calls sirocco's contpath and
  contpath_mp. The log has no such grep. It prints "No module named 'sirocco'" because the
  script imports the wrong module (the right one is sage.libs.sirocco). The underlying fact holds:
  Sage 10.9 zariski_vankampen.py line 567 imports contpath and contpath_mp from sage.libs.sirocco.
* s.3 says the Groebner eliminant "matches bl4's F up to a scalar". The script only asserts that
  the eliminant is unique and prints its degrees; it never compares it with bl4's F.

## 4. Dependency closure and applicability

The bb6 s.1 family and the U12 boundary with its 6 residue curves (c=0 and s=0 non-members) are
Opus IPWS (bm1-review-u12-constancy). The consumer UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM
is IPWS: registry lines 105/236 say "excludes any complete divisor with cyclic complement". The
base pi_1=Z values (bl4-r6a-residue-curves-pi1) are ECS and have no scoped review. They are now
replicated three times by sirocco ZvK, which is still ECS and not a proof. A member is a
hypothetical Keller map whose complete nonproper divisor is C, after target affine normalisation,
which preserves the complement. Cyclic pi_1 forces mu=1 through the consumer, which uses the plane
source and the etale mate. The final labels are right: the lemma is AUTHOR-PROOF, now reviewed,
and the full-curve exclusion is EXACT-COMPUTATION-SCOPED.

## 5. Controls

The orbit lemma is dimension-free: it transports a group along an isomorphism and proves nothing
about invertibility. The 3D control (docs/control-normalization.md) has a nonproper surface in
A^3, with no plane-curve complement or ZvK input, so it fails at the plane consumer input rather
than at the lemma. Fold cusp and Briancon have no Keller mate. C*xC, RK and Danielewski fail at
the consumer or the plane target (bb6 s.4, unchanged). The s=0 control: an s!=0 orbit never
reaches s=0, so Z cannot be carried to the separate non-Z orbit (0,l^2,0). The cB control: a
nonabelian group stays nonabelian along its orbit, so the consumer does not fire.
