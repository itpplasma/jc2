# Fresh review: Theorem L and Lemma D (R7 III* stratum (L), all mu)

| Card | |
|---|---|
| VERDICT | **INDEPENDENT-PASS-WITH-SCOPE.** Lemma D and Theorem L hold as stated, at every mu. |
| SCOPE | Every Keller map C^2->C^2 whose ramified non-proper components are exactly an affine image of C u D_a, with C={y^2=x^3}, D_a={y^2=(x-a)(x+a/2)^2} and a!=0. Any mu>=2, any excess, any position of the jump points. Extra *unramified* non-proper components are also allowed (s.2 repair). |
| NOT COVERED | Nodal III* (C nodal), stratum (V), other shared ends, three or more ramified components. |
| INPUTS | base dd735ccc; proof.md 3b7c09cbeeb6, PL.g 8768e49389e4, bm_quot.py f573963f858e, lemmaD.g 32a50c431445, lemmaD_bb6.g 482e3d312cc6. |
| DEPENDS | Theorem A (IPWS: registry l.201, genus-drop-attack + review-theoremA-sonnet); [S6] (IPWS); classical ZvK. There are no unreviewed dependencies. The (L) normal form is the scaling orbit, checked directly. |
| ORACLE | review-opus/oracle/: an **upstairs** 4-strand ZvK of C u D, with a new base point and a rotated ordering. It uses no deck quotient and no RS, and has its own Hurwitz code. Its profile equals P_L to index 7 under both conventions. Lemma D appears structurally in its local pairs (s.3). Finite replay to mu<=8: [115,9,37,0], so no violation. |
| NEG CONTROL | With the x=2 tangency relation dropped, 42 of 252 D-node-disjoint classes (mu<=6) have a fixed point of the cusp group. The decisive relation is essential. |
| FIRST GAP | None in the decisive chain. There are two minor presentation defects (s.5). Neither changes the conclusion. |
| CONSUMERS | FA/15 R7(i) "(L) mu>=9" may be marked excluded at all mu within SCOPE. The R4 f=2 (L)-orbit D' consumer holds within the same scope. |

## 1. Lemma D (validity)
Put F0 = Fix(a0) n Fix(a1) and T_i = supp b_i, with T0 n T1 = empty. Suppose q is in F0 n T0.
Then b1 q = q. Evaluate R_T at q, in either action convention: the conjugators in <a0,a1> fix q, so b0 q = q, which is a contradiction.
The case F0 n T1 is symmetric, and needs no appeal to the tau-symmetry. So F0 is fixed by a0, a1, b0 and b1.
These generate pi_L: the RS Schreier generators for the transversal {1,e} are f, efe, g, ege and e^2=1.
Transitivity with mu>=2 then gives F0 = empty. The argument is correct. It also holds for any R_T of the form u^-1 b0 u = v^-1 b1 v with u, v in <a0,a1> (author's remark).

## 2. The budget step (reconstructed independently)
I integrated #F^{-1} against chi over the target, using chi(source)=1. For any non-proper set W this gives
  mu - 1 = sum_K m_K chi(K^nu) + sum_w E_w,   E_w = m_w - sum_{branches b at w} m_{K(b)}.
With W = C u D this is the author's (B_W): chi(C^nu)=chi(D^nu)=1, chi(D)=0, chi(W)=-1. I checked this line by line.
- E_w >= 0 at every point w, not only at nodes. Take z in Z over w. By Theorem A (A3), Z near z is a single germ over one branch b0. The Xbar-points near z over every other branch are therefore in X, of degree 1. So z contributes at most d_z to sum_b m_b, and 0 when z is in X.
- E_w >= 0 at a unibranch point: an etale X-point gives a sheet over every nearby point.
- Repair for the statement "ramified part exactly": s.1 of proof.md takes W = C u D exactly. Suppose there are extra unramified non-proper components K'. Every K is pi(Z_i) with Z_i = A^1 (A3), and pi is finite, so K^nu = A^1 and chi(K^nu)=1. Every term is then still >= 0. Also, rho is unchanged by [S6], and (*) at n_D and the fixed-sheet argument at p are unchanged, because K'-meridians act trivially.
- Consequence: mu - 1 >= m_p for every point p. So F^{-1}(p) = empty is already a contradiction; m_D >= 1 is not needed.
- (*) at the D-node follows from (A3). An Xbar-orbit over n_D is either an X-point (a trivial orbit), or it lies on one Z-germ over one branch. In the second case the other branch's meridian acts trivially on the orbit. So supp b0 n supp b1 = empty.
- An X-point over p gives, via the etale local isomorphism onto a ball, a sheet fixed by the local cusp group. This is correct.

## 3. Applicability: the presentation facts that are actually used
Only three facts are used: (i) the cusp group is a simultaneous conjugate of <a0,a1>; (ii) the D-node pair is a simultaneous conjugate of (b0,b1) or (b1,b0); (iii) R_T, with conjugators in <a0,a1>.
- (i) and (ii) do not depend on the prefix. In the quotient, a local pair at c is (h x h^-1, h e h^-1) for a single h.
  - At the cusp, its upstairs lift is <hfh^-1, hefeh^-1>, the conjugate of <a0,a1> or of <a1,a0>.
  - At the tacnode, the relation (ge)^2=(eg)^2 with e^2=1 is exactly [g, ege]=1. So the pair is h(b0,b1)h^-1. For h odd this is tau(k)(b1,b0)tau(k)^-1.
- (iii) is the only prefix-dependent fact. In bm_quot.log the c=2 prefix is sigma2 alone. So the strand Gg is never conjugated, and the relation is [g, f^{+-1} e f^{-+1}] = 1. Under RS either sign gives the good form.
- My upstairs oracle (oracle/up.g) is a genuinely different route. Its fibre generators are f1=D-, f2=C-, f3=C+, f4=D+, and its own prefixes give:
  - cusp pair = f1(f2,f3)f1^-1;
  - D-node pair = (f1, f3 f4 f3^-1);
  - tangency f1 f2 f4 f2^-1 f1^-1 = f1, that is, f1 = f2 f4 f2^-1.
  - So B0 = u B1 u^-1 with u = f2 f3^-1 in <f2,f3>. This is Lemma D's relation, derived with no deck quotient; the mirror convention cv=2 gives the same form. Lemma D then applies verbatim, because f1..f4 generate.
- The braids have the expected prefix, core, prefix^-1 shape: cusp sigma^3, node sigma^2, branch sigma, and a double sigma^2 at x=-2/3. A step-size guard (move < 0.3 x separation) holds on every path.

## 4. Controls
- C* x C: chi(source)=0 turns the identity into mu = ..., which allows m_p = mu. (A3) also fails. So the proof fails at the budget line and at (*), as it must.
- RK: Theorem A fails (registry l.217). Same failure point.
- Fold cusp: not etale, so the proof fails at "an X-point gives a fixed sheet". Briancon: no mate, no rho.
- 3D control: there is no plane pi_1 and no chi(C^2)-over-curves identity, so the proof fails at s.2 and at [TA].
- The 33 K1-survivors (mu<=13) all have m_p = mu, so they fail at "mu-1 >= m_p". This is consistent with s.2.
- Negative control (mine): without the x=2 relation, Lemma D fails (42 classes). The decisive plane input is the tangency relation at the fixed-line point (2,0), together with (A3).

## 5. Minor defects (non-blocking)
- (a) proof.md s.1 derives (B_W) for W = C u D exactly, while the claim allows any Y and says "ramified part". The repair in s.2 above (chi(K^nu)=1 for every non-proper K) closes this. It should be stated in the promoted text.
- (b) Two statements are superfluous: "m_D >= supp b0 >= 2" in s.4, and the tau-symmetry step in s.3. They are harmless.
- (c) The s.5 profile matches (conv7, plcheck) are corroboration, not an isomorphism proof. The decisive facts (i)-(iii) are established here without them.
- No novelty conflict: the registry greps for "deck", "y->-y", "cusp fibre" and "(L)" find no prior all-mu claim. bb7 and VL8 were ECS at mu<=10.

## 6. Reproduction
cd review-opus/oracle; python3 up_bm.py (braids, <10 s); gap -q up_prof.g (profiles); gap -q run8.g (Lemma D replay plus negative control). Each run finishes in under 120 s.
