# B16 corrected-system dependency audit

15 September 2026. GPT-6 Astra Pro. Base main/max:
`62278980268ee769e6295d32f57037064457132f`.
Branch: `worker/r7-b16-corrected-system-contract-gpt-6-astra-pro-20260915`.
**New proofs: AUTHOR PROOF, independent review pending. Uniform B16: OPEN.**
The canonical machine-readable interface is `b16-corrected-system-contract.yaml`.
The scalar proof is in `b16-corrected-system-contract.md`; the two uniform
repairs and their standalone checkers are named in its source registry.

## Working packet and evidence boundary

TERMINAL CLAIM: freeze the corrected mathematical interface, with explicit
hypotheses on every arrow; repair false or unsupported simplifications.
ESTABLISHED: the reviewed inputs identified below, plus the new algebraic
identities and uniform cyclic-profile proofs at AUTHOR PROOF scope.
FIRST GAP: prove b in radical(I_d) for every d>=3 at both leading roots,
with arbitrary support. The new three-term theorem is not this claim.
FALSIFIER: failure of an exact identity/certificate, an omitted zero stratum,
or a full normalized polynomial solution with b!=0 in an asserted exclusion.
FORBIDDEN: swapping the two meanings of c; replacing b=0 by mu0=0; dropping
the corrected initial condition, exceptional residue row, Z, a root, or a
free zero stratum; treating an independently prescribed T as reconstructed.
CHECK: the four `check_r7_b16_*` scripts listed in section 8; 115 exact or
interface checks in total, including 21 rejected semantic mutations.
No repository-wide gate, independent referee, Lean proof, or uniform B16
closure is claimed. Imported theorem proofs are not all re-proved here.

All short source IDs below resolve to exact paths and versions in the YAML.
`base_commit` resolves to the 40-character snapshot above, not the live main.
The source registry distinguishes primary literature, a reviewed input,
a new proof, a finite computation, and a scoped counterexample.

## 1. Incoming B16 graph: do not confuse the two routes

The consolidated proof's A1-A6 chain is retained as a conditional consumer:

| Assembly edge | Exact scope retained | Consumer and boundary |
|---|---|---|
| A1: B=16 to a literal chart | A B-attaining GGV standard pair; degree-gcd, not degree-sum, minimality; C; the quoted corner and upper-face hypotheses; actual Keller source kappa!=0 | Tracked chart with descended F,G, ordinary chart degrees 4M,4N, coprime M<N, and (M,N)=(2j+1,3j+1), j>=1. No arbitrary scalar solution is declared a descended pair. |
| A1 descent split | Active gcd g divides 4 and g<4, so g=1 or 2; integrality on g=1, reviewed Type I pole exclusion on g=2 | The polynomial descent ring is C[r,rw+c_src,w(c_src+rw),w^2(c_src+rw)]. The source parameter c_src is neither eta nor m. |
| A2: complete high-row normal form | The literal support, top form and every descent slice; all projections [F^(i/M)]_+ and all lower kernel constants | Residual rows w^0 through w^(3M-2). This is exhaustive under these hypotheses, not an emptiness theorem. |
| A3: r-collapse | Complete normal form and J=-kappa(r+w), not a selected leading bracket; the cone proof retains its r_A=infinity interpretation | The three squarefree face exclusions yield the linear-in-r root. The (32,48), completion and Jacobian-zero controls are upstream controls, not scalar solutions. |
| A4: moments and equality-order profile | Full unit-triangular moment pairing, r-collapse, rational source primitive, tied-weight integrality | The family (2j+1,3j+1) survives. Lower Magnus modes remain. A leading-order restriction is not residue rigidity. |
| A5: Piv_j plus Res_j | Both roots, all surviving rows and the exceptional j=2 row; Piv_j only divides by proven scalar units | P1=0 contradicts the retained inhomogeneous source row proportional to kappa. Piv_j is reviewed; uniform Res_j remains OPEN. |
| A6: exclusion consumer | Actual B=16 produces a member of this family; j=1 is a separate reviewed low case | Universal family emptiness would give B!=16; the published dichotomy then gives B>20, not JC2. |

These scopes were read in `docs/b16-proof/b16-proof.md` sections 2.1-2.6
and cross-checked against the B16-related portion of `docs/proof-graph.yaml`.
The incoming source/corner theorems remain imported at their reviewed
hypotheses. This audit does not replace them by assumptions of genericity.
The separate GGV necessary-image route needs only that B=16 supplies the
corrected scalar data with mu0!=0. An unqualified converse to the *printed*
Theorem 2 is not used. This gives a second B16 consumer of scalar exclusion,
not a second proof of scalar exclusion.

## 2. Arrow-by-arrow disposition of the canonical graph

**a01. Necessary GGV image.** O, OR and the primary paper retain q(0)=m,
q'(0)=0 and monicity after an invertible leading-coefficient scaling.
Reconstructing the bracket forces m*A''(0)=-6mu1. The literal printed
extra term -2m*q''(0) is not introduced. This is a necessary-image arrow,
not a claim that every corrected scalar solution comes from a Keller pair.

**a02. Res_j versus C_d.** The map and the *full* defect are the YAML's
CHART_MAP and CHART_DEFECT. If 2xi*y*E0=B_chart*E1, degree comparison gives
E1 constant: the left degree is at most j+1 and B_chart is monic of degree
j+1. But E1(0)=0, so E1=0 and then E0=0. This includes m=B_chart(0)=0;
no division by this value occurs. Conversely reconstruct
Q=xi*F_chart(y,X/xi), P=xi^3*G_chart(y,X/xi)/tau. Every kernel constant is
retained. The high-row exhaustiveness step is the reviewed DR repair:
in a monic polynomial expansion sum c_i(z)[F^(i/M)]_+, the largest index
with c_i'!=0 would contribute an uncancelled bracket term of degree M-1+i,
whereas the bracket has degree at most one. The negative projection
contributes at most degree M-2. Thus all c_i are constant. There is no
coefficient-field-dependent hidden Magnus mode. This verifies the
zero-locus equivalence under the named chart hypotheses, not an unproved
off-shell isomorphism of arbitrary parameter schemes.

**a03. Initial conditions and bracket reconstruction.** The scalar proof
and original-square checker derive the four high bracket rows and
E=-6y^3(p1*q0'-q*p0'-mu0). The residue of the last integration numerator
is -m*A''(0)/6-mu1, independently of q''(0). The free linear p2 coefficient
and both integration constants survive. Only y and characteristic-zero
integers are divided out; polynomiality is proved at each division.

**a04. Exact residual presentation.** The descending recurrence is forced,
not a normalization of a free coefficient. Its two pivot types have the
nonzero norms recorded in PIVOT_NORMS; their smallest possible numerator
is 4(d^2-d+1)>0. The bookkeeping is
1 top row + (2d-1) recursive rows + (2d-3) residual rows + 4 low rows
=4d+1 coefficients. Consequently no row can be lost between the full
square and R_(2d),...,R_(4d-4). All parameter zeros and both roots survive.

**a05. Radical, nilpotence, saturation.** Apply the algebraic Nullstellensatz
over C separately at both root factors. The absence of zeros with b!=0 is
equivalent to 1 in (I_d,Z_sat*b-1). If b^N belongs to I_d, use
1-(Z_sat*b)^N=(1-Z_sat*b)*sum_{i=0}^{N-1}(Z_sat*b)^i for the certificate
in the localized system. Conversely a unit ideal gives no such zero and
hence b in radical(I_d). This proves the equivalence of the *problems*,
not the required universal membership.

**a06. The actual open arrow.** A genuine attempt repairs the two previously
unsupported cyclic-profile eliminations: see section 5. The result covers
q=y^k(y^(2r)+p*y^r+h), k>=2,r>=1, on m=eta=0,b!=0, with the stated
support extension for r>=3. Arbitrary-support residual rigidity remains
open. Fixed-d membership certificates and dimension counts do not close it.

**a07. mu0 versus b.** The identity is mu0=b*eta/3. Thus b=0 implies mu0=0.
On eta=0 this identity imposes no condition on b. The degree-zero full
solution q=1,A=y-1/4,b=1,mu1=mu0=0 refutes the degree-free reverse claim.
It is not a d>=3 counterexample. For the actual B16 necessary image,
mu0!=0 entails b*eta!=0; proving that smaller stratum empty would already
suffice for B16, but would not prove the stronger C_d statement.

**a08-a09. The contact/profile interface.** The full original defect equals
eta*y^2*(m*q+2b*y)-(3/8)q^2*(4A*R_rec-C). On eta=0 it vanishes iff
4A*R_rec=C. The word *reconstructed* is load-bearing. If instead
T=N_den/P_den is prescribed by principal parts, the additional equation is
1-2y*N_den/P_den=R_rec=2*M_aux/(3q^2). This is exactly the residual Z=0
on the full profile locus. The compressed identity
E=-(B_quot/8)*y^nu_mark*H_contact^4*S_simple^2*Z proves the converse
without dropping repeated J_noncontact roots or resonant contacts.

For an explicit counterexample to omitting this equation, the reviewed CRT
source [CRT]'s underlying note gives d=48, theta=4, beta=-1, b=-2,
m=2*sqrt(-10)/7, t=sqrt(6)/3, r=m/2-5t/2,
D=-7y^3-y^2-y+1 and v=7y^2+3/7. Let q_* be the unique polynomial of
degree <9 satisfying

    q_*=m mod y^2,
    q_*=t*(y-1)+r*(y-1)^2/2 mod (y-1)^3,
    q_*=0 mod (y+1),  q_*=m+v mod D.

Then, with M0=y^2*(y-1)^3*(y+1)*D, set

    q=q_*-M0*y^39/7,  A=(q^2-2m*q+4b*y)*(y-1)^2*(y+1)/(4D),
    T=4y^2/((y-1)^2*(y+1)).

This is an explicit finite arithmetic-circuit specification, not an
existential choice of a polynomial. The reviewed checker proves the full
profile conditions, squarefreeness via a good-prime nonzero witness,
polynomial A and E(2)!=0 in characteristic zero. It is an imported exact
control, not replayed by this worker. Its role is now transparent: the
prescribed T is not the T of the polynomial reconstruction. It refutes
P-rigidity, not the full GGV equation and not C_d.

**a10. Pure sectors.** The reviewed no-contact proof and the all-contact
argument are retained. For all-contact, m!=0 gives q^2|A, hence b=0.
For m=0 the new s3 note supplies a complete alternative proof: contact
orders force H squarefree, (Delta/y)'=nu*q^2/y^2 and d>=2k. The origin
row and the leading root then imply the false inequality
4(4k-1)(4k-3)<=9(2k-1)^2. The difference is 28k(k-1)+3>0.
This replaces, rather than assumes, the unproved theta identity in the
older A4 continuation. No-contact does not become all-contact by fiat.

**a11. Support.** Weights force the two alternatives for b in SUPPORT.
For d>=4 the m^2 coefficient in R_(2d) is a scalar unit, so m!=0 forces
d or 2d in Gamma. If Gamma lies in r*Z and r>=3, combining these
conditions under b!=0 forces m=0, r|(2d-1), and then eta=0 since its
weight is 2d-2. The d=3 exceptional coefficient is not a unit and is
excluded from this implication. No converse support assertion is used.

**a12-a13. Uniform exclusions at their actual scopes.** The s1+s3 new
proofs and the reviewed bounded-support b*eta!=0 budgets are distinct.
The latter give no restriction for squarefree A in the m!=0 many-point
stratum; m=0 has a different curve and its separate budget. A real-ray
hypothesis from the mixed-divisor sign arguments is not available for
arbitrary complex root positions. No positivity is introduced here.

**a14-a17. Algebraic and computational nonimplications.** The b=m=0
monomial slice gives finite generation over K_d[b,m], by a homogeneous
lifting/graded Nakayama argument. It does not give nilpotence: K[z] is
finite over K[b] with b=z^5, while b^N!=0 for every N. The d=3 cubic
family q=y^3+m,A=-q^2/4 similarly refutes an origin-only claim for all d,
without refuting b-rigidity. Growing socle degree cannot force growing
nilpotence exponent of a particular element: in

    D_d=K[u,v]/(u^2,v^(d^2+1)), wt(u)=2d-1, wt(v)=1, b=u,

b is nonzero but b^2=0 for every d, whereas the unique socle monomial
u*v^(d^2) has weight d^2+2d-1. The top-weight bound is sufficient, not
necessary, for b-membership. Finally the one-column matrix (35) spans 1
over Q and fails to do so modulo both 5 and 7. Thus modular nonmembership
alone, even at multiple primes, does not prove characteristic-zero
nonmembership. A nonzero minor does lift under a defined reduction map;
a rank upper bound or exact characteristic-zero witness is still needed.

**a18. Literature consumer.** The primary GGV dichotomy is conditional
input to the B>20 consequence. The 2022 GGHV cutoff is maximum degree at
least 125 or (72,108)/(108,72), not exclusion of every member of an
unbounded j-family. The 2026 journal-fulltext access gap in LIT is retained;
no assertion of an exhaustive latest-literature search or novelty is made.

## 3. Additional low-degree repair

The earlier degree-zero discussion restricted A to constants. In fact
q=m,A=-m^2/4+b*y solves the full square with mu1=mu0=0 for arbitrary b.
It is complete: deg A>=2 would leave (6-4*deg A)*lc(A)^2 uncancelled.
At d=2 write q=y^2+m and A=a*y^4+h*y^3+eta*y^2+b*y-m^2/4.
With f_2(a)=-10a^2-3a+3/8, the y^7 row is -h(16a+3), and after h=0
the y^5 row is -b(20a+3)/2. The two resultants with f_2 are 150 and 60,
so h=b=0 at both leading roots. This closes the low-degree scalar edge
without importing a finite Groebner computation or a genericity assumption.

## 4. Review downgrades and repairs

The following filenames are under the pinned
`research/general-pq-carry-20260911/controller-uniform/reviews/`.
The stated review scopes, not an older graph headline, control imports.

| Review | Disposition in this contract |
|---|---|
| `ggv-ode-opus.md` | Corrected normalized subsystem only; printed IC not imported; degree-zero omission repaired; no unqualified printed converse. |
| `h2ii-resj-astra-opusreview.md` | Both-root dictionary conditional on chart inputs; high-row lemma and all modes retained; b is the target. |
| `r3-resj-uniform-astra-A-opus.md` | Support and unit elimination only; d>=4 for the m-unit argument; no uniform C_d. |
| `r3-resj-uniform-astra-A-r4-continuation-opus.md` | Old all-contact theta identity not used; missing s3 and s1 eliminations replaced by explicit proofs and exact checkers. |
| `r3-resj-uniform-astra-b-c2-opus.md` | Full principal parts, all three root types and marked origin retained; no exclusion from local data alone. |
| `r3-resj-uniform-astra-b-r4-opus.md` | Pure sectors excluded; mixed system is (9)+Z=0, not (9). |
| `r3-resj-uniform-astra-b-c3c5-opus.md` | C3 is another pure-sector proof; C4 has simple-contact hypotheses; C5 is a necessary budget. The reviewed C4 corruption is a deliverable defect, not a theorem extension. |
| `r5-mixed-contact-divisor-astra2-opus.md` | Two-location/ray exclusions retain their geometry; d=48 is one exact control, not a no-go theorem for all higher-row methods. |
| `r6-mixed-moment-astra-opus.md` | CRT refutes polynomiality-only rigidity; rational-kernel uniqueness is not nonexistence. |
| `r5-resj-miner-astra-opus.md` | Exact presentation and finite certificates only; module membership is over S, not Frac(S); the dimension obstruction concerns one full-row-rank mechanism. |
| `r6-resj-miner-astra-opus.md` | Finiteness over K[b,m] is not b-nilpotence; pending d=7 nonmembership remains pending. |
| `r6-bc-nonzero-astra-opus.md` | Bounded support only; squarefree/many-point stratum remains; split rational leading roots require separate treatment. |
| `r3-h10-universal-endgame-astra-opus-5-FAIL.md` | The deleted third family n=3m-1 is restored at the reviewed scope. This H5/H10 support problem is not an input to the B16 scalar recurrence. |

The T9 note's own detailed ledger leaves the characteristic-zero d=7
b^3-nonmembership and socle-lower-bound certificate pending at this base.
Its exact upper spanning result is not the pending lower result. Large
socle growth is not a proof that the least b-exponent tends to infinity.
No controller status or existing source file was changed by this worker.

## 5. New uniform cyclic-profile results

The s3 repair covers every odd r>=1, k=(3r+1)/2, including zero
coefficients and repeated quadratic roots before division. A lawful scaling
sets the contact orbit at z=1, the other orbit at z=t. The two residues
force w*t^2=(t-1)^2 and 2t^2-6t+7=0, w=theta/r real. Their resultant is
49w^2-22w+9=49(w-11/49)^2+320/49>0. Both leading roots are covered.

The s1 repair covers odd r>=3, k=(r+1)/2. It solves the exact five high
rows over Q(theta)[h], derives three necessary polynomials of bidegrees
(2,17),(3,27),(3,25), computes resultants of degrees 105 and 101, and
proves their exact gcd has only excluded theta factors. Every divided
factor is a scalar unit for |theta|>1. This is an all-parameter elimination,
not fixed-r tests or a list of undecided Groebner inputs. The checker emits
all expanded coefficients; its canonical certificate digest is recorded
in the YAML. The general cyclic pole budget leaves only s=1 or 3, so the
two repairs prove the full three-term corollary at the stated scope.
These supersede the historical s3 note's statement that s1 was still open.
Independent review of the new proofs remains pending.

## 6. R6/R7 branch inspection and separation

All twelve R6/R7 tips listed below were compared against the pinned main;
this is a branch/diff inventory, not a claim to have replayed every worker
checker. Relevant contents/reviews were read as identified above. Work on
the finite-colength or mixed-origin producer was not duplicated.

| Branch suffix after `worker/` | Tip | Treatment |
|---|---|---|
| r6-bc-nonzero-gpt-6-astra-pro-20260915 | 65468c3 | Reviewed bounded-support import. |
| r6-h9-coupled-universal-gpt-5-6-sol-20260915 | ea604a7 | H9, outside scalar contract. |
| r6-h10-two-endpoints-gpt-5-6-sol-20260915 | 81c24d5 | H10, outside scalar contract. |
| r6-h10-two-endpoints-gpt-6-astra-pro-20260915 | 4644493 | H10 continuation, no B16 import. |
| r6-mixed-moment-duality-gpt-6-astra-pro-20260915 | 438ea65 | Parallel mixed lane; not promoted. |
| r6-mixed-moment-gpt-5-6-sol-20260915 | 72b3751 | Same-name note differs from main; no blind content merge. |
| r6-mixed-moment-gpt-6-astra-pro-20260915 | fa57824 | Reviewed CRT and full-residual operator import. |
| r6-resj-miner-astra-20260915 | 9feb6ed | Reviewed presentation; later unreviewed origin-support work not promoted. |
| r7-bc-squarefree-gpt-6-astra-pro-20260915 | 917cd1f | Active distinct producer; not duplicated. |
| r7-finite-colength-astra-20260915 | 09237c9 | Read the note; d=3 axis obstruction retained; higher-d results not promoted. |
| r7-h9-fractional-contact-gpt-6-astra-pro-20260915 | 4a61636 | H9, outside scalar contract. |
| r7-mixed-origin-rows-astra-20260915 | 5428875 | Distinct mixed-origin work; not duplicated. |

## 7. Semantic seal and limitations

YAML anchors expand the required fields on every record. The guard checks
154 records, their provenance/consumer references, both-root scopes, five
initial conditions, and a SHA256 of the complete parsed semantic object.
Formatting changes do not change the seal. Twenty-one deliberate semantic
mutations are rejected, including changing the target, adding forbidden
saturations, dropping Z or a row, and promoting an unreviewed proof.
A deliberate coordinated edit of the contract and checker is still possible;
this is an accidental-drift guard, not a claim of tamper-proof formal proof.

## 8. Reproduction and terminal state

From the repository root, run each independently:

```sh
python research/general-pq-carry-20260911/check_r7_b16_corrected_contract.py
python research/general-pq-carry-20260911/check_r7_b16_s3_repair.py
python research/general-pq-carry-20260911/check_r7_b16_s1_repair.py --emit /tmp/b16-s1-certificate.json
python research/general-pq-carry-20260911/check_r7_b16_contract_guard.py
```

Observed final local replay: 29, 15, 22 and 49 PASS respectively; 0 FAIL;
approximately 0.61, 0.29, 3.69 and 0.22 seconds. The s3 file's earlier
14-check timing predates its additional original-square row check. The
only earlier test correction was replacing structural SymPy equality of
factored versus expanded polynomials by their zero difference; the
mathematical prediction did not change. No rational Groebner basis was
run in this packet. All repository reads and writes used the connector.

FIRST GAP: arbitrary-support b-rigidity at every d and both roots. The
canonical contract, explicit repairs and counterexamples are delivered;
the target theorem is not promoted to proved.
