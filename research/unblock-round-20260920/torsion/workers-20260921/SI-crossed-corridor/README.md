# SI-crossed-corridor (worker directory)

Special-infinity residual lane, Fable/Claude frontier worker, 21 September 2026. Two instances:
the first wrote `01-target-and-bridge.md`, `pi1_sirocco.sage`, `pi1_lam3.out`, `si_explore.py`,
`si_region.py`, `si_pl_certificate.sage`, `run_*.py/.sage`, `cert_*.out`, `*.npy` (PL-path corridor
certificate attempts; kept unchanged). The second instance wrote everything else listed below.
Evidence and author-level derivations only; no authoritative status edits; no git operations.

## Provenance

- Live main at start of instance 2: `12444d69346a8a12d6fef9303cebfd412ac47248`;
  at the time of freezing: `a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784` (unrelated INFINITY-CORE commit;
  no change to W2, the consumer nodes, or this directory).
- Dependencies read (blob ids at freeze time): W2 `../SI-deepest-residual/02-result.md`
  `57a6c56939feb5e6bba8063c545853234ef35e4f`; `C/02-luna-review-nori-nodal-exclusion.md`
  `3951f9710ac7b9a141a3d07287ae52cad6126936`; `docs/literature-statements.yaml`
  `ca805239bd2022dd6fdfc79ffd4a05fe2d38414e` (entry NORI83-P327, QUOTED-CHECKED, nodal form).
- Files of this packet (`git hash-object` at freeze):

      01-target-and-bridge.md    350debe71d4500a245d369092d8555a75afb5356   (instance 1)
      02-result.md               c7e69ef506ff73299a793b653e57f3cf16ea63ea
      receipt.txt                c230a2c9027ea9c0e5765b2a19ea2c12609378b4
      zvk_presentation.sage      74266eeb7e0cbe01002f6b887b9900c1d0747392
      hand_relations.sage        ecccd1dd9f18672e34eeeb89c97041ee67b01338
      nori_infinity.sage         a36e355f0615f3ce298d0b829314bff7d7ac22f3
      run_nori_controls.sh       80e0aba6991fb335022b7c4f098c4600cb8fedac
      family_equisingular.sage   99bc1ea55be387f50171d5d9bf2187fa446fd760
      pi1_general.sage           5743e52ed6ba69d95f3c5a1b7b21a219bee3be0a
      pi1_sirocco.sage           f3e14651fa8fcd0dbe02d514c97ccb9a4d49c766   (instance 1)
      si_pl_certificate.sage     b0c7dff026f71031f1b3d195f845f53b08c84182   (instance 1)

- Outputs (`*.out` are gitignored; decisive lines copied into `receipt.txt`): `zvk_lam3.out`,
  `zvk_lam3_swap.out`, `hand_relations.out`, `nori_controls.out`, `family_equisingular.out`,
  `pi1_family_spot.out`, `pi1_s7_s9.out`, and instance 1's `pi1_lam3.out`, `cert_*.out`, `explore_lam3.out`.
- Tools: Sage 10.9 with sirocco, GAP 4.16.1, Python 3.14. Every run bounded by `timeout`.

## Replay

    sage zvk_presentation.sage 3        # x-projection: braids, conjugate forms, product check, GAP
    sage zvk_presentation.sage 3 1      # y-projection cross-validation (B_10, ~2 min)
    sage hand_relations.sage            # one relation per factor, hand-route steps, mutations
    ./run_nori_controls.sh              # Nori numbers: residual members and controls
    sage family_equisingular.sage       # exceptional set S of the s = 5 family
    sage pi1_sirocco.sage <lam>         # pi_1 for a member of the s = 5 family
    sage pi1_general.sage "<p>" "<q>"   # pi_1 for any polynomial curve (x-projection)

## Handoff

    LIVE SHA: 12444d69 at start; a6faf3ea at freeze (no dependency changed)
    TARGET: (A) pi_1(A^2 \ C_{lam=3}) = Z at reviewable presentation level, second computation;
            (B) Nori-type inequality for the m'=2 deepest family, exact self-intersection at infinity
    STATUS: (A) DONE at evidence/author level, frozen for review. (B1) Nori refuted on the residual
            with an exact formula. (B2) family statement for s=5 obtained by equisingular deformation,
            CONDITIONAL on a flagged literature import.
    NEW RESULT: 10-factor certified braid monodromy, each factor exactly w sigma_i^k w^-1 (k matching
            the local type); ZvK group with one relation per factor; hand derivation: folds R4,R8 with
            nodes R2,R5 give x0=x1=x3 and [x2,x0]=1, cusp R1 gives x2=x0, G=Z. y-projection (B_10) also
            Z. Product at infinity matches exact Puiseux crossing data (-2 within core pairs, +20 across).
            Nori: infinity sequence [6,4,2^7,1,1], delta_inf=28, C~^2=18 (12 after A_2), 2*nodes=14,
            N=-2; general N = 3 - e - E_fin (deg p=4, m'=2), N = 3 - s on W2's members; all nonabelian
            controls have N<=0. s=5 family: exceptional set |S|<=23 exact; pi_1=Z for all lam in C\S
            given the import; sirocco Z at lam=1,5,0,100,-7,10/3,80/9 and at W2's s=7, s=9 members.
    FIRST OPEN IMPLICATION: (i) independent reconstruction of the braid factorization (or an own
            interval-arithmetic braid monodromy); (ii) the import "equisingular family of projective
            plane curves => topologically trivial => pi_1 constant" is not in the registry;
            (iii) no uniform-in-s mechanism: the corridor/group-level lemma for the rigid residual
            (W2's (b): mutually twisted fold relations force the meridians into K) remains open.
    DOWNSTREAM CONSUMER: UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (abelian complement of
            the complete nonproper set => mu=1); alternative C/267 (A_2 local group surjects trivially).
    EXACT CONTROLS: wrong conjugator direction -> Z^3 (caught); drop cusp relation -> Z^2; drop folds
            -> Z^3; mirror -> Z; cuspidal cubic N=0, monomial (3,4) N=0, two-cusp quartic N=-2
            (nonabelian, inequality violated as required); omitted cusp cost would give N=6 (wrong);
            genus identity on every Nori run; lam=10/3 (node to infinity) and 80/9 (A_2->A_4) verified.
    RESIDUAL CLASS: unconditionally, the s=5 members not individually computed and all of W2's
            (R2)-(R5); conditionally on the import, nothing of the s=5 family q_lam outside S.
            Nori-covered class among deg p=4, m'=2 members: exactly {e <= 2 - E_fin} (shallow
            separation) plus deepest-level all-nodal members (e=1); never a member with a bad point
            and e>=1.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/SI-crossed-corridor/
            {02-result.md, receipt.txt, README.md, zvk_presentation.sage, hand_relations.sage,
            nori_infinity.sage, run_nori_controls.sh, family_equisingular.sage, pi1_general.sage}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna: (1) replay zvk_presentation.sage 3 and hand_relations.sage; check the
            N_b = (N_c)^{w^-1} reduction and the four-step hand derivation; (2) confirm the affine ZvK
            hypotheses (F monic in y, no vertical asymptotes); (3) audit nori_infinity.sage's
            blowup/boundary logic against C/02's identities (m'=1 controls reproduce C~^2 = rs);
            (4) decide whether the equisingular-triviality import is admissible and, if so, register it.
