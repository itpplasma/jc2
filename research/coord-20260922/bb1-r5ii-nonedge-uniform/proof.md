# R5(ii), hM=1, t<=1, D>=2: every survivor lies in two closed-form families; the named mechanism is exhausted there

- CLAIM. (F) Theorem F (no window). Take the cell constraints E1 with the sign lemma, E2, RH (3.2), cone divisibility, Lemma C, B3, the oriented lens (L), and Sigma+NODE_FREE (mu>=2e). They hold iff e=g+|x|, |x| in {1,2}, and the tuple lies in F1 or F2 (s.1). So the lens/B3/Lemma C window restriction g<=8 is removed, and |x|>g is impossible. (X) Exhaustion: every member of F1 u F2 satisfies all of these inputs. So lens + (B)/Sigma (numeric form) + Lemma C cannot exclude any non-edge survivor, uniformly or otherwise, and the non-edge set is infinite. Explicit family: (A,g,D,|x|,r,s,e,mu) = (1,g,g-1,1,3,g-1,g+1,3g-3), g>=6, g != 1 mod 3. (P) Lemma P (local, every survivor): the M-branch beta of C at z*=pi(z_s) is SINGULAR, and c_s>=1 extra C^2-sheets pass through z_s. So Delta_{z*}>=1 and d_s=e+c_s.
- STATUS: F and X are AUTHOR-PROOF. The algebra is re-derived in s.1. Enumeration is EXACT-COMPUTATION-SCOPED: three paths agree, see s.4. P is AUTHOR-PROOF, a reuse of the virtually-cyclic mechanism (docs/zero-correction-cyclic-germs.md l.80). Uniform non-edge exclusion: OPEN. It is not refuted, and no counterexample is claimed. Inherited inputs keep their status: w9r1 T2 inputs (i)-(iii) are COND/QU, B3 is review COND, Sigma is AP, NODE_FREE is IPWS.
- BASE: ecc349be; HEAD moved to 15837cbd, and no input file changed (git diff --stat empty). Scripts: closed_form.py (sha ac12e497fc46ab84, log closed_form.log) and gen_fold.py (sha 5e4a20f750aae9dd, log gen_fold.log). Both exit 0 in seconds.
- CELL: FA/08 RED R5 (positive-loss singular Y), subcell R5(ii) hM=1, t<=1, D>=2, non-edge mu>2e.
- MECHANISM: close the numeric system (lens congruence + Lemma C + B3 + RH/E1) in closed form, then test the named ingredients against it. P uses the local branched cover L(g,q) -> S^3 over the knot of beta.
- DEPENDS ON: w9r1 s.2-4 (E1, E2, RH (3.2), sign lemma, Lemma C). w9r2 s.1-3 (L; mu>=2e). w10r1 (2.1) (edge identity). gluing-two-branch s.1 identity (1), Sigma. C_20260921_R1_NODE_FREE_EXCLUSION. B2 local model (w9r2 s.1).
- CONTROL C*xC: dW_X = S^1xS^2, so E1/RH have no S^3 knot convention, and Sigma reads sum Delta = d. F fails at its first input (s.1 line 1). P's local part holds, but the cell does not exist.
- CONTROL Danielewski A^2 -> Y_(l+1) (review-luna): the target is not A^2, so there is no T(r,s) end. RH, E2 and Sigma(a) are absent. F fails at s.1 (RH). P is local and holds, and there Y_(l+1) is smooth (no z_s).
- CONTROL fold cusp W=(z^3+wz,w): g=1 (smooth source germ), e=2, c=1, beta a (2,3) cusp. It satisfies P's conclusion (c>=1, beta singular) and fails the cell only at g>=2 (P step 3). The index-3 analogue gen_fold (s.3) does the same.
- CONTROL Briancon: no mate, no Y, so it fails at the setup. 3D control (docs/control-normalization.md): dW = S^5, so there is no lens space or knot group, and it fails at P step 1 and F s.1. RK maps: the source is not A^2, so it fails at E1 (S^3 convention).
- FIRST GAP: the Z_g-equivariant local germ. Does a finite germ phi: (C^2,0) -> (C^2,0) exist that is invariant under (u,c) -> (eps u, eps^-e c), with critical locus exactly {u=0} of index e = g+|x|? Its degree is g(e+c_s) and it has a singular discriminant branch. If no such germ exists, the whole cell closes (edge included). The numeric route is exhausted.

## 1. Theorem F: closed form of the survivor set (AUTHOR-PROOF)

Here are the inputs, in w9r1/w9r2 notation, for t<=1 (A=1 when t=0), g>=2 (Y singular), x<0, D>=2:
E1: |x|D = gA-1. E2: mu = rs|x|/A. RH: |x|(r+s) = eA+1. Cone divisibility: A=1, or A|r, or A|s.
Lemma C: e <= g+|x|. B3: gcd(g,e)=1 and g <= e-1. (L): e = |x| (mod g). Sigma+NODE_FREE: mu >= 2e.
Step 1 (|x|<=g). This is w9r2 s.2. From g+1 <= e <= g+|x| and e = |x| (mod g) we get e = g+|x|.
Step 2 (|x|>g is impossible; new). RH and Lemma C give |x|(r+s) <= (g+|x|)A+1 < 2|x|A+1, so r+s <= 2A.
  - If A=1, then r+s <= 2, which is impossible.
  - If A|r, then s > r >= A, so r+s > 2A, a contradiction.
  - So A|s. Then s >= 2A would give r+s > 2A, so s = A.
  RH now reads |x|r = (e-|x|)A+1, where e-|x| = jg with j <= 1 (by (L) and Lemma C).
  - If j <= 0, then |x|r <= 1, which is impossible.
  - If j = 1, then |x|r = gA+1 = |x|D+2 by E1, so |x|(r-D) = 2 and |x| <= 2 < g+1 <= |x|, a contradiction.
Step 3. With e = g+|x|, RH and E1 give |x|(r+s-A-D) = 2 (w9r2 s.2), so |x| is 1 or 2. This yields two families:
  F1 (|x|=1): D = gA-1 >= 2, e = g+1, r+s = (g+1)A+1, mu = rs/A.
  F2 (|x|=2): g and A odd (B3: gcd(g,g+2)=1; E1: gA odd), D = (gA-1)/2 >= 2, e = g+2,
      2(r+s) = (g+2)A+1, mu = 2rs/A.
  Both families also require 2 <= r < s, gcd(r,s)=1, cone divisibility, and mu >= 2e.
Converse (X). Take any tuple of F1 or F2 with these side conditions.
  - E1 holds by the definition of D, and RH holds by the r+s formula.
  - Lemma C holds with equality. B3 holds: e-1 = g-1+|x| >= g, and gcd(g,e)=1. (L) holds: e-|x| = g.
  - E2 is an integer (A | rs). 1 <= e <= mu follows from mu >= 2e.
  So the set of numeric constraints is exactly F1 u F2. Sigma enters numerically only through mu >= 2e,
  and at the numeric level (B) is the same as Sigma (gluing-two-branch s.2, Equivalence). Hence
  no combination of the named ingredients excludes a member of F1 u F2.
Edge split (w10r1 (2.1)): A(mu-2e) = |x|((r-2)(s-2)-4)+2. Non-edge means (r-2)(s-2) > 2 in F1, and > 3 in F2.
  The edge is F1 with (r,s)=(3,4), or F2 with (r,s)=(3,5). The non-edge set is infinite. Put A=1 and (r,s)=(3,g-1)
  in F1. Coprimality needs g != 1 (mod 3), and mu = 3g-3 >= 2g+2 needs g >= 5. The first non-edge member is g=6:
  (1,6,5,1,3,5,7,15). The first non-edge survivor by mu is (3,2,5,1,3,7,3,7): g=2, an A_1 point, mu=7, e=3.
Remark. Sigma's per-point form would need the curve C's singular points, and w9r1/w9r2 never fix those.
  The numeric slack sum Delta = mu-e-1 is always positive here, so a uniform exclusion needs point
  data on C or local germ data at z_s (s.2-3), not more numerics.

## 2. Lemma P: at z_s the branch is singular and c_s >= 1 (AUTHOR-PROOF)

Setting: z_s in M is the singular point of Y, of type 1/g(1,-e), with g>=2. z* = pi(z_s), and beta is the branch of C at z*
that is the image of the germ (M,z_s). f=1 and M = A^1 is the normalization of C, so (M,z_s) -> beta has degree
t=1. Identity (1) of gluing s.1 gives the local degree d_s = e + c_s, where c_s counts the C^2-sheets near z_s over beta.
Step 1. Near z_s, every point over a branch beta' != beta lies in X = Y\M, where pi is etale. So the meridian of
  beta' acts trivially on the d_s local sheets: its cycle type is the list of ramification indices, all equal to 1.
  Y is normal, so the local cover is connected, and its monodromy factors through G = pi_1(S^3 \ K_beta).
  So L_1 = link(Y,z_s) = L(g,q) is a d_s-fold cover of S^3 branched along K_beta only. The meridian has type
  (e, 1^{c_s}).
Step 2. Suppose c_s = 0. The preimage of K_beta is then the single circle K_1 = link of M. K_1 is a core of the
  Heegaard torus V_u/Z_g (w9r2 s.1), so L_1\K_1 is an open solid torus. So G contains Z with finite index e.
  If beta is singular, K_beta is fibred with fibre of genus >= 1, so G contains F_{2h} with h >= 1 as a normal subgroup
  (the kernel onto Z). A finite-index cyclic subgroup would make F_{2h} virtually cyclic, which is false
  (docs/zero-correction-cyclic-germs.md l.80). So beta is smooth, G = Z, and the cover is the cyclic e-fold cover
  over the unknot, which is S^3. That contradicts H_1(L_1) = Z_g != 0. Hence c_s >= 1.
Step 3. If beta were smooth, G = Z would be transitive and cyclic, so the meridian would be a d_s-cycle and c_s = 0,
  which contradicts Step 2. So beta is singular. At the edge this confirms w9r2 s.4's forecast: Delta_{z*} >= c_s >= 1
  rules out a multibranch z* by EDGE (a), so z* is a cusp.
Scope. P is local, and it holds with g=1 too, except for the final S^3 contradiction. That step is where the fold
  cusp escapes: g=1 gives L_1 = S^3. P gives Delta_{z*} >= 1, which is compatible with sum Delta = mu-e-1 >= e-1 >= 2.
  So P alone does not exclude F1 u F2.

## 3. What the first gap must decide (not claimed)

The composite phi: C^2 -> C^2/Z_g = (Y,z_s) -> (C^2,z*) is a finite holomorphic germ. It is invariant under
(u,c) -> (eps u, eps^-e c), its critical locus is {u=0} with index e, its degree is g(e+c_s), and its
discriminant is the singular branch beta. So its link is a simply connected S^3 -> S^3 cover over K_beta whose meridian has type (e^g, 1^{g c_s}).
Such germs exist for g=1 and index 3. gen_fold.py gives phi = (w^2 z + 2wz^3/3 + z^5/5, w): J = (w+z^2)^2
(sympy), the discriminant is (8z^5/15, -z^2), a (2,5) cusp, and the fibre over a beta point has type (3,1,1)
(numeric roots, an independent path). So equivariance under a free Z_g (g>=2) is the only local obstruction left.
For g=2 (every F1 member with g=2, e=3) it reads as follows: P and Q are even in (u,c) (Cartan: the action is -I), and
J(P,Q) = u^2 * unit. The next checkpoint is to decide this with weighted-homogeneous normal forms, or to find an explicit even germ.

## 4. Computation (EXACT-COMPUTATION-SCOPED)

closed_form.py uses three paths.
- Path A: the closed form F1 u F2, looping over (g, A, r) only.
- Path B: re-executes w9r2's brute force check_lens_match.py (its own loop order over r, s, |x|, A, g) and reads its list `fin`.
- Path C: a raw brute force of every constraint in s.1, with no ansatz on e or |x|, on the window g<=30, A<=12,
  s<200, |x|<=60.
Results:
- A = B on w9r2's window: 177 = 177, equal sets. Edge: the 3 w10r1 tuples. Non-edge: 174 (157 with |x|=1, 17 with |x|=2).
- A = C on the big window: 3935 = 3935, equal sets. In C every tuple has e = g+|x| and |x| in {1,2}. This behaviourally
  confirms Step 2, since C allows |x| up to 60 > g.
- The identity A(mu-2e) = |x|((r-2)(s-2)-4)+2 holds on all 177 tuples.
Paths B and C are independent of the closed-form algebra: they never impose e = g+|x|.

## 5. Novelty and non-claims

Grep: docs/results-registry.md has no closed form for the t<=1 survivors. w9r2 claimed e = g+|x| only for |x|<=g, and
observed |x|<=2 inside the window only. Step 2 (|x|>g impossible) and the converse (X) are new. P's
virtually-cyclic mechanism is known (Orevkov Lemma 5.2 style, zero-correction-cyclic-germs,
w11r2-row8c-source-bezout-size l.45). Its application at the singular point z_s, with c_s >= 1 and beta singular, is new here.
Non-claims: no class is excluded. The mechanism named in the task, used numerically, provably cannot exclude
the non-edge survivors. hM>=2, t=2 and the inherited conditional inputs are untouched. No review exists.
