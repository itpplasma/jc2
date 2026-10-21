# Retrieval and failure locations

All entries below are VERIFIED as observations of this run; none is a
mathematical exclusion. No third-party PDF was written to disk.

1. `source-audit.json`, `final_url`: Springer appended a cookie-error query
   even while returning the real 316609-byte PDF. The response is tested at
   `source_audit.py:20`; extraction at lines 22–25 succeeded, four PDF pages
   were counted, and printed p.386's theorem was actually read. The query text
   is not treated as a failure to obtain the article.
2. Domrina 2000's PDF endpoint
   `https://www.mathnet.ru/php/getFT.phtml?jrnid=im&paperid=273&what=fullteng&option_lang=eng`
   timed out in direct requests and helpy web_fetch. The web tool's click from
   the Russian notice instead returned the notice page. Its returned text
   contained metadata/abstract, not the theorem body. This is a retrieval
   limitation, not evidence about the theorem. The replacement primary source
   is the 1999 announcement recorded by source_audit.py.
3. The exact degree-five publisher article is PII S0040938308000207.
   `https://www.sciencedirect.com/science/article/pii/S0040938308000207`
   gave its abstract via helpy web_fetch; the PDF URL ending `/pdf` gave 403
   locally and a download-error HTML page through helpy. The official CDN URL
   ending `1-s2.0-S0040938308000207-main.pdf` also returned 403.
4. The Elsevier API URL
   `https://api.elsevier.com/content/article/PII:S0040938308000207?view=FULL&httpAccept=text/xml`
   gave 401 through helpy; local API requests gave 429. Omitting `view=FULL`
   returned only a `coredata` element. That XML contains no theorem body, and
   its metadata was not treated as a theorem read.
5. The current working tree has no `research/archive` directory or
   `docs/history/PLAN-before-r9-r10-20260916.md`. The initial path searches
   reported those absent paths; the corresponding historical evidence was
   retrieved with `git show c63b7036:...`, not inferred absent. In particular,
   the actual prior-art note is archived as
   `research/general-pq-carry-20260911/prior-art-chart-endgame-20260914.md`.
6. The owned directory did not exist at start. It was created by adding
   result.md. No existing experiment was overwritten. The registry entry
   starts at current `docs/literature-statements.yaml:1028`; an initial
   provisional note's tentative line 1029 was corrected in result.md.
7. No failed symbolic or subgroup check occurred. The exact verifier's
   assertion guard is `check.py:16`; all 36 checks passed. Subgroup counts are
   outputs of the enumeration, not assumptions inserted to truncate a search.

The unresolved mathematical reading is precisely result.md section 3:
Żołądek 6.12's theorem-level scope and proof dependencies, especially any
dependency on the separately criticized 4.10/4.12 argument. Retrieval failures
do not decide that issue.
