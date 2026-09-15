# Fixed-global-defect source rigidity and a complete R9-control-fibre exclusion

Status: AUTHOR PROOF, unreviewed. Universal positive-contact exclusion is OPEN.
Dependency: equations and self-contained proofs in 001-source-defect-obstruction.md.
No unreviewed external result is used as a proof input below; the control is
reconstructed from its explicitly displayed polynomials.

## 1. Finite-jet and complete-pair uniqueness

Use 001's notation: alpha=mD, beta=nD, S=(m+n)D, M=mnD,
C=beta*h'*k-alpha*h*k' in K^*, B=k^m-Lambda*h^n squarefree of degree d.

**Theorem 6.** Two complete Laurent/formal pairs with the SAME contact h,k,
the SAME global scalar Lambda, the SAME complete binomial defect Delta,
and the SAME complete Jacobian are identical. More generally, equality
of source and defect coefficients through relative index N forces equality
of both pairs through index N.

Proof. The contact rows agree. Suppose all earlier rows agree. Their
nonlinear R_j,T_j in 001 agree, so their row difference satisfies

    U'+(S-j)V=0,        B'U+M B V=0.                   (18)

Modulo B the second equation gives U=0 because B' is a unit there.
Write U=B W. Then V=-B'W/M, and the first equation becomes

    B W'+(1-gamma)B'W=0, gamma=(S-j)/M<1.              (19)

For nonzero polynomial W of degree ell, the left side has degree
ell+d-1 and leading coefficient

    lc(B)*lc(W)*(ell+(1-gamma)d),                      (20)

which is nonzero: ell>=0 and 1-gamma>0. Therefore W=0 and U=V=0.
Equation (9) of 001 gives equality of the new pair row. Induction proves
both statements. No division by S-j is used, so the source resonance is
included automatically. QED.

The positivity in (20) concerns the rational number ell+(1-gamma)d,
which embeds nontrivially into any characteristic-zero coefficient field;
no ordering of complex coefficients is being assumed.

## 2. A universal angular degree gap for changes of source at fixed Delta

**Theorem 7 (fixed-defect low-degree source rigidity).** Suppose two pairs
have the same contact and the same complete Delta. Suppose their complete
Jacobians first differ at a positive relative radial index j, with

    sigma_j^(2)-sigma_j^(1)=C*q(z)!=0.

Then necessarily

    deg q >= d-1 = (mn-m-n)E.                         (21)

In particular a first nonzero source discrepancy of smaller angular degree
CANNOT be repaired by any coupled lower-row changes that keep the same
complete global Delta and the same contact. This statement covers arbitrary
polynomial angular coefficients and hence, a fortiori, globally marked
finite Laurent completions.

Proof. All earlier source and defect rows agree, so Theorem 6 makes all
earlier pair rows identical. The new difference satisfies

    U'+(S-j)V=q,        B'U+M B V=0.

The second equation again forces U=B W and V=-B'W/M. Consequently

    q=B W'+(1-gamma)B'W.                              (22)

For nonzero W, (20) proves deg q=deg W+d-1. Since q!=0, W cannot be zero.
This proves (21). Conversely every polynomial W in (22) supplies the
corresponding row difference by (9). Thus the lower bound is an exact
image statement, not just a generic degree estimate. QED.

This theorem is NOT an assertion that arbitrary repairs must keep Delta.
A repair of the global H9 system is free to choose a different admissible
Delta unless that value has independently been fixed by the full marks.

## 3. Full fixed-Delta exclusion for the R9-02 descended control

Let b be EITHER root of 54b^2-36b+5=0; put

    c=4/3, a=2/9+4b/3, e=4b/9-4/81,
    h=z^9+z^5+bz,
    k=z^12+c*z^8+a*z^4+e.

Direct expansion modulo the displayed quadratic gives

    4h'k-3hk'=4be=C!=0,
    deg(k^3-h^4)=16.                                  (23)

The source coefficient does not vanish at either root: the quadratic is
coprime to b*e. For the original polynomial source put q0=x*y^4-1 and

    P0=x^3*q0^9+x^2*y*q0^5+b*x*y^2*q0,
    Q0=x^4*q0^12+c*x^3*y*q0^8+a*x^2*y^2*q0^4+e*x*y^3.

Its COMPLETE Jacobian, by differentiation, is

    J(P0,Q0)=-be*x*y^4.                               (24)

One short independent verification substitutes x=(q0+1)/y^4 and computes
J_(x,y)=y^4 J_(q0,y); direct expansion gives -be*(q0+1).

Under the exact map

    x=1+t^16+z*t^11,        y=t^(-4),                 (25)

the determinant is -4t^6. Thus the entire transformed source is

    C*(t^6+z*t+t^(-10)),                              (26)

with leading contact F0=h*t^3+lower, G0=k*t^4+lower.
Define the fixed polynomial Delta0=Q0^3-P0^4, and transport THIS exact
polynomial through (25), not just its leading contact row.

**Corollary 8.** There exists NO pair F,G in K[z]((t^(-1))) with this
same contact h,k, with

    G^3-F^4=Phi(Delta0),       J(F,G)=C*t^6.            (27)

In particular there is no globally marked polynomial completion preserving
Delta0. This excludes ALL coupled corrections in that fixed-defect fibre,
not merely the additive f(y),g(y) corrections previously tested.

Proof. Compare a putative pair with Phi(P0),Phi(Q0). Their source and
complete defect agree at every relative radial index below 5. The first
source discrepancy, by (26), is -C*z at index 5. Its angular degree is 1,
while (23) and Theorem 7 require degree at least 15. Contradiction. No
analysis of later corrections can change a failed first row. Both b roots
were retained in (23)--(26). QED.

This is a new restriction on a fixed global Delta fibre. It is NOT universal
H9: a hypothetical actual solution may carry a different Delta, and no
argument here identifies every such Delta with Delta0.

## 4. The next uniform producer, stated without hiding its difficulty

Theorems 6--7 suggest the following precise sufficient producer:
for every globally marked contact candidate Delta, construct a complete
reference pair with that SAME Delta and contact, whose Jacobian has its
first discrepancy from the required monomial source in angular degree
strictly less than (mn-m-n)E. Theorem 7 would then exclude the candidate.

A merely local reference contact is insufficient: its full binomial defect
need not equal the actual global Delta. A reference pair with a generic
source defect is likewise insufficient: its first discrepancy could have
degree >=(mn-m-n)E and lie in (22). No such universal reference-pair producer
has been proved in this delivery.

An alternative is to prove directly that the exact marked defect-only
reconstruction of 003 fails for every admissible Delta. That is an exact
remaining H9 consequence, not a new weaker terminal goal.
