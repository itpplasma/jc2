# R8-5: the exact binomial-defect jet of every source contact

**Hypotheses/status.** Work over an algebraically closed field k of characteristic zero. Let H(z,T), K(z,T) be polynomials homogeneous for weights (-a,b), with a,b,D,E,W positive integers, gcd(a,b)=1, D=bW-aE>0, coprime 1<m<n, and weights mD,nD. Normalize their unique highest-z monomials to z^(mE)T^(mW), z^(nE)T^(nW). Assume the COMPLETE identity J_zT(H,K)=C T^p, C!=0, p>=0. No restriction b>a is imposed. All results below are **AUTHOR PROOF, unreviewed**, about the contact map, not a universal H9 completion exclusion.

## Packet and provenance

TERMINAL CLAIM: universal marked H9 completion exclusion.
ESTABLISHED: V1--V2 in r8-h9-valuative-contact-gpt-6-astra-pro-20260916.md, with their full-source and all-normal hypotheses. The branch's algebraic-base theorem excludes one-variable-base factorizations, not genuinely two-variable algebraic inverses.
FIRST GAP: determine the finite-divisor ramification carried by an algebraic inverse of a contact map, and then relate it to the actual marked pair.
FALSIFIER: a contact with a different first binomial-defect coefficient or escape valuation; an omitted zero or unit-normal stratum.
FORBIDDEN: contact initial forms = the whole pair; constant endpoint = rational inverse; a finite calculation = a uniform proof.
CHECK: check_r8_h9_contact_discriminant_gpt_6_astra_pro.py, predictions recorded before execution; no Groebner basis.

Continuation of 43036696df09e5eb7e9cb23ee4491e3d1b332127. Current main is 4a7add6104d021c2f2f3b0e903f66d15096b56c9, already an ancestor of this worker. AGENTS, PLAN's H9/H10 lines, packets/preamble, current worker refs, main handoffs and the branch's algebraic-base handoff were read. The R7 H9/bridge referee scopes remain unchanged; the subcritical and slope<=1 gaps are retained. No shared dashboard or other worker file is edited.

## 1. The first binomial defect is forced, including its coefficient

Put

    Z=(p+1)E-W,       c=mn-m-n,       Delta=K^m-H^n.

V1 gives Z>jE>=E>0 for at least one positive constant-z row exponent j. In particular p>=1. It also gives bZ=D((m+n)E-1). These already-proved facts are cited, not replaced by an assumption about generic roots.

**Theorem D1.** The unique highest-z monomial of Delta is EXACTLY

    (C/Z) z^(cE+1) T^(cW+p+1).                         (1)

All other nonzero monomials have strictly smaller z and T exponents. This holds for every contact satisfying the hypotheses, regardless of missing interior coefficients or which component has z-order zero.

**Proof.** The complete source implies that H,K are algebraically independent, so Delta!=0. Delta is homogeneous of weight mnD. Its z-degree L is less than mnE because the normalized top terms cancel. Write its highest monomial as A z^L T^J, A!=0. Homogeneity gives bJ-aL=mnD, hence

    EJ-WL = D(mnE-L)/b > 0.                            (2)

Therefore the top monomial in J(H,Delta) cannot cancel: its coefficient is mA(EJ-WL), and its exponents are (mE+L-1,mW+J-1). The full identity

    J(H,Delta)=m K^(m-1) J(H,K)=mC K^(m-1)T^p

has top exponents (nE(m-1),nW(m-1)+p), with coefficient mC. Comparing gives

    L=cE+1,       J=cW+p+1,       EJ-WL=Z,       A=C/Z.

The remaining terms have smaller z exponent and, since a,b>0 and the weight is fixed, smaller T exponent too. No row was truncated: the leading comparison uses a nonzero determinant proved in (2). QED.

## 2. Primitive escape valuation and exact transverse jet

Set g=gcd(E,W), A0=E/g, B0=W/g. Choose integers r,s with A0*s-B0*r=1 and put

    z=q^s tau^(-B0),       T=q^(-r) tau^(A0).           (3)

This is an invertible monomial map of rational fields. Its determinant, by direct differentiation, is q^(s-r-1) tau^(A0-B0-1).

**Proposition D2.** In k[q,q^-1][tau], the pulled-back H and K have constant terms q^(gm),q^(gn), and

    Delta = (C/Z) q^(g*c+s-(p+1)r) tau^(Z/g)
            + terms of STRICTLY higher tau order.      (4)

In particular the primitive valuation v(z)=-W/g,v(T)=E/g restricts to the binomial prime Y^m-X^n in k[X,Y]=k[H,K], with ramification index Z/g>1 and residue degree g.

**Proof.** A monomial z^k T^l of H satisfies bl-ak=mD, so its tau exponent is

    (-W*k+E*l)/g = D(mE-k)/(bg)>=0.

Only the highest monomial has exponent zero. The analogous statement holds for K. Applying Theorem D1 to Delta yields order Z/g and coefficient (4); all lower z terms give strictly larger tau order. Its residue field is k(q), whereas the image residue field is k(q^(gm),q^(gn))=k(q^g), since gcd(m,n)=1. Thus the residue degree is g. The kernel of k[X,Y] -> k[q] is (Y^m-X^n); its localization is a DVR with uniformizer Y^m-X^n. Formula (4) gives the claimed ramification index. It exceeds one because Z>E>=g. QED.

This proof identifies one ramification divisor. A later checkpoint must prove whether it is the only one; no claim of branch-locus completeness is made here.

The first binomial defect and the source two-form also match directly:

    J_q,tau(H,K)=C q^(s-(p+1)r-1) tau^(Z/g-1).

Thus the ramification number is not an extrapolated pattern of low-degree contact tables.

## 3. Calibrations and controls

The contact (m,n,E,W,p)=(3,10,2,1,2), which occurs in the literal d=4 source chart rho=4,h=1, has first defect vertex (35,20) and escape index 5. This is not a new d=4 collapse proof. The H5 original chart has p_atlas=0, so contacts occur only after a transported source acquires its own positive p. D1 uses that transported p, never p_atlas by substitution. H5's reviewed exclusion remains unchanged.

The checker reconstructs full contacts and Delta from definitions. It checks both quadratic roots of 54B^2-36B+5, both minimum-z orientations, depressed and non-depressed unit normals, a>b, and the nonprimitive (E,W,p)=(2,2,3) contact with index 3 and residue degree 2. The coefficient C/Z is never specialized to a generic nonzero face parameter. Every allowed interior zero remains permitted by the proof.

Execution: 157 exact audits PASS in 0.423 seconds. All predictions held. Separate replays passed the 1393-check earlier suite in 5.694 s and the 584-check valuative/cyclic suite in 3.502 s. These re-run the completion, finite-row, (32,48), extreme-row, automorphism, composition and Abhyankar fixtures. None is assigned an unproved whole contact representation. In particular nonzero-source and common-power hypotheses, not a perfect-power assertion from H alone, drive D1.

## First gap

Theorem D1 and Proposition D2 are complete at the stated contact-map scope. The full R8-5 target remains open: a contact initial form does not force a whole rational factorization or rule out a genuinely two-variable algebraic inverse with ramification (4). Endpoint-window constancy and a constant polar coefficient do not remove this ramification. Independent controller review and the repository-wide integration gate remain pending.
