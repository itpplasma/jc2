# Fresh review: bm1-r6a-c0-trefoil-deck (id-12 c=0/s=0 residues non-birational; Lemma T)

    VERDICT    INDEPENDENT-PASS-WITH-SCOPE (claims (1), (2), (3) at the c=0/s=0 cone; uniform class scoped)
    INPUTS     base cd38ce69; untracked dir, sha256 prefixes: proof.md c2d54766c855852e,
               c0_nonbirational.sage 0fbe7dd678fe0519, .log 3f70fde9cd746e1c, oracle2.sage 72cdcc6eeaf92085,
               .log 1076e5610a7203d3, census.g 420ee3aaf3f98222, census.log 52fa7c4c75cd2317
    ORACLES    oracle_rev.py/.log (sympy + GF(10007), no Sage/Singular); census_rev.py/.log (pure python,
               presentation <X,Y|X^2=Y^3>, Burnside-centralizer class count)
    SCOPE      Retires (1,0,6), the whole c=0 residue {m=0,k=6s^3} and the s=0 residue {s=0,k=0} of id-12
               from R6(a') (not members: bb6 s.1 requires birational). Image sets excluded at all mu>=2.
    NOT        No birational member of E, no other residue/id, no I>=3; uniform class needs E_w>=0 at every
               multibranch point (reviewed [TA] scope: transverse nodes) plus a proved local-generation step.

## 1. Non-birational locus (claim 1): reconstructed by hand, replayed on a second engine
Lueroth: C(p,q)=C(h), and h may be taken polynomial (t=oo is totally ramified over C(p)). Its degree
divides deg p=4 and deg q=6, so deg h in {1,2}; deg h=2 means p,q in C[(t-a)^2]. Own derivation: the
u^3 coefficient of p(a+u) is 4a (the family has p_3=0), so a=0 and p,q must be even. The odd
coefficients are 4sm, k/3+4sm-2s^3, mk. Their radical is (sm, k-6s^3), with components {m=0,k=6s^3}
and {s=0,k=0}. Both lie on id-12 (k=6s^3+6sm). This is the author's ideal (mk,sm,6s^3-k) up to radical
(mk=m*6s^3 mod sm). sympy lex Groebner basis: [k-6s^3, ms] (oracle_rev.log (A)).
Behavioural oracle (different code path from oracle2's gcd count): Res_t(p-x0,6q-y) in GF(10007)[y]
at random x0. It is squarefree at 8/8 random points of C^3 and 8/8 generic id-12 points. It is the
exact square of a squarefree quadratic at 8/8 c=0, 8/8 s=0 points and at the origin.
Hand identities: (1,0,6): p+1=(t^2-1)^2, q-3p-1=(t^2-1)^3; (0,1,0): p+1=(t^2+1)^2, q+3p+1=(t^2+1)^3.
Scaling (ls,l^2m,l^3k) with p->l^4p makes each residue one orbit; the origin gives (t^4,t^6). So every
point has image an affine cuspidal cubic, doubly covered. This agrees with bl3's B_3 at (1,0,6).
Applicability: bb6 s.1 defines the cell as BIRATIONAL (4,6) curves ("Let (p,q) be birational"), so
these parameters are not members. Their image set is a (2,3)-curve, which falls in a different cell.

## 2. Lemma T (claim 3): reconstructed, valid
T.1. Keller implies etale, so F^{-1}(W)->W is etale (base change) and quasi-finite. It is therefore
finite etale over W\S for a finite S. Euler additivity with chi(C^2)=1 gives
1 = mu(1-chi W) + (mu-m_W)(chi W-|S|) + sum_S(mu-m_w). With chi W = 1-sum(r_w-1), this becomes
mu-1 = m_W + sum_S(m_w - r_w m_W). This matches the author's identity; I re-derived it independently.
At unibranch w, E_w>=0 because each X-point over w persists over nearby points of W (etale local iso).
At multibranch w this gives only m_w>=m_W, so [TA] is genuinely needed there, as the author states.
T.2. An X-point z over p gives U ~= F(U) containing a small ball B. Then U\F^{-1}(W) is a section of the
covering over B\W, hence a component of degree 1, i.e. a fixed point of the local monodromy. A
transitive group on mu>=2 points has none. Unibranchness is not used here.
T.3. mu-1 >= m_W + (mu-m_W) = mu, a contradiction (if p is not in S, then m_W=mu and it still fails).
Unibranchness is needed exactly here: at r_p>=2, E_p=mu-r_p m_W, and the bound (r_p-1)m_W>=1 is consistent.
Cone step. B_e={|X|^3+|Y|^2<e} is phi_l-invariant for l<=1. Conjugating g by the path phi_t(b) moves
g into B_e\W, so pi_1(B_e\W) surjects onto pi_1(C^2\W). Weighted balls form a neighbourhood basis at the
cusp, so T.2 applies with any small F(U). Checked. The corollary is self-contained at c=0: the cubic is
unibranch everywhere, so no [TA] is used, and no ZvK, deck or ledger input. It agrees with Theorem 0
(conical, all mu; registry l.101 IPWS) and with the Thm L mechanism ("cusp fibre empty + (B_W)",
registry l.374 IPWS). As the author says, it is not a new mechanism.

## 3. Controls (checked against the reconstructed proof)
C*xC, e.g. (u,v)->(u^2,v): here W={x=0}, the local group is transitive and the fibre over W is empty.
The general identity reads mu-chi(X) = m_W+sum E_w, i.e. 2 = 2+0: no contradiction. So the proof fails
exactly at chi(X)=1 (the plane source). Fold (z^3+wz,w): not etale at the cusp fibre, so it fails at
T.2's local isomorphism, and it realises the same B_3 action. Danielewski: the target is not A^2, so
there is no rho. Briancon: no mate. 3D: T.2 is dimension-free, but T.1's point-strata sign argument is
plane-specific (jump loci of a surface W need not be points). No control passes all three steps.

## 4. Computations
c0_nonbirational.log is consistent with my Groebner basis and with the hand identities. oracle2.log
is consistent with my GF(p) square test.
census: my class counts from the other presentation are [1,1,2,3,2,8] for n=1..6, matching census.log.
Indices 7-9 (7,10,18) were not replicated. The census is non-decisive: "0 fixed-point classes" is
automatic, because <x0,x1> is the whole group, and the premise is vacuous anyway.

## 5. Scope notes and minor defects (none blocking)
- s.2 attributes (B_W) to Thm L s.1. Thm L states it for its two-component W; the one-component form
  used here is re-derived above, so the dependency closes.
- The uniform class (s.5) is correct as an implication, given two conditions: rho(local)=rho(global),
  and E_w>=0 at every multibranch point of C. The reviewed [TA] use (Thm L) is at transverse nodes;
  tacnodes and higher-contact points need that scope checked. Reading local generation "from the braid
  prefix" is a method, not a proof; each application needs its own certificate.
- Theorem 0's own file header still says AUTHOR-PROOF; the registry (l.101) records IPWS.
- The corollary applies only when the cubic is the WHOLE nonproper set (W irreducible). Being a
  component of a reducible W is not covered.
