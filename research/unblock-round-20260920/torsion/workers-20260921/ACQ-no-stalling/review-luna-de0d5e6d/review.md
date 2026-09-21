# Independent Luna Max proof audit

Verdict: **FAIL-WITH-SCOPE (as written)**.

The packet contains a useful conditional acquisition consumer.  Lemmas 1 and
3 are correct, the exact overlap/cycle/shared-meridian bookkeeping is
recoverable, and Lemma 4 is correct under all of its displayed topological
hypotheses.  The local mechanism intended by Lemma 5 is also standard and
usable after its properness, stratification, and basepoint hypotheses are made
explicit.  The packet is not, however, a correct theorem package at its
claimed scope: one equality in Theorem A is too broad, AC omits a necessary
path condition, the displayed global specialization of Lemma 5 is not proved,
and rows (e) and (f) are not presently instances for the reasons below.

This is a review of the frozen author packet, not a claim that acquisition
data exist universally.  I did not edit any authoritative file.

## Frozen input and method

I read `01-target-and-bridge.md`, `02-result.md`, `README.md`, the finite and
free-group checkers and receipt, and the named C/267, C/284--285, C/287--288,
C/293--295, C/297, C/300, C/302, C/31, C/126, R1-clean-chain, R1-nofold,
RED-two-point-cycle and A4 review packets.  The packet's listed source
SHA-256 prefixes agree with the checked contents.  The live shared checkout
advanced while this review was in progress; this report is tied to the
packet's content hashes, not to an unpinned current `main`.

The C/307 source and review named in the packet's provenance table are not
present in the checkout or in the reachable object listing I inspected.  That
row therefore cannot be independently reopened from this checkout.

## First invalid bridge and dependency order

There is a small proof omission before the main scope failure.  Lemma 2(F),
line 78, passes from `omega in E_i => k(omega) >= c_i` to
`Ovl >= sum_i(c_i-1)e_i` without stating why credits from distinct `E_i` may
be added.  The needed argument is available in C/126/C/300: at a fixed
selected point the incident missing blocks are disjoint.  Hence, for
`J(omega)={i:omega in E_i}`,

    k(omega) >= sum_{i in J(omega)} c_i,
    max(k(omega)-1,0) >= sum_{i in J(omega)}(c_i-1).

Summing over `omega` gives the displayed forest credit.  This is an exact
one-paragraph repair, but it must be in the proof; the per-block statement by
itself is insufficient.

The first clear false scope assertion is Theorem A(i), line 177: the claimed
equality

    Fix(rho(H)) cap R = intersection_j A_j

is attributed to C/284 for every charged point allowed by the acquisition
datum.  C/31 gives, at a multibranch point, the exact source set as

    R cap intersection_b Fix(K_{j,b}),

with one retained set for each local branch.  It does not identify this with
`R cap Fix(K_j)` for one selected tube branch.  Equality is justified for the
reviewed smooth/unibranch common-tube points; in the stated arbitrary
singular-or-smooth datum only the inclusion
`A_j subset Fix(K_j)` is automatic.  Thus the theorem can retain its count
and its contradiction by replacing this equality with the appropriate
inclusion, or it can restrict every charged tube point to the smooth/unibranch
scope and explicitly supply the common retained branch frame.

The exact identity in Lemma 1 is unaffected.  The count of `A_*` is an exact
set identity in whatever frame the `A_j` are actually defined.  What fails is
the asserted identification of that frame intersection with the whole fixed
set for a broad multibranch source.

## Lemmas 3--5

### Lemma 3: valid, with the stated orientation

For `h=tau s^{-1}` and `K=tau K^loc tau^{-1}`,

    h^{-1} K h = s K^loc s^{-1}.

The normalizer calculation `h in N_G(K) H` implies
`<H,h^{-1}Kh>=<H,K>` exactly as written.  The converse implication is not
being used and is false in general.  The C/285 S3 example is a valid control:
the rewhiskering can lose generation and `(13)` is not in `N(L_2)L_1`.

### Lemma 4: valid only with every displayed topological hypothesis

The connected-intersection van Kampen induction is sound for open disks.  The
union remains an open disk because the overlap is connected (and the proof's
complement argument supplies simple connectivity); deleting finitely many
punctures preserves the required connectedness; the final exterior loop is
handled by the closed-disk cutoff.  The stems and the common based point are
part of the statement, not cosmetic notation.

The packet's definition of fibre stalling, lines 204--206, is too short.  An
empty/disconnected overlap is not the only way Lemma 4 can fail.  A producer
must also certify: every puncture is covered; punctures avoid every disk
boundary; the relevant unions really are disks; the selected intersection
contains a puncture-free based path; and the final exterior/basepoint
conditions hold.  The dirty-basis control is a failure of the full fibre
interface, even if a particular overlap test happens to pass.

### Lemma 5: local proof is repairable; the `W=A^1` sentence is not proved

For a relatively compact simply connected base, a proper closed-disk bundle,
and a properly stratified pair `(E,D cap E)`, the intended argument works:
Ehresmann over the regular base, a collar section, and general position across
the finitely many exceptional fibres give surjectivity from a regular
punctured fibre.  The section loops are null in the D-free collar only after a
global collar section and a compatible basepoint are supplied.  The phrase
`pi_1 = fibre x section` should be read as “generated by the fibre and section
loops” (a semidirect product need not be a direct product).

The proof does not establish the next sentence, “With `W=A^1` and a disk of
radius exceeding all roots ...”.  Lemma 5 assumes `W` relatively compact;
there is no single finite radius containing all roots over an unbounded affine
base without an additional uniform/proper construction.  The exceptional
fibres also require a proper stratified pair, not merely a finite list of
critical values of a non-proper restriction.  The safe repair is to invoke the
already reviewed direct monic affine Zariski--van Kampen fibre-surjection of
C/267, or to prove an exhaustion/variable-radius proper bundle with compatible
collars and then pass to the direct limit.  Until then, line 200's use of
“Lemma 5 (`W=A^1`)” is an unsupported bridge.

## Theorem A and AC/OC

The group identity
`Fix(rho(H))=intersection Fix(rho(K_j))` is valid.  Once an actual based
chain gives `F_j <= h_j^{-1}K_jh_j` and every NS condition holds, the induction
to `H=G` is valid.  The transitivity contradiction is also valid for the
actual connected cover: a transitive permutation group of degree `mu>1` has
no global fixed sheet.

The CC/NS interface is therefore a legitimate *conditional consumer*, but it
must be stated with the corrected fixed-set scope above and with a valid
source-to-fibre surjection.  The theorem should not advertise the geometric
existence clauses as consequences of the consumer.

AC has a genuine missing hypothesis.  It assumes only that `tau_j` is
homotopic into `E_(j-1)` and that the endpoint lies there.  This does not put
the loop `h_j=tau_j s_j^{-1}` in
`im pi_1(E_(j-1)\D,b_0)` unless the stem `s_j` is also homotopic rel endpoints
into the same D-free bundle (with the same based collar/basepoint).  Add
`s_j subset E_(j-1)\D`, or the equivalent based homotopy condition, and state
the based identification
`im pi_1(E_(j-1)\D)=<F_1,...,F_(j-1)>`.

OC's orientation and algebra are correct.  If both paths really lie in the
same own bundle, then `h in im pi_1(E^own\D)=F_j` and CC gives
`h in h^{-1} K_j h`; multiplying by `h` and `h^{-1}` gives `h in K_j`, hence
`h in N_G(K_j)`.  The inference “`h in h^{-1}Kh` implies `h in K`” is not the
problem.  The proposition still needs a common based endpoint/collar and a
proof that the own-bundle fibre near the critical point is connected to the
specified local `K_j^loc` by the claimed inclusion.  “There is a fibre inside
`B_j`” alone does not prove CC; either retain CC as an independent datum or
require the whole relevant proper pair and based fibre transport to lie in
`B_j`.

## Exact overlap, cycle, and credit audit

* Lemma 1 is an exact finite-set identity.
* Forest credit is correct after the disjoint-incident-block argument above,
  but only with C/300's actual-source hypotheses: component-simple selected
  points, one transported retained set per component, and pairwise disjoint
  incident branch-missing blocks.  “The incidence graph is a forest” by itself
  does not align source frames and does not prevent double counting.
* A second attachment gives the exact block credit `e_i-epsilon`, and the
  two-point-cycle identity `1+r-epsilon` is correct.  No `epsilon=0` or
  uniform epsilon bound follows.
* A shared based meridian supplies at most the support size of its action,
  which can be strictly less than a full shared tube block.  It cannot replace
  the forest block credit.
* All uses of `H=G` must mean actual generation of the full monodromy group,
  not normal generation or a subgroup with transitive normal closure.  C/302
  correctly rejects that substitution.

## Instance table audit

* **(a) A4 real ray:** pass at its reviewed smooth/unibranch, one-tube,
  proper-corridor scope.  The A4 review supplies the hub generation, caps,
  based van Kampen, and count.  It is not evidence for arbitrary multibranch
  charged points.
* **(b) C/293 corridors:** pass as the reviewed one-charged-point consumer
  after the corridor's based disk-bundle/CC data are stated explicitly; the
  other steps are FREE.  It does not prove a general AC producer.
* **(c) C/300 forest basing:** count/credit only.  The review leaves the
  source-side NS/CC producer open, as the table itself says.
* **(d) two-point cycle:** exact count only.  No NS certificate is supplied;
  `epsilon` must remain explicit.
* **(e) C/307 rotational multicore:** not independently checkable here: both
  named frozen source/review files are absent.  Remove the “passed instance”
  claim or attach the exact source and independent review and reopen the
  changed dependency set.
* **(f) C/297 root-unity:** the direct C/297/C/273--274 based-word generation
  and common fixed-sheet exclusion are valid at their reviewed scope.  They
  are not a disk-chain instance.  `c_i=1` removes repeated-frame credit, but
  does not imply NS or a disk chain.  Split Theorem A into a core consumer
  “explicit `H=G` certificate implies the fixed-sheet contradiction” plus an
  optional chain producer, or supply an actual chain and NS/CC data.
* **(g) R1-nofold 5.2:** the telescoping conjugacy is useful conditional
  evidence, but CLEAN-CHAIN existence remains open; do not call it a passed
  acquisition instance.

Consequently the paragraph at lines 250--253 is false for (e) and (f), and
needs qualification for (b).  Rows (c), (d), and (g) are correctly marked
open/count-only once the theorem wording is repaired.

## Hostile controls and independent checks

The controls test the right dropped hypotheses and do not refute the repaired
conditional consumer:

* C/285 S3: rewhiskering outside `N(K)H` loses generation.
* C/295: the explicit S5 tube can have full credit but an intransitive local
  choice; it rejects any universal shared-meridian/no-stalling claim, not a
  supplied NS certificate.
* The R1 dirty basis: the twice-Hurwitz basis has rank four and infinite index
  in `F_4` on every base sheet, whereas the clean basis has index one.  This
  is a genuine fibre-level control.
* The pure-braid model: `F_U != w^{-1}F_Uw`; labels alone do not determine
  based subgroup transport.  The W7 conjugation similarly loses generation.
* C/302: a proper stabilizer can have transitive normal closure without being
  the full group.

I replayed the finite permutation checks in the packet's Python environment;
the substantive PASS conditions remain true (one set-iteration diagnostic
reported 12 rather than the receipt's 13 random changes, with the same PASS
predicate).  I also replayed the dirty-basis and pure-braid claims with the
repository free-group/Stallings code: dirty basis gives infinite index, and
the pure-braid conjugate differs.  The frozen GAP receipt is provenance; the
current Sage/GAP invocation hit its coset limit, so I do not treat that as a
new independent GAP certification.

## Exact repair and reopening condition

Reopen the packet for promotion only after an author revision that:

1. inserts the disjoint-incident-block proof in Lemma 2(F);
2. changes Theorem A's broad tube equality to the C/31 multibranch formula or
   restricts charged points to the reviewed smooth/unibranch common-tube
   scope, retaining only the universally valid inclusion otherwise;
3. replaces the `W=A^1` sentence with C/267's proved affine surjection or a
   fully proper exhaustion/stratified-Ehresmann proof, including collar
   sections and based identifications;
4. adds the stem-in-`E_prev` condition and all common-basepoint/path clauses
   to AC, and makes OC's local-fibre-to-`K_j^loc` CC an explicit certificate
   (or proves it from a contained proper pair);
5. expands fibre-level stalling to all Lemma 4 hypotheses;
6. separates direct `H=G` consumers such as C/297 from disk-chain instances;
   removes or reattaches the unavailable C/307 source/review; and
7. obtains a fresh independent review of the revised exact packet and every
   changed instance source.

After those repairs, the valid conditional suffix is: exact overlap/cycle
count in the supplied frame; based CC plus NS implies generation of the
charged cores; Lemma 4 plus a genuine fibre-surjection gives `H=G`; and a
nonempty common fixed set forces `mu=1`.  No universal acquisition existence
claim, and no unrestricted JC2 conclusion, follows.
