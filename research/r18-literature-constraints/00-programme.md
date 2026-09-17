# R18 programme: combine the project's work with what the literature already knows

17 September 2026. Purpose: extract from the published corpus everything that
constrains, redirects or unblocks the current survivor, encode what can be
encoded exactly, and record what is still unreadable. Status of every extracted
statement is QUOTED-CHECKED (read in the primary text) or SECONDARY (taken from
a citing paper), never PROVED HERE.

Fetching: `python3 scripts/fetch_literature.py` against
`docs/literature-manifest.yaml`. PDFs land in `literature/`, which is
gitignored; third-party PDFs are never committed
(`docs/external-source-and-copyright-policy.md`). Only open sources are used -
arXiv and whatever Unpaywall reports as a legal open location.

## What each paper can give, and what we have

| Paper | What we need from it | State |
|---|---|---|
| GGV 2017, J. Algebra 471 | Heitmann's gcd bound with its exact quantifier; gcd != 2p; the `B=16 or B>20` analysis; leading forms as powers | **READ** (arXiv), extracted in note 01 |
| GGHV 2022, arXiv:2204.14178 | the complete small-degree list | **READ**, extracted in note 01 |
| Jelonek 1993 | structure of the non-proper value set, for the route the review proposes to promote | **HAVE**, not yet read |
| Chau 1999, Chau 2004, Chau arXiv:0710.5212 | line-component theorem, nonproper set, dicritical ratios | **HAVE**, 2004 already pinned by U2 |
| Friedland 2001 | module/cohomology formulation | **HAVE**, low priority |
| Bonnet-Venereau 2008 | leading terms of automorphisms - the falsifier contract cited by U5 note 02 | **HAVE**, not yet read |
| Heitmann 1990 + 1993 corrigendum | the original statement and whether the corrigendum restricts it | **HAVE** (obtained manually), not yet read |
| Lang 1991 | whether Newton-polygon similarity already classifies our survivor's polygon | **HAVE**, not yet read |
| Abhyankar-Moh 1973 I/II | the approximate-root/Tschirnhausen degree bounds the ansatz needs | **HAVE**, not yet read |
| Moh 1983 | the exact form of the degree exclusion and the root-configuration method | **HAVE**, not yet read |
| Moh 1975 / 1980 / 1982 | approximate-root theory proper; 1982's two fundamental theorems are the likely source for the ansatz's obligation 1 | **MISSING**; the 1975 citation in the repository was wrong and is corrected |
| Appelgate-Onishi 1985, Oka 1983, Le-Weber 1994, Abhyankar et al 1994, Zoladek 2008 | sector exclusions, boundary obstructions, expansion technique | **MISSING**, paywalled |

Fourteen of the twenty-six entries are in `literature/`. The six priority-1
papers that were paywalled were obtained manually on 17 September, so the two
items that blocked current work - Heitmann's own text and Abhyankar-Moh - are
now readable. What remains missing is listed by
`python3 scripts/fetch_literature.py`, which prints a browser link and an
access note for each. Every remaining item is enrichment except Moh 1982,
whose two fundamental theorems are the likely source for the ansatz's
obligation 1.

## What has already been extracted

Note 01 records the degree constraints and their consequence for the RNS
survivor, with an exact checker. Three findings, in decreasing certainty:

1. The finite CAS corpus is in a region excluded since 1990. Confirmed against
   the primary text of GGV rather than an abstract.
2. `(72,108)` is the unique surviving pair below max degree 125, and in RNS
   coordinates it is exactly `(u+v, r, s) = (36, 2, 3)`. The repository had
   `(72,108)` recorded as "parked" without ever connecting it to its RNS
   parameters.
3. Heitmann's corner classification, as reported by GGV, may identify our
   `(u,v)` outright. This is the highest-value open question in the programme.

## Queue

1. Read Jelonek 1993 and extract the exact structure theorem for `S_f`, then
   decide whether the escaping-branch construction produces points of `S_f` in
   the survivor - this is the promotion proposed in the critical review.
2. Obtain Heitmann 1990 and settle the corner identification of note 01
   section 5.
3. Obtain Abhyankar-Moh 1973 and Moh 1979 and settle obligation 1 of the
   approximate-root ansatz (`deg S <= e - g`).
4. Read Bonnet-Venereau against U5 note 02's falsifier contract.
5. Read Chau 1999 for whatever the nonproper set gives beyond the 2004 line
   component already used.
