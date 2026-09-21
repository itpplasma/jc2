# Local E6 question (note 33): in F_3 with the Artin action of B_3, compare N(x = beta(x)), beta = (s1 s2)^4 (E6 fibre), with
# N(x = A(x), B(x), C(x)) for factorizations beta = A B C with A, B conjugates of s1^3 (cusps) and C a conjugate of s1^2 (node).
# Simultaneous conjugation does not change the normal closure, so A = s1^3 is fixed. Writes GAP code (fp-monoid Knuth-Bendix in L_1).
from itertools import product
B = BraidGroup(3); s1, s2 = B.gens(); F = FreeGroup(3); act = B.mapping_class_action(F); beta = (s1*s2)^4
def rel(b): return [F.gen(i)^-1 * act(F.gen(i), b) for i in range(3)]
gens = [s1, s2, s1^-1, s2^-1]; conj = {B.one()}
for L in range(1, 6):
    for w in product(gens, repeat=L): conj.add(prod(w, B.one()))
A = s1^3; facts = []
for g in conj:
    Bc = g * s1^3 * g^-1; C = (A * Bc)^-1 * beta
    if C.is_conjugated(s1^2) and (Bc, C) not in facts: facts.append((Bc, C))
print("factorizations with A = s1^3:", len(facts))
def gw(w): return str(w).replace("x0", "F.1").replace("x1", "F.2").replace("x2", "F.3")
out = open("e6_local_refinement.g", "w")
out.write('SizeScreen([4000,24]);; F := FreeGroup(3);; L1 := F / [ ' + ", ".join(gw(r) for r in rel(beta)) + ' ];;\n')
out.write('iso := IsomorphismFpMonoid(L1);; M := Range(iso);; kb := KnuthBendixRewritingSystem(M);; MakeConfluent(kb);; Print("L1 confluent ", IsConfluent(kb), " AbelianInvariants ", AbelianInvariants(L1), "\\n");;\n')
out.write('red := function(w) return IsOne(ReducedForm(kb, UnderlyingElement(Image(iso, ElementOfFpGroup(FamilyObj(One(L1)), w))))); end;;\n')
for k, (Bc, C) in enumerate(facts[:10]):
    rels = rel(A) + rel(Bc) + rel(C)
    out.write(f'ws := [ ' + ", ".join(gw(r) for r in rels) + ' ];; Print("fact {k} (B={Bc}, C={C}): ", List(ws, red), "\\n");;\n')
out.write('QUIT;\n'); out.close(); print("wrote", min(10, len(facts)), "factorizations")
