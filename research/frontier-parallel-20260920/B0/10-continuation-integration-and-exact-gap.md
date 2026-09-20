# B0 continuation — source adapters proved; exact annihilation remains open

20 September 2026. **All new mathematics is AUTHOR-PROOF, pending fresh Luna review. B0 remains OPEN.** No full JC2 proof, polynomial Keller counterexample, or execution/review PASS is claimed.

Pre-write live main: `1301534c0c05c21ef4069a14b618a2baed319dfa`. The comparison from `5455817afd53d44a90f2d570f4c7abb1c32de3f0` adds our note 09 and unrelated C0/E packets. No concurrent B0 mathematical dependency changed. Shared dashboards and other lanes were not edited.

## 1. Actual mathematical continuation

The attempt to extend note 04's triangular Euler residue contradiction to arbitrary two-variable fields failed at an exact boundary: the vector field in note 09, equation (15), has constant positive divergence, one finite zero with the required positive eigenvalues, and a NONZERO finite reciprocal-determinant sum. A missing two-variable boundary term cannot be discarded.

The mechanism was changed, not repeated. The canonical polynomial S defined by

    dS=rP dQ-sQ dP-(r+s)x dy

now has two independently written author-level source adapters:

1. **Polynomial adapter:** S in C[P,Q] gives an explicit complementary target generator and ALL FOUR inverse identities by the coefficient gcd of a pulled-back one-form (note 07).
2. **Field adapter:** C(P,Q,S)=C(x,y) for EVERY polynomial Keller pair; x,y are rationally reconstructed through source-Euler coefficient projectors and the actual x=0 Jacobian row (note 08).

These are not assertions that S belongs to C[P,Q]. The field adapter makes S a primitive element of degree mu, which can still exceed one.

The remaining membership question also has an exact finite spectral test (note 09), and the same full Euler equations give a new potential-period restriction plus an all-degree finite-orbit normal-form exclusion. None of these facts supplies the missing universal vanishing.

## 2. Delivered files and exact commits

All paths below are relative to `research/frontier-parallel-20260920/B0/`.

| File | Commit | Verified blob |
|---|---|---|
| `06-complete-source-target-degree-barrier.md` | `dec41ba71e26579dd005ded3639607fa19f90c8e` | `998df4418249d49dae01a9508c6d1de8d1cdac2d` |
| `07-potential-membership-and-spectral-source-adapter.md` — initial | `1e2a15c0f8b51256f338edbd00ea5847c38d41d3` | `84431b624050e4751f0c997bc72a65a344e0f70e` |
| `07-potential-membership-and-spectral-source-adapter.md` — corrected shear control | `91662c538a062a749747aa0a548cb24d7e459967` | `323e8f655c116bc8022f47f75964a8afd85354ec` |
| `08-canonical-potential-primitive-element.md` | `64d33aaa40b2cec1c32ce92a9f84aa428a031df7` | `e602832d2688a5d919011b02513b631db7c9cea6` |
| `09-finite-spectral-test-and-potential-symmetries.md` | `ac6682d9a1cdaefa5a0ee6b16e70b42769c9c9cb` | `aa1ce57d5f85f37297ebc9a3030b3cb5a0ca3423` |

Every listed write was verified through a subsequent remote file read. The note-07 correction changes only the explicit shear-control coefficient and its worked reconstruction: r(N-1)/(N+1) was wrong; the correct coefficient is (rN-s)/(N+1). It changes neither the theorem nor its proof. No false symbolic-execution claim is attached to that correction.

## 3. The exact remaining red implication

First center the target at the image of the ORIGINAL source origin:

    P_bar=P-P(0,0), Q_bar=Q-Q(0,0).

This preserves the literal RNS rectangles, r,s,u,v, and the target algebra A. Use the canonical potential and Euler lift of this centered pair:

    dS=r P_bar dQ_bar-s Q_bar dP_bar-(r+s)x dy,
    X=r P_bar J(-,Q_bar)+s Q_bar J(P_bar,-).

All following occurrences of S and X refer to this same centered source. Set

    D=max(deg P_bar,deg Q_bar), e=deg S,
    O=product_(j=0)^(s D e) (X-j) S.                        (GAP)

Notes 07 and 09 prove exactly

    O=0
      iff S in C[P_bar,Q_bar]
      iff the original pair is a polynomial automorphism.

The converse direction includes an explicit polynomial inverse construction, not merely a target-membership assertion. Note 08 additionally proves

    C(P_bar,Q_bar,S)=C(x,y).

**What remains unproved is:** the complete native RNS equations force O=0. Defining O, proving its cutoff, computing a compatible prefix, or knowing that S is a primitive field generator is not proof of that implication.

An actual RNS Keller survivor would instead have O!=0. There is no logical contradiction until a NEW source argument excludes that possibility. The scalar-center and symmetry arguments below do not exclude every aperiodic/resonant survivor.

### A dependency-light parameter bound

The exact cutoff does not require note 01's sharper potential rectangle. Write h=u+v. Directly from the literal source degrees,

    deg P_bar=rh, deg Q_bar=sh.

The top homogeneous parts of rP_bar dQ_bar-sQ_bar dP_bar cancel, because they are H^r and beta H^s. Hence the coefficient degrees of dS are at most (r+s)h-2; the additional form (r+s)x dy has smaller degree. It follows that

    e <= (r+s)h-1.

Thus the larger, purely parameter-defined exact test

    product_(j=0)^[s^2 h((r+s)h-1)] (X-j) S=0              (GAP')

is also equivalent to polynomial invertibility at this scope. This follows from the same degree/spectral theorem. Its derivation uses only the original input and note 07/09, not an unreviewed central-corner classification.

The original coordinate P cannot be a polynomial coordinate: after any polynomial source automorphism (a,b), its unique northeast term gives

    deg P(a,b)=r(u deg a+v deg b)>=r(u+v)>1.

Therefore a polynomial inverse contradicts the literal RNS support. This final contradiction also does not need the imported target-positive-face theorem used in the stronger part of note 06.

## 4. Precise narrowing and the descent correction

**No terminal red parent is removed.** The following subsidiary implications are now supplied at author-proof level.

- S membership => actual complementary target coordinate and all inverse identities.
- Exact finite X-orbit of a native seed => actual target provenance; for S this is enough for the inverse.
- A constant-coefficient orbit search for a seed f has the explicit cutoff controlled by D*deg f.
- Adjoining the canonical S recovers the FULL source field, not an unspecified intermediate one.
- A centered canonical potential a*xy+Phi(x^p y^q) has an explicit finite invariant space and is excluded for all RNS parameters, with all resonances retained.
- Its full monomial period m satisfies m>=1, m|(r+s), and r(u-v)=+/-1 modulo m. With note 01's corner, m also divides ell. The aperiodic m=1 sector and allowed resonant periods remain open.

**Correction to the old note-05 continuation:** ordinary-degree-sum descent by polynomial SOURCE changes followed by TARGET automorphisms is unavailable, not just unproved. Note 06 proves the exact degree formula for any total left/right composition, even when intermediate moves increase degrees. Its equality cases are classified. This is a barrier to the proposed method, not a Keller-specific emptiness theorem, because it also applies to non-Keller rectangular pairs.

A new successful B0 proof must therefore provide a direct contradiction or a different fully justified operation/invariant. The current potential mechanism aims at the exact source identity (GAP); it does not claim to have found that identity.

## 5. Dependency scopes

Theorem numbers 8–15 refer to notes 06–09.

- The full left/right target-Keller barrier, Theorem 8 and its equality classification, use the reviewed R16 U5 unequal-positive-face statement in the TARGET polynomial ring. The source-only unique-corner formula is elementary.
- Theorem 10's inverse construction and Theorem 11's finite-orbit adapter use only their displayed original polynomial Keller hypotheses and basic polynomial/field algebra. They do not depend on the preceding RNS approximate-root claims.
- Theorem 12 uses Theorem 10's elementary algebraic setup and the classical one-variable Luroth theorem at its exact scope. It does not use a source-normalization completion theorem, or assume normality of A[S].
- The target-expression bound and exact spectral cutoff, Theorems 13–14, are derived from one finite-free source restriction and a resultant bound, with the exceptional-zero-fiber problem explicitly repaired by translation f-lambda.
- Theorem 15's basic symmetry restriction uses only the centered RNS pair, its full Euler identities, and r,s>1 coprime. Only the additional m|ell conclusion uses note 01.
- The original degree-sum-minimal-orbit RNS reduction remains the external all-source coverage input. No degree-gcd-minimality or Kaliman normalization is substituted for it.

Every new theorem remains AUTHOR-PROOF pending a fresh independent review. Earlier independently reviewed source inputs are not promoted or weakened by the presence of these files on main.

## 6. Strong exact controls for fresh review

### Polynomial shear: actual inverse, not a guessed companion

For P=x, Q=y+x^N,

    S=-sxy+(rN-s)x^(N+1)/(N+1),
    F(Z,T)=-sZT+N(r+s)Z^(N+1)/(N+1).

The pulled-back one-form calculation gives

    eta=-N Z^N dZ+Z dT,
    gcd(eta coefficients)=Z,
    sigma=-N Z^(N-1)dZ+dT=d(T-Z^N).

The inverse is exactly (Z,T-Z^N). This checks the repaired coefficient and the polynomial gcd/integration consumer by written calculation.

### Rational Keller family: polynomial potential is NOT sufficient without polynomial P,Q

For any integer n>=2, let

    P=x^n, Q=y/(n x^(n-1)).

Then J(P,Q)=1, but Q has a genuine finite pole along x=0. Direct differentiation gives

    S=-[r(n-1)+sn]xy/n=-[r(n-1)+sn]P Q.

Thus S is a polynomial source function and belongs to C(P,Q), while

    [C(x,y):C(P,Q)]=n,
    C(P,Q,S)=C(P,Q) != C(x,y).

Indeed x^n=P and y=nQ x^(n-1), and the generic equation x^n-P has degree n. This is a precise falsifier to extending Theorems 10 or 12 to rational Keller pairs. The missing hypothesis is literal polynomial regularity on the axis used in the gcd and source-Euler proofs. It is NOT a polynomial Keller counterexample.

### Spectral and degree controls

The shear above has f=x with source degree one but target expression Z-T^N of degree N, attaining the bound of note 09 for mu=1 and D=N. The all-degree invariant space in note 09 must be checked with eigenvalue collisions, nu=0, and zero Phi coefficients. No argument is allowed to infer a finite X-orbit merely from the polynomiality of S.

### Symmetry controls

A nontrivial period of S does NOT always contradict the pair: the congruences in Theorem 15 explicitly retain the resonant possibilities. Aperiodicity m=1 remains allowed. The torus/finite-group proof must use the actual centered S, not the old potential before a target translation.

### Residue control

The two-variable field in note 09, equation (15), has a nonzero finite residue sum despite constant divergence and positive finite eigenvalues. Any extension of the triangular lemma must include its missing boundary contribution or an additional proven source hypothesis.

## 7. Finite Luna obligations

A fresh reviewer should reconstruct the following finite proof tasks, not certify these notes from examples alone.

1. Original-source gcd preservation and the explicit one-form division/integration inverse, including both right identities.
2. The completed-local spectral argument and its exact finite polynomial cutoff; distinguish source Euler E=x partial_x from lifted target Euler X.
3. The intermediate-field lemma, Luroth polynomial adaptation, full x=0 Jacobian row, and division-free coordinate recovery x=(x p_1)q_0'-(x q_1)p_0'.
4. The generic-translate/line count for mu*deg F<=D*deg f, including fibers potentially supported on the exceptional target divisor, and the elementary resultant degree bound.
5. The all-parameter scalar-center invariant space, with repeated spectral factors at collisions; then the formal eigenspace symmetry proof and its exact resonant exceptions.
6. The complete double-orbit degree barrier and its equality cases, with its non-Keller control. Do not turn this method barrier into an RNS emptiness proof.
7. The explicit rational family and repaired polynomial shear above. Each should fail or pass precisely at the declared hypotheses.
8. Confirm that neither the field-generator theorem nor the finite cutoff establishes (GAP) or (GAP'). That remains the red theorem to discover.

## 8. Live read and synchronization record

Continuation start: `33a38cdbc37166321b371a668c277231a94923b1`, compared with prior final `cc46c7fbacfe8883fdf34857dca2f3637542cc21`.

Subsequent observed main heads, with intervening compare calls:

    9fea85c0d81b9332af7fa31e211e1168025fc8db
    d5a7c2025ce352f6c821dca47cccdfea2b12b47d
    c5ae7ee234081691982b232fa9fae36a1237cb63
    59d34294525e6227eb14ff95422c38a0f28646d1
    3ef2fdaed607ae64038e1971c0cc4561f825087f
    cd5f900c897b6cef6f141f30bc6d51fce6ee6e7f
    5455817afd53d44a90f2d570f4c7abb1c32de3f0
    1301534c0c05c21ef4069a14b618a2baed319dfa

The mandatory original RNS reduction, its independent reviews, approximate-root packet, five named RNS packages, angular/aperiodic controls, native-support reviews and literature/novelty records were read in the preceding lane session and remain pinned in note 05's inventory. This continuation reread the actual B0 mathematical notes 01,02,04, the B0 directory tree and changed coordination documents. No changed external B0 mathematical dependency was found in the intervening comparisons. Other-lane files were not assumed as proof inputs.

The changed instructions were read at `cd5f900c897b6cef6f141f30bc6d51fce6ee6e7f`:

    AGENTS.md blob a98c06e1464cae8e60676c381550c56a8e8120e9
    docs/agent/research-workflow.md blob ec176bf86577f374db04697a7f2bc4484a1b12c6
    PLAN.md blob 952d1bb3d146b3d3bd8f9a03a8123c034f0b005c

All writes used the authenticated GitHub contents API on current main and were restricted to this lane. The only replacement used a fresh verified file blob SHA. No force-push, reset, shared-dashboard replacement or independent-review claim occurred.

## 9. Literature and execution boundary

Proposed canonical bibliography additions, not applied to shared files:

- Pinaki Mondal, “Luroth's theorem (a constructive proof),” 28 December 2021, https://pinakimondal.org/luroths-theorem-a-constructive-proof/ . The exact one-variable field theorem and its constructive proof were read. Classical input only; the source-axis polynomial application is proved in note 08.
- van den Essen–Wright–Zhao, arXiv:1004.0521v2, 9 December 2010, J. Pure Appl. Algebra 215 (2011), 2130–2134, https://arxiv.org/abs/1004.0521 . Abstract/bibliographic read only; no finite-orbit theorem is imported.
- Vénéreau, arXiv:0704.1561v2, 7 May 2007, https://arxiv.org/abs/0704.1561 . Abstract/bibliographic read only; no unverified degree theorem is imported.
- Gavran–Stepukh, Algebra and Discrete Mathematics 18(1) (2014), https://admjournal.luguniv.edu.ua/index.php/adm/article/view/1046 . Primary journal abstract read only; its separated-variable weakly semisimple setting is not a universal B0 input.

Worldwide novelty of the potential formulations is unresolved. The degree, gcd, Luroth and spectral ingredients are classical in character; no priority claim follows from independent derivation.

No CAS checker, complete repository gate, Lean build, or fresh independent Luna review was executed in this continuation. Exact calculations stated above are written author derivations; all proposed execution/review tasks are clearly separated from them. A publication or evidence promotion must await the actual independent replay/review.

**Final scope:** the source adapters, finite test and scoped exclusions are supplied; the all-source annihilation identity (GAP) is not proved. B0 remains OPEN.
