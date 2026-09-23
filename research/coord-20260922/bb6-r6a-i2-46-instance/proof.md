# R6(a') I=2: the special (4,6) two-cusp stratum has pi_1=Z off an explicit hypersurface

    CLAIM      Every birational special (4,6) polynomial curve with two finite multiplicity-two
               branches is, after normalisation, C_(s,m,k), (s,m,k) in C^3 (s.1). For (s,m,k)
               outside the zero set E of 13 explicit polynomials (s.2), pi_1(A^2\C)=Z; hence C is
               not the complete nonproper divisor of any plane Keller map with mu>1, at EVERY mu
               and every missing-prime profile. The mu=9, e=4, c=2, J=2, L=0 survivor is decided
               (excluded) for all such C off E, and for the FA/13 calibration curve (which lies in E).
    STATUS     EXACT-COMPUTATION-SCOPED on U (LC and consumer IPWS, reused); author only
    BASE       beb26c00 (clean tree; writes only this directory)
    CELL       FA/08 R6(a') = FA/13 s.3 R6(a'): I>=2 special infinity, smallest I=2 (4,6) mu=9
    MECHANISM  Lemma LC (bb5-r6c) on the x-discriminant of the stratum + Sage/sirocco ZvK, then
               UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (IPWS). Not the SP1/SP3 producer.
    DEPENDS    Lemma LC (R/bb5-r6c-class-statement s.1, review-opus IPWS); abelian consumer (IPWS)
    CONTROLS   s.4; every control fails at the consumer or at the plane-curve input, none at LC
    FIRST GAP  members in E: (2,5)/(2,7) cusps, tacnodes, node at infinity, artefacts (s.5)

## 0. Why this bypasses the producer

The route asked for SP1/SP3 at I=2 (extend the I=1 producer) or a Stein trace with special
corner data. Both consume the source ledger, and the ledger survivor (FA/13 s.3; R/autonomous-
20260923/r6-i2-sp-producer-low) shows the scalar count cannot force c=1. Instead we test the
cheapest global falsifier: the finite etale cover F:X\F^-1(C) -> A^2\C of degree mu. If
pi_1(A^2\C)=Z the reviewed abelian consumer gives mu=1 directly, with no reference to e, c,
J, L, the end or the cap. This is a curve-level exclusion, stronger than the instance.

## 1. The stratum is a three-parameter family (exact)

Let (p,q) be birational, deg (4,6), special infinity 2p_4q_5=3p_3q_6 (FA special-(4,6) proof
s.1, eq. (1)), with I=2 realised by two multiplicity-two branches at parameters t1!=t2 (the
ledger excludes their sharing a point, and a mult-2 branch meeting another branch, at c=2).
Translate t so p_3=0; then (1) is q_5=0. Target affine maps make p, q monic, remove q_4 by
q -> q - q_4 p, and set p(0)=q(0)=0. A multiplicity-two branch at t_i forces p'(t_i)=q'(t_i)=0.
Writing s=t1+t2, m=t1 t2, the third root of p' is -s and q_4=q_5=0 fixes the cofactor:

    p' = 4(t^2-st+m)(t+s),   q' = (t^2-st+m)(6t^3+6s t^2+(6s^2-6m)t+k),
    p  = t^4+(2m-2s^2)t^2+4smt,
    q  = t^6+(4sm-2s^3+k/3)t^3+(3s^2m-3m^2-sk/2)t^2+mkt.

(`family.sage` asserts p_3=q_4=q_5=0.) Every member of the cell is some (s,m,k) in C^3;
(s,m,k) -> (ls,l^2m,l^3k) gives isomorphic curves. The calibration curve of FA/13 is
(s,m,k)=(0,-1,3) up to q -> q+3p.

## 2. Exact discriminant and bad set (`disc.sage`, `bad.sage`, `check_E.sage`)

F=Res_t(p-x,q-y) is monic of degree 4 in y (lc_y=1) and degree 6 in x. In Q[s,m,k,x]:

    disc_y F = u (x+s^4+2s^2m) . quad(x)^3 . f4(x)^2,   u=-16/531441,

quad the monic quadratic whose roots are the two cusp values p(t1),p(t2); x+s^4+2s^2m is the
fold value p(-s); f4 has degree 4 in x (the four node x-values) and leading coefficient
1296(6s^3+6sm-k)^2. So D has x-degree 15 and 7 distinct roots exactly off

    E = {lc: 6s^3+6sm-k} u {disc quad: s, s^2-4m} u {res(fold,quad): m, 2s^2+m}
        u {disc f4, res(fold,f4), res(quad,f4): eight further factors, listed in check_E.out}.

13 irreducible factors in all. s^2=4m (t1=t2) is the one-branch mult-3 locus, outside the
cell. 2s^2+m=0 (third root of p' at a cusp: vertical cusp tangent), s=0 (equal cusp x-values)
and m=0 (fold value = cusp value) are x-projection artefacts inside the cell.
U = C^3 \ E is connected (complement of a hypersurface in C^3).

## 3. The family statement

By Lemma LC (monic in y, fixed x-degree 15, exactly 7 discriminant roots on U), pi_1(A^2\C)
is constant on U. Samples, both checked by direct evaluation of all 13 factors (none zero):

| sample (s,m,k) | cusp params | braids, exponent sums | oracle A (sirocco + Sage) | oracle B (own Artin action + GAP) |
|---|---|---|---|---|
| (1,3,5)  | t^2-t+3 (complex)  | 7: 1,2,2,2,2,3,3 | Z = <x0> (pi1_1_3_5.out)  | Z = <f1>, 17 relators (own_1_3_5.out) |
| (2,-1,7) | t^2-2t-1 (real)    | 7: 1,2,2,2,2,3,3 | Z = <x0> (pi1_2_n1_7.out) | Z = <f1>, 18 relators (own_2_n1_7.out) |

The exponent sums 1 (fold), 3,3 (A2 cusps) and 2,2,2,2 (nodes) independently match the local
singularity types of s.2, which is a check on the braids themselves. Oracle B shares the
sirocco braids but not Sage's presentation code. Separately, the calibration curve (in E, s=0)
gives pi_1=Z by Curve.fundamental_group (calib.out, one oracle).

Consumer. X\F^-1(C) -> A^2\C is a connected finite etale cover of degree mu; with
pi_1(A^2\C)=Z the IPWS node UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM gives mu=1
(a transitive abelian action is free, every meridian fixes a retained sheet). Direct check
at the instance: the reviewed ledger mu-1=e+IJ-L with L<=IJ gives d=mu-e>=1 fixed sheets for
the generic meridian, while a generator of a transitive Z-action on 9 points is a 9-cycle.
So the mu=9 survivor (either 2^2 1^5 or 3 1^6 meridian profile) is impossible on U.

## 4. Controls (where each fails)

* Punctured plane C* x C pairs: source Euler characteristic 0 and X not A^2; the consumer's
  "retained sheet over every target component" (transfer with chi(X)=1 input) fails. LC holds.
* Danielewski etale maps A^2 -> Y_(l+1) (danielewski-general/review-luna): target Y is not
  A^2, so there is no plane-curve complement; fails at s.3 input (ZvK in A^2), not at LC.
* Fold cusp W=(z^3+wz,w): not etale (critical curve), and its discriminant is a (2,3) cusp
  curve with pi_1=B_3, not in the (4,6) family; fails at the consumer hypothesis (etale).
* Briancon: no Keller mate; nothing to consume.
* 3D control (docs/control-normalization.md): nonproper set is a surface in A^3; LC/ZvK are
  plane statements; fails at s.2.
* RK maps: Omega != C^2 (source not A^2); fails at the consumer as C* x C does.
* SI nine-sheet end-action control (degree 9, target end package, no source): consistent;
  it supplies no global cover of A^2\C, which here has only cyclic covers.

## 5. Scope, conditional extension, and the exact residue

(a) Proved here (given LC and the consumer, both IPWS): every (s,m,k) in U. This is the
Zariski-open part of the cell and contains the generic member.
(b) CONDITIONAL on standard equisingularity (mu-constant families of plane curves with a
constant number of singular points are topologically trivial as pairs; Zariski, Teissier,
Thom isotopy; NOT quote-checked here): all members with exactly two A2 cusps, four ordinary
nodes and the same singularity of C u L_inf at [0:1:0] form a connected Zariski-open set
U' containing U, so pi_1=Z on U'. This would absorb the projection artefacts in E (e.g. s=0,
m=0, cusp/node x-coincidences), consistent with the calibration curve's direct Z.
(c) OPEN residue of the mu=9 instance: members in E with intrinsic degeneration: a (2,5) or
(2,7) cusp (the cusp ceiling allows N<=7 at special (4,6)), a tacnode or higher-contact
double point, or a node absorbed at infinity (lc: k=6s(s^2+m)). Each is a proper subvariety
of C^3; the same LC + one-sample method applies stratum by stratum with a sheared projection.
Degeneration only gives surjections from the special group ONTO the generic Z, so it does
not transfer abelianness downward; each stratum needs its own sample.

Novelty: registry line 119 (T/06-07) has certified abelian m'=2 samples; the family
statement on the special two-cusp (4,6) stratum and its use against the R6(a') I=2 ledger
survivor are not in the registry (grep of "(4,6)", "I=2", "mu=9", "abelian").

Non-claims: no SP1/SP3 producer at I=2; no I>=3, no other (m'r,m's) type, no mult-3 I=2
branch, no R6(b)/(c) closure, no unrestricted JC2.
Files: family.sage, disc.sage, bad.sage, check_E.sage(.out), pi1_at.sage, zvk_own.sage (copied
from R/bb5-r6c), zvk.sage, *.out; .sobj caches are reproducible from the scripts in < 1 min.
