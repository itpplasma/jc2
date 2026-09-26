#!/usr/bin/env python3
"""Independent oracle: GAP Reidemeister-Schreier on the boundary presentation.
b1(connected n-sheet cover) = number of 0 entries in AbelianInvariants(point stabilizer).
GAP multiplies left-to-right, so each generator is sent to the INVERSE of its
rightmost-first permutation (this makes the assignment a homomorphism)."""
import json, sys, subprocess
from check_adapter import inv

def gapword(parts):
    return '*'.join(f'g{g}^{k}' for g, k in parts if k != 0)

out = []
for d in (2, 3):
    D = json.load(open(f'reps_d{d}.json')); N = D['N']; n = d + 2
    gens = ['m', 'U', 'V', 'X', 'Y'] + [f's{j}' for j in range(N)]
    rels = [[('U', d), ('V', -(d+1))], [('m', -1), ('U', 1), ('V', -1)],
            [('X', d+1), ('Y', -(d+2))], [('m', -1), ('X', 1), ('Y', -1)]]
    for j in range(N):
        s = f's{j}'
        rels.append([('m', 1), (s, 1), ('m', 1), (s, -1), ('m', -1), (s, 1), ('m', -1), (s, -1)])
    body = []
    for j in range(N):
        s = f's{j}'; body += [(s, 1), ('m', 1), (s, -1), (s, -1), ('m', 1), (s, 1)]
    rels.append([('m', (d+1)*(d+2)), ('X', -(d+1)), ('U', d), ('m', -d*(d+1))] + body + [('m', -2*N)])
    for key, rho in D['reps'].items():
        imgs = []
        for g in gens:
            p = inv(tuple(rho[g]))
            imgs.append('PermList([' + ','.join(str(x+1) for x in p) + '])')
        script = f"""F:=FreeGroup({','.join('"g%s"' % g for g in gens)});;
AssignGeneratorVariables(F);;
G:=F/[{','.join(gapword(r) for r in rels)}];;
hom:=GroupHomomorphismByImages(G,SymmetricGroup({n}),GeneratorsOfGroup(G),[{','.join(imgs)}]);;
H:=PreImage(hom,Stabilizer(Image(hom),1));;
ai:=AbelianInvariants(H);;
Print("RESULT ",Number(ai,x->x=0)," ",IsTransitive(Image(hom),[1..{n}]),"\\n");
QUIT;
"""
        open("last.g","w").write(script); r = subprocess.run(['gap', '-q', '-b'], input=script, capture_output=True, text=True, timeout=100)
        line = [l for l in r.stdout.splitlines() if l.startswith('RESULT')]
        c, dev = eval(key)
        target = 2*c - D['chiSigma']
        print(f"d={d} key(c,dev)={key}: python b1={target+dev}, GAP {line[0] if line else r.stdout[-200:]+r.stderr[-200:]}")
