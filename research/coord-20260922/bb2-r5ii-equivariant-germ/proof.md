# R5(ii) hM=1, Z_g-equivariant germ route: the local obstruction does not exist for F1; the edge survives only outside quasi-homogeneous germs

- CLAIM. (E) For every g>=2 and p>=2 there IS a finite germ phi:(C^2,0)->(C^2,0), invariant under (u,c)->(eps u, eps^-e c), e=g+1 (the |x|=1 action), with Jac = u^(e-1) exactly, R={u=0} mapping by c -> gamma(c^g), gamma birational onto the singular (p, gp-1) cusp beta, and degree g*d_s with d_s=gp, c_s=g(p-1)-1. So the Theorem F gap "no such germ exists" is FALSE on all of F1; at the smallest family tuple (1,6,5,1,3,5,7,15) it is realised with d_s=12<=mu=15, c_s=5, beta=(2,11). (H) Every germ of the gap satisfies g(d_s - m(e-1)) = 1 - mu(l o phi) (m = mult beta, l generic linear), so c_s <= (m-1)(e-1)-1; family (E) is sharp. (Q) At the edge tuple (1,13,6,2,3,5,15,30) no QUASI-HOMOGENEOUS germ of the gap has d_s <= mu = 30.
- STATUS: E AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED (verify_F1.log). H AUTHOR-PROOF. Q AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED (case split cross-checked by brute force). Mechanism "no germ" REFUTED for |x|=1 as a local statement. Edge: OPEN. No class excluded; no review.
- BASE: dceb9de8 (clean tree). Scripts in this directory; each run < 60 s under timeout.
- CELL: FA/08 / 09 s.3 RED R5(ii) hM=1 (t<=1, D>=2), attack 3 of 09 s.5; gap = bb1-r5ii-nonedge-uniform s.3.
- MECHANISM: weighted Hamiltonian D=Jac(P,.) with a diagonal eigenbasis (connector local-cusp-ramification s.3 style); Riemann-Hurwitz on a generic line section of the upstairs germ; weighted Bezout degree.
- DEPENDS ON: bb1 Theorem F / Lemma P (AP) for the cell data e=g+|x|, beta singular, d_s=e+c_s; for Q also d_s <= mu (local degree at z_s is at most the degree mu of the finite map Y -> C^2 over z*; inherited from gluing s.1 identity (1), not re-proved here).
- CONTROL C*xC: no S^3 knot convention, so the cell data (L) e=g+|x| are absent; E and H are local and hold; Q fails at s.3 line 1 (input e=15,g=13).
- CONTROL Danielewski A^2->Y_(l+1) (review-luna): Y_(l+1) smooth, no z_s, g=1; E needs g>=2 (s.1 line 1); H holds with g=1 and says nothing.
- CONTROL fold cusp W=(z^3+wz,w): g=1, e=2, d_s=3, m=2: H gives 1*(3-2)=1-mu, mu=0 (w is a coordinate): consistent, sharp. It is E's g=1 analogue and fails the cell only at g>=2.
- CONTROL Briancon: no mate, no Y: fails at setup. 3D control (docs/control-normalization.md): germs C^3->C^3, no lens link, H's curve Milnor fibre replaced by a surface: fails at s.2 line 2. RK maps: source not A^2, no (L): fails at Q input.
- FIRST GAP: at the edge, does a non-quasi-homogeneous Z_13-germ (action (eps u, eps^-2 c)) with Jac=u^14*unit, singular beta and 16 <= d_s <= 30 exist? For F1 the local route is dead: exclusion now needs the global per-point Sigma coupling at z* with the realised (p,gp-1) cusp.

## 1. Lemma E: explicit equivariant germs for |x|=1 (AUTHOR-PROOF)

Fix g>=2, p>=2, q=gp-1 (so gcd(p,q)=1, q = -1 mod g). Put w=u+c^q; then du^dc = dw^dc, so Jacobians in (u,c) and (w,c) agree. Set
    P = c w,    Q = sum_{k=0}^{g} binom(g,k) (-1)^k w^(g-k) c^(qk) / (g(kp-1)).
(i) Jacobian. In (w,c): Jac(cw, w^i c^j) = (j-i) w^i c^j, so D=Jac(P,.) is diagonal on monomials. For w^(g-k)c^(qk) the
    eigenvalue is qk-(g-k) = k(q+1)-g = g(kp-1) != 0 (p>=2). Hence Jac(P,Q) = sum binom(g,k)(-1)^k w^(g-k) c^(qk) = (w-c^q)^g = u^g = u^(e-1).
    So the critical locus is exactly {u=0}, of index e=g+1, and J/u^(e-1)=1 is a unit.
(ii) Equivariance. Under u->eps u, c->eps^-1 c (= eps^-e c since eps^g=1): c^q -> eps^-q c^q = eps c^q, so w -> eps w and P -> P;
    w^(g-k)c^(qk) -> eps^(g-k+k) = 1. Both P and Q are invariant. The action is free off 0 (gcd(1,g)=1), quotient 1/g(1,-1) = 1/g(1,-e).
(iii) Restriction. On u=0, w=c^q: P = c^(gp), Q = S c^(gq), S = (1/g) sum_k (-1)^k binom(g,k)/(kp-1). S<0: with
    F(t) = sum_k (-1)^k binom(g,k) t^(kp-1)/(kp-1), F' = t^-2 (1-t^p)^g, and F(1) = -1 + int_0^1 t^-2((1-t^p)^g - 1) dt < -1.
    So c -> gamma(c^g), gamma(t) = (t^p, S t^q) is birational onto the singular branch beta of type (p, gp-1); local residue degree
    of R over beta^nu is g, i.e. t=1 on the quotient.
(iv) Finiteness. c=0 gives Q = -w^g/g, so w=u=0. w=0, c!=0 gives Q = (-1)^g c^(qg)/(g(gp-1)) != 0. Only 0 is a common zero.
(v) Degree. Weights wt(c)=1, wt(u)=wt(w)=q; P, Q weighted homogeneous of weights gp, gq. Weighted Bezout: g*d_s = gp*gq/q = g^2 p,
    so d_s = gp, c_s = d_s - e = g(p-1)-1 >= g-1 >= 1 (Lemma P's c_s>=1 and beta singular both hold).
Consequence for the checkpoint. Tuple (A,g,D,|x|,r,s,e,mu) = (1,6,5,1,3,5,7,15): Z_6, e=7; p=2 gives beta=(2,11) (delta 5),
    d_s=12 <= 15 = mu, c_s=5 <= mu-e-1 = 7. Every F1 tuple (|x|=1, any g) carries the p=2 germ with d_s=2g, which satisfies
    d_s <= mu because F1 has mu >= 2e > 2g (Sigma+NODE_FREE). So no local germ statement can exclude any F1 tuple.

## 2. Lemma H: the line-section Hurwitz identity (AUTHOR-PROOF)

Let phi be any germ of the gap (Z_g-invariant, Jac = u^(e-1)*unit, R -> beta of degree g onto beta^nu, degree g*d_s, d_s=e+c_s).
Let l be a generic linear form on the target and m = mult(beta) = (l.beta)_0. f = l o phi is reduced with an isolated critical
point: phi is etale off R, R meets phi^-1{l=0} only at 0, and {l=0} does not contain beta. So its Milnor fibre Ft is connected,
chi(Ft) = 1 - mu(f). Ft -> Delta = {l=eps} is a branched cover of degree g d_s, branched only over Delta n beta: m points,
transverse for generic eps. Over each: g points of R with index e and g c_s unramified sheets. Riemann-Hurwitz:
    1 - mu(f) = g d_s - m g (e-1),   i.e.   g (d_s - m(e-1)) = 1 - mu(f).                          (H)
Since g>=2 and mu(f)>=0: d_s - m(e-1) <= 0, i.e. c_s <= (m-1)(e-1) - 1, and mu(f) = 1 (mod g).
Family E: m=p, d_s=gp, e-1=g, so d_s-m(e-1)=0 and mu(f)=1 (f = aP+bQ is Morse since P=cw is Morse and ord Q = g >= 2): sharp.
Reading on Y (the 1/g quotient): chi(F_Y) = d_s - m(e-1) <= 0, so the Y-level Milnor fibre is never a disc.

## 3. Proposition Q: the edge tuple has no quasi-homogeneous germ (AUTHOR-PROOF + exact case split)

Edge: g=13, |x|=2, e=15, action (eps u, eps^-2 c), mu=30. Suppose phi is weighted homogeneous for positive weights with R={u=0} an
axis. The only pure-c monomial of a given weight is unique, so P(0,c) = c^k, Q(0,c) = s c^k'; factoring through c^g birationally
onto a singular beta gives k=gp, k'=gq, 2<=p<q, gcd(p,q)=1 (after swapping P,Q). Jac has weight wt P + wt Q - wt u - wt c
= (e-1) wt u, so e wt(u) = (g(p+q)-1) wt(c), and weighted Bezout gives
    d_s = g p q e / (g(p+q)-1) = 195 pq/(13(p+q)-1).
d_s <= 30 iff 13 pq <= 26(p+q) - 2 iff 13(p-2)(q-2) <= 50.
  - p=2: d_s integer needs 13q+25 | 750 (since 390q = 30(13q+25) - 750). Divisors >= 64 of 750: 75,125,150,250,375,750;
    13q = 50,100,125,225,350,725: none divisible by 13. Impossible.
  - p=3, q in {4,5}: q=5 gives 2925/103, not integer. q=4: d_s=26, wt(u)=6, wt(c)=1. Every weight-39 monomial of P is u^a c^(39-6a),
    c-exponent >= 3; every weight-52 monomial of Q has c-exponent >= 4. Every term of P_u Q_c - P_c Q_u is divisible by c^6,
    so Jac != kappa u^14. Impossible.
  - p>=3, q>=5 with (p,q) != (3,5): (p-2)(q-2) >= 4 > 50/13. Impossible.
Hence every quasi-homogeneous germ of the gap at g=13, |x|=2 has d_s >= 31 > mu. (scan2.log: the smallest candidates passing the
pure-power monomial test are (p,q)=(3,19), d_s=39; they need gp odd, q=(gp-1)/2.) Brute force over p<200, q<2000 lists only
(3,4,26) with d_s<=30, matching the split. Note (H) at the edge reads 13(d_s-14m) = 1-mu(f), which allows d_s <= 30 for m>=3
or d_s <= 28 for m=2, so H alone does not decide the edge.

## 4. Computation (EXACT-COMPUTATION-SCOPED)

- verify_F1.py (verify_F1.log): exact sympy for (g,p) in {(2,2),(3,2),(4,2),(6,2),(6,3)}: Jac = u^g (kappa=1), both
  invariant (monomial exponents a=b mod g), restriction (c^(gp), S c^(gq)) with S != 0 (e.g. g=6,p=2: S=-512/693), finiteness on
  both slices. Independent degree path, no weights: eliminate u from P=a (linear in u), count distinct roots in c of the
  numerator of Q-b for random rational (a,b): 8, 18, 32, 72, 108 = g^2 p in all five cases, equal to the weighted-Bezout value.
- search_edge.py: exact search finds the g=2 germ (P=c^4+cu, the p=2 case of E up to scaling of Q); numsolve.py: numerical
  least squares reaches residual < 1e-30 for g=2 and g=6 (consistent with E); its g=13 (3,4) run timed out, superseded by
  the exact c^6 | Jac argument in s.3.
- scan.py/scan2.py: integer and pure-power filters (s.3). rank_F2.py/verify_F2.py (|x|=2 exploration): for P = c(u^2+Buc^q+Ac^2q),
  q=(gp-1)/2, u^(e-1) lies in the image of D on weight gq only on a curve in (A,B) (g=3: 54A^2-36AB^2+5B^4=0; g=5: a cubic),
  rank_F2.log. Whether those algebraic points give finite germs was NOT checked; not needed for Q (they have d_s=gp>=39>30).

## 5. Consequences, novelty, non-claims

- The Theorem F gap as posed cannot close F1 (|x|=1) at all: E realises the local germ with d_s = 2g inside every F1 budget.
  Any exclusion of F1, including (1,6,5,1,3,5,7,15), must couple the germ to global data (Sigma per point at z*, the other
  mu - d_s preimages of z*, branch data of C away from z*), not to local germ existence.
- The edge (1,13,6,2,3,5,15,30) survives only through non-quasi-homogeneous Z_13-germs with 16 <= d_s <= 30. H bounds
  c_s <= 14(m-1)-1 there. A Newton-polygon reduction to the initial weighted part (as in connector s.3) is the next step:
  if the initial part of every such germ is itself a finite quasi-homogeneous germ of the gap, Q closes the edge. This
  initial-part claim is NOT proved (degenerate initial parts, cf. the Q - A(P) step in connector s.2) and is the first gap.
- Grep of docs/results-registry.md: no equivariant-germ entry; the connector theorem C assumes local residue degree one and
  smooth source, and explicitly excludes cyclic quotient points (its s.5 "Singular-source boundary"). E, H and Q are new here
  as far as the registry shows; H is an elementary Riemann-Hurwitz count and not claimed as mathematically novel.
- Non-claims: no cell closed, no counterexample, nothing about hM>=2, t=2, row 8c. No independent review exists.
