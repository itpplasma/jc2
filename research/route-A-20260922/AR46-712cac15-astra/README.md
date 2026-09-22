# AR46: Route-A author packet

Read `proof.md` first. `check_exact.py` replays the exact algebra; run
`python check_exact.py --output checks.json` with SymPy installed.
`handoff.md` records scope, source pins, owners, controls, and the first gap.
`literature.md` separates prior art from the proposed theorem.
`proposed-graph.yaml` is an author proposal, not a canonical graph edit.

Theorems 1--2 prove integrality for the even quartic/sextic sector and every
nonsquare-leading quartic/sextic chart. Theorem 5 excludes a separate isolated
odd term. All new mathematical claims require independent reconstruction.
Route A and its direct trace producer are not claimed closed.

No remote commit or push was made. The accompanying patch adds only this
new directory. In a repository checkout, first refresh main and inspect local
ownership, then run `git apply --check /path/to/jc2-route-a-ar46.patch`.
After resolving any path collision, `git apply /path/to/jc2-route-a-ar46.patch`
adds the files without staging or committing them. It does not overwrite
existing tracked paths. Independent review and coordinator integration remain.
