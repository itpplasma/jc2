# ADM-singular-residue: admission theorems for the singular / higher-residue complements

22 September 2026. Fable/Claude worker (Opus 5), PLAN item P2-SQ (Fable
half: exact admission statements). AUTHOR level; nothing promoted; no file
outside this directory touched; no git write command used.

## Files

| File | Content |
|---|---|
| `01-target-and-bridge.md` | EXACT TARGET, FIRST UNSUPPORTED BRIDGE, falsification plan, import table |
| `02-result.md` | Theorems A (residue degree), B (singular `Y_j` chart admission), C (several primes, reducible `D`), D (smooth-point local admission, index 2--3 exact), controls, RED list, SCOPE/CONSUMER/MUTATION/RESIDUAL/NON-CLAIMS |
| `check_controls.py` | sympy: chart arithmetic checks; five explicit non-Keller controls A--E (nonproper set, `Pi` polynomial, `alpha`, `f`, `mu`, `g`, invariance) |
| `local_admission.py` | Sage library: exact recursion oracle for smooth-point admissibility of `(a,b,alpha)`; explicit germ checks |
| `receipt.txt` | exact commands, environment, full outputs, script hashes |

## Provenance

* Live `main` at start and at writing: `712cac157cef9397eb4439c141eb3b1bd7db293c`
  (`git rev-parse HEAD`, read-only). Working tree had unrelated modified and
  untracked files from other owners; none were read for this packet except
  as listed below, none were edited.
* Consumed blobs (`git rev-parse HEAD:<path>`, read-only):

```
ee7313cd1d7a4da094d91d0278128519ec0edad7 C/126-luna-review-t123-branch-separation.md
6b172e8fac3217a752b022708681d8a88e5a352f C/201-actual-keller-source-interface.md
e6c763738a67c59bb47d75887cf32fa24b9e2dea C/202-luna-review-actual-keller-source.md
6d8ba2ebfdd08db469711d486472bdcf0fb975b1 C/291-intersecting-union-section5-repair.md
e02df786190d897e5906609113822c9fb9f617cc C/292-luna-review-intersecting-union-section5-repair.md
24c463620b20a35b297c4cc26b86df91350c8a13 C/299-luna-review-immersed-source-extension.md
72afc79a8156e14bacf812cb9314b1f71faa94a1 R1-TUBE/review-source-index-663c97d4/review.md
625c2d0cb3dca1930a5a9a20cde335d18edfed11 INFINITY-CORE/hb-universal-87a96fd9-astra/proof.md
176a1bd085b1a8bcd1826bdb8274f2277c204f00 INFINITY-CORE/review-hb-residue-c4eafdcd/review.md
573706a21bfc5f6e89ec652bebf0b94db2ff3a23 R1-embedding-E-in-Y/02-result.md
fb0ee7cd5d8c1670edfdd0b1f1a8243933527d65 R1-embedding-E-in-Y/review-fable-chart-normal-form-20260921.md
9137717cd8ff428bff3d9de1b8a032a1e022c0e5 R1-TUBE/review-global-line-51b82ecf/review.md
acc3674bdce721b40bf807d64652a43c1327c39b research/literature/bgv-2026-endomorphisms-dossier.md
dbd4723bc9a3b849b583f43c12d10ce4f2502c2a docs/literature-statements.yaml
c0324b290859ba0d8cfe43e72a3001b3a098d682 docs/ramification-controls-normalization-singularities.md
bf2b2baa93341a3f914b6ff464f985256e5fcd2e docs/proof-graph.yaml
70ebe80e8765c193ac5742a848189fdd566ae7e5 PLAN.md
```

* Primary literature read by this worker: BGV arXiv:2609.05746v1, printed
  pp. 52--54 (Theorem 11.2 statement and the proof of (1)--(7)), through
  `helpy_pdf` text mode; nothing else from the PDF.
* Script hashes: in `receipt.txt`.

## Handoff

    LIVE SHA: 712cac157cef9397eb4439c141eb3b1bd7db293c (main, unchanged during the work)
    TARGET: Admission theorem for the three RED complements of the reviewed smooth/residue-one/
      one-prime closures: exact necessary conditions for f_j>=2, for singular Y_j=X u M_j, and for
      several primes / reducible D, with the Keller input of each condition located by a control,
      and the smallest surviving numerical instances.
    STATUS: AUTHOR-PROOF for Theorems A, B, C, D (index 2 and 3); computational evidence for index
      4--5; no Keller source excluded; parameter subsectors emptied (see RESIDUAL); frozen for review.
    NEW RESULT:
      A: f_j>=2 forces alpha_j>=2 and a singular branch; all branch points of h_j:A^1->A^1 lie under
         singular branches; one singular branch => h_j is a pure power (A2).
      B: chart Y(q,q+e,beta) extends to singular Y_j: Sing iff g:=gcd(q,{n-k:b_k!=0})>=2; then one
         point, type 1/g(1,-e mod g) at (c,u)=(0,0); primitivity gcd(q,n,{k})=1; g | q and every
         pole order; all exponents k == e (mod g); gcd(g,e)=1; 2<=g<=e-1 (so alpha_j=2 => smooth);
         z_s under a singular branch (one-bad: under the bad branch); cover germ has Jac=-kappa q u^{e-1}.
      C: reducible-D ledger mu-1=sum_i[(I_i+1)J_i+k_i]-B and pointwise (P'); with Chau: irreducible D
         has a multibranch point, hence is one-bad type (k=1,f=1) or every multibranch point has
         I_out>=b_y>=2.
      D: smooth-point local admission via the Jacobian jet recursion: index 2 <=> branch (m,m+1),
         f_z=1; index 3 <=> (a,b) in {(3,4)}u{(a,2a+1)}u{(a,2a-2):a>=4}, so f_z<=2, f_z=2 only over
         (m,2m-1); at e=3,g=2 the singular point sits over (m,2m-1) with f_{z_s}=1. Explicit germs.
    FIRST OPEN IMPLICATION: existence of a GLOBAL Keller map in any survivor; locally, for S2, a
      G_0-invariant index-3 germ over (2,3) with local orbit size 5 (b_{z_s}=0), which the exhibited
      germ (|O|=4) does not supply.
    DOWNSTREAM CONSUMER: P0-CV coverage (residual table lines "residue degree >1 / singular Y /
      multiple primes" -> S1,S2,S3 with predicates); P2-SQ (singular model = Y(q,q+e,beta)/(Z/g));
      C_20260921_HB_RESIDUE_BRANCH_GATE (reducible extension (G'),(P'), Chau composition C4);
      review-global-line one-bad reduction (singular analogue B5+D2).
    EXACT CONTROLS: non-Keller A (f=2 over smooth curve, Y smooth), B (A_1 point over smooth curve,
      gcd(g,alpha)=2), C (A_1 over the (2,3) cusp satisfying every B/D condition), D (g=alpha=2),
      E (=F_2 calibration); chart-data table with the non-primitive (4,6,w^2); random-invariant
      Jacobian coefficient check; explicit germs with exact Jacobians; Groebner oracle refutations
      (e.g. (2,3) and (6,9) at index 3, (4,6) at index 2).
    RESIDUAL CLASS: S1 [1;alpha>=3;f>=2;1; irreducible D, multibranch point with I_out>=b_y,
      D-admissible branch points], smallest node+(2,3)+(2,5), 12<=mu<=14;
      S2 [1;alpha>=3;f;2<=g<=alpha-1,gcd(g,alpha)=1,g|pole orders; z_s under singular branch],
      smallest node+(2,3), alpha=3,g=2,f=1, mu=6, |O_{z_s}|=5;
      S3 k>=2 minus the reviewed two-prime class: irreducible smallest k=3, alpha=(2,2,2), mu=3I+7-B,
      I>=2; reducible smallest two smooth curves meeting twice, alpha=(2,2) or (3,1), mu=5.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/ADM-singular-residue/
      {01-target-and-bridge.md, 02-result.md, check_controls.py, local_admission.py, receipt.txt, README.md}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna on 02-result.md Sections 3--5: (1) B0's chart for singular Y_j
      (BGV (3.a) + A.2 mechanism without smoothness), B1 primitivity/faithfulness, B3(iv) monomial
      bound; (2) D1--D2 hand proofs against the oracle; (3) Lemma 0.1 and (G'),(P') at reducible-D
      scope; (4) the C4 composition with the registered Chau theorem. Hostile variants requested:
      non-primitive chart data, beta with exponents k>=n, branches with several Puiseux pairs.
