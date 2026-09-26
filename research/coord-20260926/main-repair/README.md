# Text-only main and historical recovery

The initial clean main is an orphan snapshot: its parent history contains no old binary or data commits. All prior history remains at `archive/main-before-text-only-20260926`, pinned to `b775757ade3146f55419d91afece47b21883e3cf`. This is a branch replacement, not deletion of the repository object store. Ordinary clones fetching every branch still fetch archived history.

`removed-artifacts.json` maps every excluded tracked artifact to exact original bytes, SHA256 and Git blob. Source code, proof text, reviews, frozen hashes and replay recipes remain. Large arrays, binary patches, PDFs, images, serialized CAS objects and generated visualization snapshots require explicit archive recovery. The historical gzip restoration helper retrieves only the explicitly requested archived payload into temporary storage and writes its verified original to an external replay directory.

The canonical graph archive remains `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`. The graph also names the exact newer archive for recently removed records, ordered newest first; live records always take precedence. Of the removed paths, 741 require the newer file archive and 178 are byte-identical at the canonical archive. Missing text files listed in the exact file manifest now resolve to the recorded newer revision; other missing files keep their canonical fallback. Explicit revision requests are never redirected. The directly cited GWOZDZIEWICZ93 PDF requires binary recovery with the command below.

## Fetch a small current checkout with historical lookup available

GitHub supports partial clones. Fetch the archive ref without eagerly downloading its old blobs:

```sh
git clone --filter=blob:none --single-branch --branch main git@github.com:itpplasma/jc2.git
git -C jc2 fetch --filter=blob:none origin refs/heads/archive/main-before-text-only-20260926:refs/remotes/origin/archive/main-before-text-only-20260926
```

The second command is required before public job/context lookup of historical nodes in a single-branch clone. Git lazily retrieves the canonical graph blob when needed. A shallow clone alone is insufficient. Existing full clones already retain the required commits.

To recover one file, choose a destination outside the current checkout:

```sh
git show b775757ade3146f55419d91afece47b21883e3cf:PATH > /external/scratch/FILE
shasum -a 256 /external/scratch/FILE
```

Compare the digest with the manifest. Exact frozen patches stay frozen; do not rewrite their contents or hashes. Replaying archived computations may require restoring their entire package externally.

Local recovery is `/Users/ert/proj/jc2-recovery-20260926/`: `old-main.bundle` independently retains the complete old history, and `working-files/` retains excluded working files and the 139 original raw payloads. The previous external quarantine of 91 files remains at the locator recorded in `research/coord-20260926/historical-cleanup/quarantine-receipt.json`. No unique data is deleted.
