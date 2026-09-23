# Primary quotes for bl4-r8c-b2-alg8-replication

Read 23 Sep 2026 by this author with `helpy pdf read --mode text`, pages 12-14 and 19-25 of
`.../bl3-r8c-b2-g16-minimal-by-heitmann/sources/1708.07936v1.pdf` (SHA-256 prefix
e04e3bfd88c62346..., same file bl3 cites; single reader this session, not yet cross-read by
a second person). Page numbers are the printed running-head numbers.

## Algorithm 9 (p.23) — full pseudocode, quoted for algorithm.md's transcription
"Algorithm 9: GetmnFamilies. Input: A final corner A = (a ≀ l, b). Output: A list
mnFamilies of triples ((k, i), (mki , nki ), (Δ(1) , Δ(2) )) such that k ∈ I(A), i ∈ Jk (A)
and MN(A) = ∪_{k,i} {(mki + jΔ(1) , nki + jΔ(2) ) : j ∈ N0 }." Lines 1-20 as transcribed in
algorithm.md. Line 19 literally prints "(kΔ(1) , kΔ(1) )" (Δ(1) repeated, not Δ(2)) — flagged
as a probable extraction artifact, see FIRST GAP.

## Section 5 opening and table (p.24-25) — the imported computer output
p.24: "Applying Algorithm 8 with M = 35 we obtain the admissible complete chains
(C0 , . . . , Cj , Aj+1 ) with v11 (A0 ) ≤ 35, where A0 is the first coordinate of C0 . This
procedure yields 14 admissible complete chains of length 1 and 2 admissible complete chains
of length 2. Applying now Algorithm 9 with input the final corner Aj+1 of any of these chains
we obtain the corresponding (m, n)-families MNk (Aj+1 ) (see Definition 3.3). We obtain a two
tables. The first consists of 17 families of length 1, and the second one, of 7 families of
length 2. We only list the cases satisfying equality (3.17)."

p.25 first table (17 rows, Family/A0/A0'/A1/k/m/n), quoted in full and stored in
`table_data.py`. Row F1 (the ONLY row with v1,1(A0)=16, checked directly: A0 column value
a+b for every row is 16(F1), 25(F2-F6), 21(F7-F8), 28(F9-F11), 32(F12), 30(F13), 33(F14-F17)):
"F1 (4, 12) (1, 0) (7 ≀ 4, 3) 1 2j + 3 3j + 4."

p.25 second table (7 rows, length-2 chains, columns Family/A0/A0'/A1/A1'/A2/k/m/n). F22-F24
all have A0=(8,24), a+b=32 (not 16); F18-F21 have A0=(6,18) or (6,24), a+b=24 or 30 (not 16).
So across BOTH tables (all 24 rows), F1 is confirmed the unique row with v1,1(A0)=16 —
this is the exact fact G16's proof.md MECHANISM depends on (quotes.md Q5 in the bl3 dir,
carried forward here).

p.25, right after both tables: "For each one of these chains let (a ≀ l, b) be its final
corner and let ek = gcd(k, bl − a). In all the cases except F4 , we have k/ek = 1. In case F4
we have k/ek = 2 and Jk (8 ≀ 5, 3) = {1}." — confirms F4's k=2 row uses a nontrivial
index i (only i=1 of the possible {0,1} survives the gcd=1 filter), matching what this
session's compare_all.py found by direct Diophantine solving (F4 checks out exactly).

## Cross-check result (this session's computation, not an import)
`compare_all.py` (both engines: `impl1_constructive.py`'s Prop-3.2 Bezout construction, and
a structurally different brute-force direct solver of eq. (3.17) with gcd(m,n)=1) reproduce
ALL 24 printed rows' (m,n) family EXACTLY, for j=0..3, with one caveat at F6 (see proof.md
FIRST GAP): the paper's own closed form "3j+4, 8j+10" evaluated literally at j=0 gives
(4,10), gcd=2, which is NOT itself a valid element of MN(A) per Definition 3.3
(m,n>1, gcd(m,n)=1 is REQUIRED); both independent engines agree the actual family starts at
(7,18) (the paper's own j=1 term) and both agree with each other on every subsequent term.
This is an indexing quirk in the printed closed form, located precisely and reproducibly by
two independent methods; it is not a disagreement between the engines, and it does not touch
row F1.
