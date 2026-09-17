# Checkpoint 17 — R20 canonical/Faber hostile audit

Fresh refs: main `e262301b6d0c5362bbb776b189bbce4ae1033252`; repeated-face `a40b65e7c684c19ae20433fa52d66d2447d4c82f`; R20 approximate-root/Faber `43026cc822f7212951bed7381178c4ee8a846c98`; previous controller checkpoint `81a719672f0d3a03a98e841463a299eb6b8a818e`.

Decisive findings:

1. Current main's R20 compositeness product rule is algebraically wrong by one extra `E_i` factor. INVALID.
2. The live R20 replacement is correct at all ranks: `C_(r+s-1)=r*pi_1 J(D,e_(s-1))`, so a Keller pair forces only `deg_Y J(D,e_(s-1))<deg_Y D`, not centralizer vanishing. INDEPENDENT-PASS.
3. Faber expansion is stronger and more negative: every Faber coefficient of a polynomial Keller mate is scalar, and all D-adic channels `>=r` then vanish automatically. High-channel algebra therefore cannot kill those scalars. INDEPENDENT-PASS.
4. In the resonant case `s-1=rk`, `Q->Q+cP^k` shifts the boundary D-digit by `c` exactly. INDEPENDENT-PASS.
5. The first A<B residue coefficient gives a genuine native relation `p1 C''-p1' C'=0` in the stated r=2/transversal sector, but `p1=lambda C'` survives it. INDEPENDENT-PASS plus NEGATIVE-CONTROL.
6. The repeated-face nonproper-set exclusion works under total ramification, but split clusters occur explicitly. CONDITIONAL; universal coverage remains OPEN.
7. The full rational-primitive obstruction modulo polynomial primitives is exactly C[P]-torsion. INDEPENDENT-PASS; no finite-generation conclusion.

No terminal proof or counterexample follows. The best positive target is now low canonical/Faber channels plus literal native support, or the split-cluster nonproper-set geometry. The requested legacy producer compositions remain OPEN at their prior blockers.

OPEN
