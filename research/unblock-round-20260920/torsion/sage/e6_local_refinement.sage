# Local E6 question (note 33): in F_3 with Artin action of B_3, compare N(x = beta(x)) for beta = (s1 s2)^4 (E6 fibre) with
# N(x = A(x), x = B(x), x = C(x)) for factorizations beta = A B C, A, B conjugates of s1^3 (cusps), C conjugate of s1^2 (node).
# Outputs GAP code checking whether the refined relators are trivial in L_1 = F_3/N(beta) (KB), for every factorization found.
B = BraidGroup(3); s1, s2 = B.gens(); F = FreeGroup(3); act = B.mapping_class_action(F)
beta = (s1*s2)^4
def rel(b): return [F.gen(i)^-1 * act(F.gen(i), b) for i in range(3)]
# enumerate conjugators of word length <= 4
from itertools import product
gens = [s1, s2, s1^-1, s2^-1]; conj = {B.one()}
for L in range(1, 5):
    for w in product(gens, repeat=L): conj.add(prod(w, B.one()))
conj = list(conj)
cusps = list({g*s1^3*g^-1 for g in conj}); nodes = list({g*s1^2*g^-1 for g in conj})
facts = []
for A in cusps:
    for Bc in cusps:
        C = (A*Bc)^-1 * beta
        if C in nodes: facts.append((A, Bc, C))
print("factorizations found:", len(facts))
def gapword(w):  # free group word to GAP string
    return str(w).replace("x0", "F.1").replace("x1", "F.2").replace("x2", "F.3")
out = open("e6_local_refinement.g", "w")
out.write('SizeScreen([4000,24]);; F := FreeGroup(3);; L1 := F / [ ' + ", ".join(gapword(r) for r in rel(beta)) + ' ];;\n')
out.write('kb := KnuthBendixRewritingSystem(L1);; MakeConfluent(kb);; Print("L1 confluent ", IsConfluent(kb), " AbelianInvariants ", AbelianInvariants(L1), "\\n");;\n')
for k, (A, Bc, C) in enumerate(facts[:12]):
    rels = rel(A) + rel(Bc) + rel(C)
    out.write(f'ws := [ ' + ", ".join(gapword(r) for r in rels) + ' ];; Print("fact {k}: ", List(ws, w -> IsOne(ReducedForm(kb, w))), "\\n");;\n')
out.write('QUIT;\n'); out.close()
print("wrote e6_local_refinement.g with", min(12, len(facts)), "factorizations")
