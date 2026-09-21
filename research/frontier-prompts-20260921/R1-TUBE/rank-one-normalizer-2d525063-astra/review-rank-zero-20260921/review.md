# Independent proof audit: rank-zero forcing and end factorization

## Freeze and review boundary

I audited the exact live packet
research/frontier-prompts-20260921/R1-TUBE/rank-one-normalizer-2d525063-astra/.
The freeze is:

~~~text
HEAD          373150500162856733f217bf215f7583f6412998
packet commit a075429e214779cb4b321a74543b75c31c3682d5
source pin    2d525063323e0bcad4d0732659e823b4345528fa
patch base    c4e852eb1b3a4ac2daa65fd0e434fe6979ea9c79
~~~

The packet files were unchanged during this review. Direct SHA-256 hashes at
the freeze are:

~~~text
README.md       ac279dded8aef9603a6e598ceb7574a16e6d4801ae2e442196ed73fbe3f921ce
check_rank_one.py
                aee774eae2e9adf67380aec83fc494aeaa5cb69764c3a918bb005cb88793f2fc
checkpoint.md   a26cc985041b9b84ad74ec041237856c01c7b14b8670a3bb5126e906aad5d746
checks.json     09a1a913d9417670da6348e4eb0189e1f85aa02f288197c6aee7fd4f18907451
dependencies.json
                39240b3bb1df76a485c51510d8b28e63e5f6cc76032a3f01f0037f5562d447bd
execution.md    b80109f47668b6ceee5f7916c1bc41e061184f6c3bc772830b3e709ea8d5fe42
git-access.txt  987933dd0b7269ac4b1e02153ba559147334af6c23ef110ec18cde0b88e4378d
integration.md  b736c2bf3745e253ddecc4ef364817db250ad29686f61e3c6da568e7212696c0
manifest.json   abf48818ff9ef64008f3c5fdb99cfecf960154bc7249877536faa8f9d5359b02
proof.md        9666b2d088ef6903f2644930c4c1644884129c67079f2daf189d212cbd85c522
push-record.md  8a9bfdfaf92028e7874dc37ba4ffa5b65b8e5c508f6c75bd4fa7f14a62df9db3
references.md   d881e268c8e7a5cef1e78f4452b6f3d190699ab4f47d5f51198fb4ded12356d6
requirements.txt
                e8b7cdfe81b73c73e3aaa97a6a556b2f868cafa7db51063447650872f3c6d6a8
review-request.md
                dfa7cffd6351acad3237972360723cb0e3ee6ade393d72229a7705d45a7cd405
run.log         09a1a913d9417670da6348e4eb0189e1f85aa02f2881976c3aee7fd4f18907451
~~~

The seven declared dependency blobs all matched their live files. I read
AGENTS.md, PLAN.md, docs/agent/research-workflow.md, the selected R1
proof-context slices, the packet proof, and each claimed load-bearing parent at
its recorded live blob. The scope is the packet's H1--H3 theorem, its
rank-zero/rank-one local calculation, the retained-deck replacement for SP4,
the genus/cap composition, the rank-free end consequence, and the all-index
rank-zero control. This is not a review of unrestricted JC2 or a new source
construction.

## Verdict summary

| claim | verdict | exact boundary |
|---|---|---|
| Packet integrity manifest | INVALID | manifest.json is not valid JSON: line 60 contains the literal ",+      "bytes" token. Its declared checkpoint SHA c0d05b... differs from the live checkpoint SHA above. Direct hashes, not the manifest, are used here. |
| Actual-source adapter | PASS-WITH-SCOPE | C/201--202 supplies the finite normalization, open source, no isolated omissions, actual labels, full SNC source boundary and S3 plumbing required by C/126/C31/C287. It must remain explicit in the consumer. |
| §1 source indices and Euler identity | PASS-WITH-SCOPE | The inherited source-index review passes the actual-source formulas, including unramified missing cycles, repeated branch occurrences, and common connector labels. |
| §1 retained-deck fibre triviality | REPAIR | The surjective map is the outer exterior inclusion pi_1(E) -> G, not the cyclic fibre loop's inclusion. The proof also needs fixed-set/local-orbit invariance and the degree identification stated explicitly. The retained-Euler argument itself is sound. |
| §2 rank-one full-germ lemma | PASS-WITH-SCOPE for the local formula; REPAIR for its b_z=0 source-index use | The coordinate choice, Jacobian divisor, integrated exponent, and delta determinant are valid. To infer b_z=0, identify the local degree ell_z with |O_z| and the restricted meridian index with e-1. |
| §3 genus bound | PASS-WITH-SCOPE after the §2 adapter | M -> C^nu is finite degree one between normal affine lines, hence an isomorphism; this gives one missing point per branch occurrence. The finite/contact and infinity delta accounting is correct. |
| §4 cap transfer and §5 cone arithmetic | PASS-WITH-SCOPE conditional on the repaired fibre conclusion and actual cap contract | The parent marked-cap review passes at SP1--SP4. The new retained-Euler lemma supplies the only SP4 use (trivial regular-fibre action); the relative collar, source disk surgery, and S3 boundary still require the C/201--202/C126 compactification adapter. The degree-free arithmetic and both placements check out. |
| §5.5 rank-free factorization | PASS-WITH-SCOPE | No H3 is used after the retained-Euler/cap input: e=2AB-A-B-1, 2e+3=(2A-1)(2B-1), and the two degree families are necessary data only. |
| §6 all-index rank-zero control | PASS | The polynomial family is finite of degree 3k, has Jacobian -3k y^(2k-1)/2, smooth sole ramification line of index 2k, rank zero at the origin, local length 3k, cusp delta 1, and surplus k-1. It is explicitly non-Keller and not a source counterexample. |
| Theorem RZ as frozen | REPAIR | After the two local wording/source adapters below, the central composition excludes exactly H1--H3. It does not close all R1 or JC2. |

The packet therefore removes the rank-one sub-sector of the smooth,
one-prime, residue-one, coprime actual-source stratum, conditional on the
actual-source/cap hypotheses. It does not remove the live rank-zero residual,
nor multiple primes, higher residue degree, singular normalizer, reducible
support, special infinity, or general R1.

## First bad bridge and exact repairs

The first bad bridge is in proof.md lines 81--82:

~~~text
The loop h_t ... Its inclusion into G=pi_1(A2 minus C) is surjective.
Therefore z=rho(h_t) is central ...
~~~

A loop inclusion cannot be the asserted surjection in a nonabelian torus
knot exterior. The exact statement already proved in the imported cap packet
is instead that the outer/link exterior E maps surjectively:
pi_1(E) -> pi_1(A2 minus C).
The regular Seifert fibre is central in pi_1(E), so its image z is central in
the global complement image. This is a wording/variance repair, not a new
hypothesis.

The retained-Euler replacement should then be stated as follows. In the
one-prime residue-one situation, let R=Fix(rho(sigma)) be the actual generic
retained set. The central z preserves R. For every branch connector,
R_beta=Fix(rho(sigma_beta)), and centrality preserves R_beta and the common
local fixed set F_y=intersection_beta R_beta. If o=ord(z), transitivity
implies every z-orbit has length o. Hence o divides

~~~text
mu, d=|R|, e=|Omega minus R|, n_y=|F_y|,
Delta_y=mu-b_y e-n_y.
~~~

The reviewed source identity mu-1=e+sum_y Delta_y then gives o|1, so z=1.
This uses the actual tube/connector frame; centrality is not being used to
preserve an arbitrary selected subset.

The second exact repair is at proof.md lines 167--170. C/126's local-orbit
construction identifies O_z with the connected component of the finite cover
over a punctured target ball corresponding to z. Therefore |O_z|=ell_z,
the local finite degree. With one global missing e-cycle, the branch meridian's
restriction to the orbit containing its missing point has index j_z=e-1:
its e-cycle is contained in that invariant orbit, and there are no other
moved cycles. Thus the formula actually used is

~~~text
b_z = m(e-1)-|O_z|+1
    = m(e-1)-ell_z+1 = 0.
~~~

This is the missing local source-to-action adapter. It is not an inference
from an abstract cycle type alone; it uses the actual finite local cover.

For completeness, the simultaneous-coordinate step in §2 is valid after one
sentence of justification. If T_beta is the branch tangent and
L=d pi_z(T_zY) is the nonzero rank-one image line, choose U outside the two
annihilator hyperplanes. Then ord_beta U=m and d(U composed with pi)_z is
nonzero, so u=U composed with pi=z^m on M is a valid local normal form.

The cap replacement has a separate exact scope repair. Inspection of the
marked-cap candidate and review shows SP4 is used to prove trivial regular-
fibre monodromy; the moving-disk isotopy, logarithmic collar, normal disk
surgery, and slope use the smooth one-prime compactification and that fibre
conclusion. After the retained-deck lemma supplies rho(h_t)=1, carry
C/201--202's source boundary and C/126's one-attachment and branch-separation
hypotheses explicitly. Do not write that H1--H2 are an abstract cap passport.

## Reconstruction of the local and genus argument

At a rank-one point, the two linear conditions on U above are compatible. In
source coordinates u=U composed with pi, M=(u-z^m), and the target volume
divisor is exactly (e-1)M, so

~~~text
Q_z=(u-z^m)^(e-1) A(u,z),   A(0,0) != 0.
~~~

Integrating at fixed u=t^m gives a second branch coordinate of order
n=m(e-1)+1 with nonzero leading coefficient. Since gcd(m,n)=1, the branch has
delta=m(m-1)(e-1)/2. The DVR determinant calculation is valid: residues
i n modulo m are distinct, so the lowest determinant term cannot cancel;
higher unit coefficients have strictly larger valuation. The local finite
degree is the same n, and the repaired orbit adapter makes the source surplus
zero.

Because M -> C^nu is finite degree one between normal affine lines, it is an
isomorphism. Thus every analytic branch occurrence has exactly one missing
point, t_beta=c=1, and L_beta=0. The reviewed source identity gives

~~~text
d-1 = I(e-1).
~~~

The branch deltas plus nonnegative pairwise contact lengths give
delta_fin >= d-1. At infinity the projective branch has orders s-r,s, so
delta_infinity=(s-r-1)(s-1)/2, while p_a=(s-1)(s-2)/2. Therefore

~~~text
delta_fin=(r-1)(s-1)/2,
mu <= e+1+(r-1)(s-1)/2.
~~~

No contact-order bound is being smuggled in: contact contributes to total
plane delta but not to I=sum(m_beta-1).

## End calculation and factorization audit

Let L0=r+s, d=mu-e, and let A_i be the genuine inherited cone orders.
With trivial fibre monodromy there are exactly d+1 boundary tori. The actual
cap gives ea=L0-1. The integral Seifert presentation and orbifold covering
Euler equation give

~~~text
E_fill = mu/(rs)-1/a,
L0 E_fill = 1-t+sum_i 1/A_i-1/a,
L0 = |a prod_i A_i (1-t+sum_i 1/A_i-1/a)|.
~~~

The base of an S3 Seifert filling has genus zero and at most two genuine
cones; if two remain, gcd(A,B)=1. The inequalities a,A_i<L0 exclude a>1,
then a=1 and t=2 are forced. Hence

~~~text
L0=2AB-A-B,
e=L0-1,
E_fill=-1/(AB).
~~~

If one lift lies over each target cone, the degree equation and coprimality
force

~~~text
{r,s}={A(B-1), B(A-1)},
mu=(A-1)(B-1)(AB-1).
~~~

The source bound is 2mu <= rs+L0+1. Its difference is
T=(AB-2)(A-1)(B-1)-(2AB-A-B)-1. For A=2,
T=(2B-1)(B-3); for A>=3 the displayed lower bound in §5 is positive. The
only equality is {A,B}={2,3}, giving (r,s,mu,e)=(3,4,10,6), but
d-1=I(e-1) would be 3=5I.

If both lifts lie over the same target cone, then

~~~text
{r,s}={AB-A-B, AB},
mu=(AB-A-B)(AB-1),
T=(AB-3)(AB-A-B)-AB-1 > 0.
~~~

The case splits A=2 and A>=3 establish this for all coprime A,B>=2 with
AB-A-B>=2. These are symbolic all-parameter inequalities, not a bounded
enumeration.

Dropping H3 leaves the cap/end equations and placement classification, hence
e=2AB-A-B-1 and 2e+3=(2A-1)(2B-1), but not the genus contradiction. This is
a necessary passport, not a realized source or a converse.

## Independent exact oracle and controls

I wrote independent_oracle.py in this review directory without importing the
packet checker. It uses exact integer/Fraction arithmetic and independently
checks 110 rank-one germs (1<=m<=10, 2<=e<=12), 20 positive contact
lengths, both cone placements in a finite parameter box, the symbolic
exceptional row (3,4;10,6), the cap identities, rank-zero controls for
2<=k<=15, and semiregular central cycles.

Baseline:

~~~text
python3 review-rank-zero-20260921/independent_oracle.py
{'status': 'PASS', 'checks': 4616, 'mutation': 'none'}
~~~

Oracle SHA-256:
8d4b12298904f27954ceef8bae8c5a0f5d28fedd1b50e67d0264296dc1a44d8b

Each deliberate mutation failed an exact check:

~~~text
local-exponent      integrated rank-one exponent
delta-factor        branch delta against exact semigroup gaps
omit-contact        smooth-branch contact length
boundary-count      orbifold covering Euler equation
cap-sign            degree-free signed cap identity
discard-exception   retain the unique equality exception
erase-integrality   integer intrinsic excess at exception
rank-zero-as-one    local fibre length 3k
wrong-normal-index  rank-zero control Jacobian and normal index
central-subset      centrality alone does not preserve a selected subset
~~~

The packet checker also passes the current live bytes with
python3 check_rank_one.py --no-mutations and reports status PASS. Neither
checker certifies the actual source/collar/cap adapter or universal coverage;
the independent oracle is only behavioral evidence for the displayed exact
arithmetic.

## Required audit fields

VERDICT: REPAIR for Theorem RZ at the stated H1--H3 actual-source scope;
INVALID for the packet's manifest as an integrity receipt.

REVIEWED SCOPE: The exact packet proof §§0--7; actual source-index interfaces
C/126/C31/C287 and C/201--202; the marked-cap review and repair; the
degree-free filling arithmetic; and the all-k rank-zero control.

FIRST BAD BRIDGE: proof.md:81--82, where the cyclic fibre loop is called
surjective into the global complement. The correct surjection is from the
outer exterior group. The next omitted bridge is the identification
|O_z|=ell_z and j_z=e-1 at proof.md:167--170.

EVIDENCE: Frozen HEAD and direct file hashes above; all seven declared parent
blobs match; source-index and cap/filling reviews were read at scope; the
independent exact oracle passes 4,616 checks and detects all ten mutations; the
packet checker passes its finite checks. The manifest is syntactically broken
and is not used as evidence.

REPLACEMENT ARGUMENT: State the outer-exterior surjection, prove the
retained-deck lemma by central semiregularity and the reviewed source Euler
identity, state the local finite-degree/orbit adapter, and carry
C/201--202/C126 as explicit actual-source hypotheses when consuming the cap.
These are exact repairs under the packet's original-source hypotheses; they do
not strengthen the mathematical stratum.

CONDITIONAL SUFFIX THAT SURVIVES: After those repairs, H1--H3 are
incompatible. Without H3, the necessary end factorization and two degree
families survive. The rank-zero polynomial family survives as a non-Keller
control. The next genuine source implication is to exclude or control
rank-zero points on the same actual missing prime.

UNNECESSARY DEPENDENCIES: No retained-embedding packet, I=2 conductor packet,
low-index enumeration, or abstract permutation passport is needed for this
rank-one composition. Keep the C/126/C31/C287 source identity and the actual
C/201--202 boundary adapter; do not import their downstream R1 consumers.

NON-CLAIMS: No universal R1 closure; no claim that H2/H3 hold for every
Keller source; no rank-zero exclusion; no multiple-prime, higher-residue,
singular-normalizer, reducible-support, special-infinity, or JC2 theorem; no
polynomial counterexample; no promotion of the malformed manifest.

REOPENING CONDITION: Reopen if the author removes the explicit actual-source
interface, replaces the outer-exterior surjection by a selected loop, or
applies the cap without the fibre-triviality and one-attachment hypotheses.
A rank-zero continuation needs a new source-global invariant; the finite
control here supplies none.
