# Syntactic exact check: a presentation file g_*.g (bb5) literally contains the commutator
# [g,h] (any cyclic rotation / inversion) for every C-generator g and D-generator h, and
# mC u mD is the full generating set. Then N_C=<mC>, N_D=<mD> commute (Lemma G input).
import re, glob, sys
def parse_word(s):
    toks=[]
    for f in s.split('*'):
        m=re.fullmatch(r'(x\d+)(\^(-?\d+))?',f.strip())
        g=m.group(1); e=int(m.group(3) or 1)
        toks += [(g,1 if e>0 else -1)]*abs(e)
    return toks
def free_reduce(w):
    out=[]
    for t in w:
        if out and out[-1][0]==t[0] and out[-1][1]==-t[1]: out.pop()
        else: out.append(t)
    while len(out)>1 and out[0][0]==out[-1][0] and out[0][1]==-out[-1][1]: out=out[1:-1]
    return out
def rotations(w):
    ws=[w[i:]+w[:i] for i in range(len(w))]
    inv=[(g,-e) for (g,e) in reversed(w)]
    return ws+[inv[i:]+inv[:i] for i in range(len(inv))]
def is_comm(rel,g,h):
    c=[(g,1),(h,1),(g,-1),(h,-1)]
    return c in rotations(rel) or [(h,1),(g,1),(h,-1),(g,-1)] in rotations(rel)
res={}
for fn in sorted(glob.glob(sys.argv[1]+'/g_*.g')):
    txt=open(fn).read()
    gens=re.findall(r'"(x\d+)"',txt)
    rels=re.search(r'G:=F/\[(.*)\];;',txt).group(1).split(',')
    rels=[free_reduce(parse_word(r)) for r in rels]
    mC=re.search(r'mC:=\[(.*?)\]',txt).group(1).split(','); mD=re.search(r'mD:=\[(.*?)\]',txt).group(1).split(',')
    single = all(re.fullmatch(r'x\d+',w) for w in mC+mD) and sorted(mC+mD)==sorted(gens)
    ok = single and all(any(is_comm(r,g,h) for r in rels) for g in mC for h in mD)
    print(fn.split('/')[-1], 'gens',len(gens),'rels',len(rels),'literal_commuting', ok)
