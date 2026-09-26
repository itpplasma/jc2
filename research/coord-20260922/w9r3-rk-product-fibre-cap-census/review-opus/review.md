# Review (fresh, independent): w9r3 Theorem K, R_k same-type sector cap census

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE. Theorem K holds at the author's stated hypotheses. The w9r2 Theorem O(c) dependency is reconstructed here at R_k scope (s.2); the inactive-corner transfer (s.3) and the sign question (s.4) are resolved.
- SCOPE: Keller pair, X=A2 -> Y -> A2, Y smooth, D = B u C_2..C_k (k>=2) = pi(missing primes), all of one coprime type (r,s), 2<=r<s, one place each at the same point at infinity, pairwise distinct kappa. B is the only ramified component (HYPOTHESIS: in R_k it comes from the product pi_1 corollary, so the s.6 "non-nodal contacts" extension must supply it separately). Every B-missing prime is a smooth A1 with f_j=1.
- FROZEN INPUTS: base deb9326f (dirty shared tree). proof.md sha256 f7d6b9fa5ee9d133..., check_inactive_cap.py eb6e0fb75fa69995..., run.txt 77c0a210569985ac..., w9r2 proof.md 164c1a898584c9b3....
- DEPENDS-ON (reviewed): T_hM (4.2'),(4.4') framework, CAP rows 4/7d/7e, S1 s.1 (S3=dW_X), Theorem A, and ZvK surjectivity Lemma 1.1 (QC-in-repo). Reconstructed in this review: w9r2 Step 0, Lemmas 1.2-1.3 and Theorem O(c) for same-type distinct-kappa C_i; Lemma I; the N-cap Euler formula; the survivor sphere.
- COMPUTATION: author run.txt 15 PASS. Reviewer oracle (review-opus/oracle.py, run in oracle_run.txt, exit 0, under 10 s) uses a different code path. It gives 2delta=(r-1)(s-1) for generic rational one-place curves of type (2,5),(3,5),(2,7),(3,4) via resultants of divided differences. Its census gets mu from the base identity and E_fill directly, with cones dividing r or s: 19 survivors, all hM=u_C=1, t=0, e_B=A, mu=rs. Its framing lemma gives Q_MM=0 for every A>=3.
- SIGN (author's first gap): the sign does not matter. With +1/A instead of -1/A the census has the same 19 survivors, and the kill uses only Q_MM=0, which holds for both signs.
- CONTROLS: C*xC fails at dW_X=S3 (T1). Danielewski etale and free swap fail at Theorem O(c): ZvK in the target plane, and K_c a Seifert fibre. The RK factory fails because source != A2 (no S3 and no Pi|E|=1). The C3 control has no 4-dim Stein trace. Briancon has no mate and Henon has D empty. Each fails before the survivor sphere.
- FIRST GAP: none found within scope. Residual: (4.4') and (H.3) are reviewed T_hM clauses, so the result is only as strong as them. The w9r2 (3.1) surgery description is used in the form W_X = W_Y minus normal disk bundles of the M_R.
- NOVELTY: registry l.139 lists R_k as reduction only. This closes the same-type distinct-kappa R7 cell at the scope above. JC2 stays OPEN.

## 1. Lemma I (reconstructed)
(a) Step 0: meridians of C_i act trivially because every prime over C_i is unramified (retained ones since F is etale; inactive ones by hypothesis). So rho factors through pi_1(C2\B). Its image H is transitive.
Lemma 1.1 (ZvK, one place of B) makes pi_1(S3_R\K_B) surject. So z=rho(h_B) is central in H, hence semiregular with orbits of length o.
Weighted rescaling x=t^r u, y=t^s v gives v^r - kappa_i u^s + O(1/t) = 0. Leading exponent s/r in lowest terms means the lower Puiseux terms vanish in the limit.
So for large R each K_i is C^1-close to the regular fibre with its own kappa_i. Distinct kappa makes all of them regular fibres in S3_R\K_B, pairwise disjoint.
Then rho(K_i) is conjugate to z. So the deck transformation tau (acting as z) preserves each component of pi^-1(N(K_i)), hence each place over c.
With one place per component, it preserves each component of pi^-1(C_i). tau acts freely on U=Et(pi): at x in U the local orbit is a single sheet and z^k moves every sheet.
So an inactive M (u_C>=1) is tau-stable and lies in U. Its normalization A1 would carry a free Z/o action, which forces o=1 (Theorem O(c) holds).
So rho(K_i)=1 and every lift of K_i has degree 1. The end of M covers K_i with degree f_M (a polynomial A1 -> A1 is totally ramified at infinity), so f_M=1.
(b) By purity and Theorem A, pi is etale along M. Since f_M=1, every branch of C_i is a biholomorphic image of a germ of M, so it is smooth.
(c) N(M) is pi^* of the normal bundle of the immersion, and pi maps N(K~_M) diffeomorphically onto N(K_i) with degree 1. So framing differences are computed in S3_R.
The normal-disk framing of an immersed complex disk is 2delta. Each intersection pair of branches gives 2 positive crossings of D and its push-off D'.
The fibre framing is rs. 2delta = (r-1)(s-1) for a rational one-place type-(r,s) curve: smoothing gives genus delta, and the local Thom conjecture gives g4(T(r,s)) = (r-1)(s-1)/2. The author gives no citation for this; the oracle checks 4 instances.
So lambda_M = h - A m~ and a_M = A = r+s-1. This is the same local model as a B-missing e=1 cap, so the Euler contribution is the same as (H.1).

## 2. N-cap Euler formula (algebra redone)
Filling along lambda with |lambda.h|=a gives -beta/a with beta = +-1, which is local. So E_fill = mu/(rs) - sum e_j/A - u_C/A.
Retained B-lifts are unramified because F is etale, so d = mu - sum e_j counts them. Base identity (row 7c): mu L0/(rs) = sum e_j + 2 - hM - t + sum 1/A_i.
Substituting gives L0 E_fill = 2 - N - t + sum 1/A_i - sum 1/a, as the author states.

## 3. Census (redone by hand; A>=4 so every inactive cap is exceptional; (4.2') gives u_C<=2)
The cases below use (4.2') t + #{caps with a>1} <= 2 and Pi|E|=1. Each checks by hand:
- u_C=2: A+1 = 2hM A^2 + 2A is impossible.
- u_C=1, one exceptional B-cap: 1 = aA(2hM-2) + a is impossible.
- u_C=1, t=1: 2A+1 = A_1(2hM A+1) >= 2(2A+1) is impossible.
- u_C=1, t=0, all B-caps regular: hM=1. The oracle agrees and adds mu=rs, E=-1/A.

## 4. Survivor kill (independent derivation, stronger than the author's)
S3 carries one exceptional fibre, J_M, of order A. Its complement V' is a regularly fibred solid torus.
On dV write h = lambda + eps A m~ and mu' = p lambda + q m~, with lambda.mu' = +-1 and h.mu' = +-1. Then q = +-1 and q - eps A p = +-1. For A>=3 this forces p=0, so mu' = +-m~.
m~ is the handle framing curve (a nearby {x'} x S1 in V = M_R x S1). So the handle framing equals the Seifert framing: Q_MM = 0 for either sign.
J_M is an unknot. Its Seifert disk, pushed into the collar, plus the handle core is an embedded sphere Sigma. It meets M_M once transversally, so [Sigma] != 0 by the Borel-Moore pairing, even in H2(Y).
Y is smooth affine, hence Stein. Lisca-Matic: a Stein surface contains no essential embedded sphere with square >= -1. Contradiction; the c1 value is not needed.
The author's (H.3) Q = [[1-A,-1],[-1,0]] (det -1) is consistent with this.

## 5. Minor remarks (no effect on the verdict)
- "u_C >= k-1" needs D = pi(missing). Only u_C >= 1 is used. u_C = 0 is the closed R1-R3 case.
- Card line 7: the "product not used" statement is correct for the argument itself. But the hypothesis "B the only ramified component" is the R_k product corollary, so the s.6 extension to non-nodal contacts is conditional on that input.
- The (2,3) framing in Part B uses R=400. The numerical checks are corroboration only; the proof is s.1(c).
