# Independent proof audit: CA trace/different packet

Date: 21 September 2026.  Reviewer: independent CA trace audit.

## Frozen scope and provenance

I audited the packet blobs, rather than relying on their current working-tree
copies:

| item | frozen commit | Git blob | SHA-256 of file |
|---|---|---|---|
| '01-different-and-trace-saturation.md' | 'd390ee5a' | '763165e3e886fc2342e3bcffe70d02716eaee669' | 'bc676124d7ea2c571bf810f530d17cdc5fa3e0aadd1dd201d2a7a3d4214e4591' |
| '02-two-traces-and-pole-order.md' | '6f97fff0' | 'aaf17185651227e94df1f8b9e243fb4db92508ff' | '63f1ce95ac5dd8d88628f379b50a23cc56ad0efdbac5f68eb70222d5cbbb7629' |
| 'checkpoint.md' | '6f97fff0' | 'd67a55649e837806314130adeb25a931eb02b9e2' | '9da2a93aa0881ef1990ca78b7aac4e7d8713487421d548906f0e911dd8a086b1' |

The requested comparison base is 'main@c4eafdcd'.  The directly inspected
dependencies at that base were C/126 (blob
'ee7313cd1d7a4da094d91d0278128519ec0edad7', SHA-256
'6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065'), the
reviewed trace/codifferent packet (blob
'25d0a41002bba64482efc4958d070be7308c7155', SHA-256
'2976ca0dbeb260fbfac76104f7b65d075021202a3838226586ea5d0fc418a68d'), the
retained-ideal localization note (blob
'665a08abbc2fad04989f9e66508de5dd83452393', SHA-256
'54a292126be86bd6c8a9c747c9d20ba9581517048f005c543937a71124b9b985'), and
its independent review 131.  I also read the C0 trace-image reviews and the
R1 source-equality packet named by packet 02.  No authoritative file was
edited.

The existing finite-control script was run with its output redirected outside
the repository:

~~~
python3 research/route-A-20260921/CA-663c97d4-astra/check_bridge.py \
  --output /tmp/ca-checks-c4eafdcd.json
~~~

It returned 'PASS_FINITE_CONTROLS_ONLY', 538 assertions, Python 3.14.6 and
SymPy 1.14.0.  This is replay evidence for the displayed controls, not an
independent proof oracle or source-applicability certificate.

## A. Proposition D and Theorem S

**VERDICT A: PASS (scoped).**

### REVIEWED SCOPE

The verdict is conditional on the exact C/126 interface: the finite
normalization \(Y=\operatorname{Spec}S\), the original open immersion
\(X=\operatorname{Spec}B=Y\setminus M\), no isolated omissions, the full SNC
boundary construction, connected plumbing boundary with rational \(H_1=0\),
and the actual retained/missing labels.  C/126 is independently passed at
that scope; its use is not a theorem about an anonymous permutation cover.
The retained-ideal formulas are conditional on the reviewed open-embedding
and finite-flat normalization hypotheses.

### Proposition D: finite flatness and the divisorial different

The finite-flat assertion is correct.  A finite normal surface over the
regular surface \(\operatorname{Spec}R\) is Cohen--Macaulay, and the finite
miracle-flatness criterion gives \(S\) finite locally free over \(R\).  At a
height-one target prime \(C_i\), completion and splitting into DVR factors
reduces the calculation to a tame characteristic-zero extension.  For a
factor with normal ramification \(a_j\) and residue degree \(f_j\),
\[
  \operatorname{ord}_{M_j}(\mathfrak D_{S/R})=a_j-1,
  \qquad
  \operatorname{ord}_{C_i}(\operatorname{disc}_{S/R})
    = f_j(a_j-1).
\]
Retained factors have \(a=1\), because their generic points lie in the
Keller-etale open.  Summing factors gives
\[
  \operatorname{Ram}_\pi=\sum_j(a_j-1)M_j,
  \qquad
  \pi_*\operatorname{Ram}_\pi=\sum_i
     \left(\sum_{M_j\mapsto C_i}f_j(a_j-1)\right)C_i.
\]
The coefficient in parentheses is exactly the index of the generic
positive meridian: an \(a_j\)-cycle occurs \(f_j\) times after residue-field
splitting.  Thus the packet's \(J_i\) is the pushed-forward different
coefficient.  An unramified missing factor contributes to
\(e_i=\mu-d_i\), but contributes zero to \(J_i\); this distinction is
correct and load-bearing.

At a singular point of \(Y\), this is only a Weil/divisorial statement.  The
trace dual
\[
  S^\vee=\{z\in L:\operatorname{Tr}(zS)\subset R\}
       =\operatorname{Hom}_R(S,R)
\]
is the rank-one reflexive canonical/codifferent module.  Its height-one
valuation is \(-(a_j-1)\) on \(M_j\) and zero on retained primes, so its
reflexive realization is the divisorial module associated with the different.
No global principal-codifferent or Gorenstein assertion is used.  The
existence of this effective different is not itself a contradiction.

### Completed base change and retained ideals

The reviewed localization identity
\[
 I_k=S\cap d^kB=\Gamma\bigl(Y,\mathcal O_Y(-k\,\operatorname{Ret}(d))\bigr)
\]
correctly imposes valuations only at retained height-one primes, with the
actual pullback multiplicities.  It is a divisorial/reflexive identity; at a
singular source point it must not be replaced by an ordinary principal power.

For a completed target local ring \(O=\mathbb C[[u,v]]\), finite flatness
makes \(S\otimes_R O\) the product of the completed local factors \(T_z\).
The factors are normal because the finite-type complex rings are excellent
and analytically normal.  Finite-module duals and the trace dual commute
with this flat completion, and the product decomposition gives
\[
 (S\otimes_R O)^\vee=\prod_zT_z^\vee,
 \qquad T_z\subseteq T_z^\vee.
\]
The last inclusion follows from integrality of the trace of multiplication by
an element of a finite free \(O\)-algebra.  Completion of the finite
reflexive retained ideal remains reflexive; equivalently, the argument only
needs the finitely generated valuation inequalities, which survive the flat
completion.  No infinite intersection is interchanged with completion.

### Theorem S: factorwise \(h_z\) and recombination

Let \(d=\text{unit}\cdot f g\) be a local partition into two nonempty sets of
analytic target branches.  Fix one factor \(T_z\).

* If \(z\in X\), every height-one prime through \(z\) is retained, so either
  \(f\) or \(g\) can be chosen as \(h_z\).
* If \(z\notin X\), C/126 gives exactly one missing analytic source branch
  through \(z\), with one image branch \(\beta\).  Choose \(h_z\) to be the
  part not containing \(\beta\).  Every height-one prime of \(T_z\) dividing
  \(h_z(F)\) is then retained: a missing such prime would be a second missing
  branch through \(z\), or would have a different image branch, both excluded
  by C/126.

For \(s\in I_kT_z\), at each height-one prime \(P\mid h_z(F)\),
\[
 v_P(s)\ge k v_P(d(F))\ge k v_P(h_z(F)).
\]
At all other height-one primes \(h_z(F)\) is a unit and \(s\) is integral.
Normality and the height-one intersection description therefore give
\(s/h_z(F)^k\in T_z\), hence
\[
 (I_k)_z\subset h_z(F)^kT_z\qquad(k\ge1).
\]
The choice of \(h_z\) is independent of \(k\).  In the product over \(z\),
put the quotient in the \(f^k\)-coefficient on factors choosing \(f\), and in
the \(g^k\)-coefficient on the remaining factors.  This yields
\[
 I_k(S\otimes_R O)\subset (f^k,g^k)(S\otimes_R O)
 \subset (f^k,g^k)(S\otimes_R O)^\vee.
\]
This is a genuine product-module/sheaf membership argument; it does not
require the \(h_z\)'s to glue to a global branch function.  Faithfully flat
completion detects the corresponding finite local containment.  Tangency,
higher contact, multiple global primes above one \(C_i\), and ramification
orders do not alter the valuation proof.

At a smooth normalizer point, the actual retained local equation \(c\)
contains every retained prime with its pullback multiplicity, so \(h_z(F)\mid
c\).  Hence for every centered valuation at which this expression is
available,
\[
 v(c)\ge v(h_z(F))\ge
 \min\{v(f(F)),v(g(F))\}.
\]
A positive deficit in the old valuative test is impossible on this
branch-separated class.  At a singular normalizer one should retain the
reflexive/divisorial statement and not invent a local equation \(c\).

### Exact redundancy/nonredundancy boundary for historical A tests

The following are rendered redundant as contradiction mechanisms whenever
their only input is the reviewed local all-\(k\) trace/codifferent test at a
C/126-separated finite multibranch value:

1. Every \(I_kS_{\mathrm{an}}\subset(f^k,g^k)S_{\mathrm{an}}^\vee\) test from
   the reviewed trace-ideal packet, for all \(k\), including its trace-image
   consequence.  Theorem S supplies the stronger inclusion before the
   codifferent is introduced.
2. The smooth-point valuation inequality and any proposed positive-deficit
   witness obtained solely by replacing the old \(e_i\) bookkeeping with the
   different/index \(J_i\) in those same containments.
3. Finite node/tangency/product controls whose alleged obstruction is only
   failure of one of these \(I_k\) memberships.  The cyclic one-axis control
   is compatible; the two-ramified-axes-missing mutation still fails the
   test, but it violates the C/126 separated-source premise and is not a
   Keller source.
4. The node germs in the R1 one-cusp packet, since they are covered by the
   same local branch separation.  The unibranch cusp germ has no two-part
   partition, so no A_k conclusion is available there.

The following are **not** rendered redundant:

* generic smooth/unibranch source-pole regularity and any coordinate-trace
  test at a one-prime divisor;
* Theorem P/T's two prescribed coordinate traces, the earlier
  \(2(\mu-1)\)-trace/Newton detector, or any other regularity assertion not
  derived from \(I_k\) membership;
* C0's global additive trace image and the trace-zero kernel classes.  The
  theorem does not make the trace image a ring and does not supply a closed
  trace-zero polynomial lift;
* infinity, global coefficient, source-volume, and other constraints not
  implied by the displayed finite local containment;
* a proposed test requiring one globally selected \(h\), or an
  analytic-to-algebraic branch-function adapter.  Theorem S proves the local
  sheaf test, not such a global branch selection.

Thus the exact remaining A implication is a source-global regularity or
infinity/trace relation independent of the saturated all-\(k\) containments;
the different dictionary alone supplies no contradiction.

### FIRST BAD BRIDGE A

None inside Proposition D or Theorem S under the stated C/126, finite-flat,
normality, and retained-ideal hypotheses. The only necessary qualification
is that the packet's one-sentence reflexive-completion claim should be read
via flat completion and double-dual base change; it is not an ordinary-power
claim. No JC2 promotion follows.

### CONDITIONAL SUFFIX THAT SURVIVES A

Proposition D, the exact divisorial/reflexive retained ideal, completed
factorwise saturation, and the local-to-global sheaf membership all survive.
The resulting conclusion is negative information: the reviewed A_k family
cannot force a positive deficit on the C/126-separated class.

## B. Theorem P, Theorem T, and the one-prime sector

**VERDICT B: REPAIR (scoped).**  Theorems P and T themselves are correct at
their stated hypotheses.  One advertised residue-degree control is not
source-faithful over the actual complex generic residue field and needs the
exact replacement below; this does not affect the pole theorem.

### Artin fibre trace formula

Let \(O\) be a complete equicharacteristic-zero DVR, \(T/O\) a finite DVR
extension with ramification \(a\) and residue extension \(l/k\) of degree
\(f\).  The filtration of \(T/uT\) by powers of its maximal ideal has \(a\)
successive one-dimensional \(l\)-layers.  Multiplication by \(b\in T\) acts
on each layer by \(\bar b\), so reduction of the finite-free algebra trace is
\[
 \operatorname{Tr}_{\operatorname{Frac}T/\operatorname{Frac}O}(b)\bmod u
   =a\operatorname{Tr}_{l/k}(\bar b).
\]
This includes unramified factors (\(a=1\)) and does not require a Kummer
coordinate.  It is the correct formula used by Theorem P.

### Theorem P: strict dominant slope

After completing the target DVR, the field trace is the sum of the traces on
all local factors.  Let factor 0 have \(f_0=1\), \(w_0(z)=-m<0\), and
ramification \(a=a_0\).  Put \(g=\gcd(a,m)\) and \(n=a/g\).  Then
\[
 b=u^{m/g}z^n
\]
is a unit in factor 0.  If every other factor has strictly smaller positive
pole slope, then \(b\) has strictly positive valuation in every other factor,
including factors where \(z\) is also polar.  The Artin formula gives a
nonzero residue \(a\bar b\) in factor 0 and zero residues elsewhere.  Thus
\[
 \operatorname{ord}_u\operatorname{Tr}(z^{a/g})=-m/g.
\]
Repeating the same argument with \(u^mz^a\) gives
\[
 \operatorname{ord}_u\operatorname{Tr}(z^a)=-m.
\]
The strict inequality is exactly what prevents another factor from
contributing at the same leading order; residue degree one is exactly what
prevents the dominant residue from having trace zero.  The statement is about
the total trace, not an individual branch trace.  The earlier-moment control is
also correctly limited: lower moments may have poles or may cancel, as in the
packet's \(a=3,z=t^{-2}+t^{-1}\) example.

### Theorem T: regularity at all height-one primes and \(S=B\)

Assume there is exactly one missing height-one prime \(M\), with image \(C\),
residue degree one, and normal index \(a\).  If \(x\) has a pole at \(M\), all
other factors over \(C\) are retained and hence have nonnegative \(x\)-value.
Therefore \(M\) is the unique strict dominant positive-pole factor for \(x\),
and Theorem P gives a pole of \(\operatorname{Tr}(x^a)\), contradicting its
regularity at the generic point of \(C\).  The same applies to \(y\).  At every
other height-one prime of \(Y\), the generic point lies in the original open
source and \(x,y\) are regular.  Normality then gives \(x,y\in S\).

Since \(S\subset B=\mathbb C[x,y]\) by integral closedness of \(B\), while
\(B=R[x,y]\subset S\), one gets \(S=B\).  The map is finite; the unit Keller
Jacobian makes it finite etale.  Its complex analytic realization is a
connected finite covering of simply connected \(\mathbb C^2\), hence has one
sheet, and the finite birational map to the normal target is an isomorphism.
This supplies all four polynomial inverse identities.

The phrase “regular at the generic point of \(C\)” is sufficient for the
one-prime proof: regularity at the other height-one primes is supplied by the
original polynomial open, not by an unproved trace theorem.  It is not a
claim that the two traces are regular for an arbitrary Keller map.

### Conditional C/R1 application

The R1 source-equality packet is still author-level.  Under its exact scope
—complete irreducible \(D\), at least one ordinary node, exactly one other
unibranch multiplicity-two point, and its cited actual-source/C/126 and
source-fibre inputs—the equality calculation gives
\[
 d=e,\qquad \mu=2e,\qquad c=1,\qquad J=e-1,
\]
where \(c=\sum f_j\).  Thus there is exactly one missing prime, its residue
degree is one, and its normal index is \(a=e=\mu/2\).  Conditional on that
source-equality proof and its independent review, Theorem T reduces the A
terminal condition on this sector to regularity of
\[
 \operatorname{Tr}(x^e),\qquad \operatorname{Tr}(y^e)
\]
at the generic point of the complete irreducible \(C\).  No global Galois
assumption, cusp cap, or further permutation enumeration is needed for this
**conditional algebraic reduction**.  It is not an exclusion of the R1
sector: the two regularity statements are not proved here, and the source
equality packet's remaining cap/corner/global realization obligations stay
open.

### Controls and exact scope repairs

The controls audit as follows.

* The Kummer cancellation \(u=t^a,z=t^{-1}\) is correct:
  \(\operatorname{Tr}(z^j)=0\) for \(1\le j<a\), while
  \(\operatorname{Tr}(z^a)=a/u\).  The prescribed exponent cannot be lowered
  uniformly.
* The residue-degree control is misstated for the literal complex-plane
  setting.  If the generic residue field is \(k=\mathbb C(C_i)\), then
  \(\sqrt2\in\mathbb C\subset k\), so \(k(\sqrt2)=k\), not a degree-two
  residue extension.  The exact repair is to take, for example, a component
  with \(k=\mathbb C(s)\), choose the nonsquare \(h=s\), put
  \(l=k(\alpha)\) with \(\alpha^2=h\), and use \(z=\alpha/u\).  Then
  \(\operatorname{Tr}(z)=0\) but
  \(\operatorname{Tr}(z^2)=2h/u^2\ne0\).  The abstract Artin warning and
  Theorem P are unchanged.
* The tied-factor control \(u=t_1^2=-t_2^2\) is correct: equal dominant
  slopes can cancel in the total second moment, while the fourth moment
  detects the pole.  Strict dominance is therefore necessary.
* The earlier-pole control \(u=t^3,z=t^{-2}+t^{-1}\) is correct:
  \(\operatorname{Tr}(z^2)=6/u\), even though the exact detecting exponent in
  Theorem P is \(3\).
* The rational exact-volume family has Jacobian one and
  \(\operatorname{Tr}(x^a)=-1/P\), but its source is
  \(\mathbb G_m\times\mathbb A^1\), not the whole polynomial plane.  It is a
  valid localization control and not a JC2 counterexample.
* The symbolic-versus-ordinary-power, two-missing-axis, one-cycle, and
  Kummer all-\(k\) controls are consistent with their stated non-Keller or
  local scopes.  None certifies a universal source theorem.

The replayed checker exercises these finite controls, including the source
shears, but its assertions are symbolic finite tests and do not test the
global trace-regularity implication.

### Source-coordinate shear caveat

If \(x\) has pole order \(m>0\) at \(M\), the legal source automorphism
\[
 x'=x,\qquad y'=y+x^N
\]
preserves the source polynomial ring, the Keller Jacobian, the target
subalgebra \(R\), the normalization, \(a,f,e,J\), and \(\mu\).  For
\(Nm>-\!w_M(y)\), \(w_M(y')=-Nm\); retained factors remain regular.  Theorem
P consequently gives
\[
 \operatorname{ord}_C\operatorname{Tr}((y')^a)=-Nm.
\]
Thus the C ramification/different ledger cannot furnish a coordinate-free
upper bound on the pole order of these specific coordinate traces.  This is
an exact transformation warning, not a counterexample: if Theorem T's trace
regularity hypotheses held for the sheared coordinates, it would still force
automorphy.

### FIRST BAD BRIDGE B

The first defect in the reviewed B scope is the \(\sqrt2\) residue-degree
control as a purported characteristic-zero complex generic-residue example;
the replacement \(\alpha^2=s\) above repairs it.  After that repair there is
no unsupported bridge in Artin P or the conditional T argument.

The first *live* mathematical implication needed for Route A is instead
\[
\text{actual one-missing-prime, }f=1\text{ Keller source}
\Longrightarrow
\operatorname{Tr}(x^a),\operatorname{Tr}(y^a)\text{ regular at }C,
\]
which is not proved by this packet or by C0.  Theorems P/T do not treat tied
dominant factors, residue degree \(f>1\), or multiple missing-prime
configurations.

### CONDITIONAL SUFFIX THAT SURVIVES B

The Artin fibre formula, strict-dominant-pole theorem, and finite-etale/
degree-one consumer survive with the repaired residue-degree control.  The
R1 consequence survives only as the stated conditional reduction to two
regularity tests.  No JC2 promotion, universal trace regularity, or exclusion
of the remaining missing-prime sectors is justified.

## Final non-claims and reopening conditions

The audited material does not prove unrestricted JC2, does not turn a finite
control into a source realization, and does not make a local analytic branch
factor an element of the original rational function field without an adapter.
Reopen A if a consumer drops the C/126 full-boundary hypotheses, replaces the
actual retained ideal by an ordinary power or guessed divisor, or demands a
global branch selection.  Reopen B if a consumer invokes P without strict
dominance/residue-one, uses the unrepaired constant residue example, or treats
Theorem T's conditional trace regularity as established.
