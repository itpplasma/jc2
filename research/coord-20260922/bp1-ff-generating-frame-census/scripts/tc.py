"""Independent Todd-Coxeter coset enumerator (HLT strategy), no GAP.
Parses TAG.g (relators + EVTS), builds H_T = <g1, unibranch K_q gens>,
enumerates cosets of H_T in G = F/relators, reports index.
"""
import re, sys

def parse_word(tz_str):
    # 'g[3]^-1*g[2]^-1*g[1]*g[2]*g[3]' or 'One(F)' -> list of signed ints
    tz_str = tz_str.strip()
    if tz_str == 'One(F)':
        return []
    toks = tz_str.split('*')
    out = []
    for t in toks:
        m = re.match(r'g\[(\d+)\](\^-1)?', t.strip())
        idx = int(m.group(1))
        if m.group(2):
            out.append(-idx)
        else:
            out.append(idx)
    return out

def parse_file(path):
    txt = open(path).read()
    n = int(re.search(r'FreeGroup\((\d+)\)', txt).group(1))
    relblock = re.search(r'G\s*:=\s*F\s*/\s*\[(.*?)\]\s*;;', txt, re.S).group(1)
    rel_strs = [s.strip() for s in split_top(relblock)]
    relators = [parse_word(s) for s in rel_strs if s.strip()]
    evtblock = re.search(r'EVTS\s*:=\s*\[(.*)\]\s*;;\s*$', txt, re.S).group(1)
    events = []
    depth=0; start=None
    for i,ch in enumerate(evtblock):
        if ch=='[':
            if depth==0: start=i
            depth+=1
        elif ch==']':
            depth-=1
            if depth==0: events.append(evtblock[start:i+1])
    parsed_events=[]
    for e in events:
        jm = re.match(r'\[(\d+),\s*\[([^\]]*)\],\s*\[(.*)\]\]$', e.strip(), re.S)
        j=int(jm.group(1))
        word=[int(x) for x in jm.group(2).split(',')]
        gens_raw = split_top(jm.group(3))
        gens = [parse_word(g) for g in gens_raw]
        parsed_events.append((j,word,gens))
    return n, relators, parsed_events

def split_top(s):
    out=[]; depth=0; start=0
    for i,ch in enumerate(s):
        if ch in '([': depth+=1
        elif ch in ')]': depth-=1
        elif ch==',' and depth==0:
            out.append(s[start:i]); start=i+1
    out.append(s[start:])
    return [x for x in out if x.strip()!='']

def evtype(word):
    if len(word)==1: return 'fold'
    if len(word)==2 and word[0]==word[1]: return 'node'
    if len(word)==3 and word[0]==word[1]==word[2]: return 'A2'
    return 'other'

def todd_coxeter(n, relators, subgroup_words, max_cosets=200000):
    # cosets numbered from 0 (coset 1 = H). table[c][g] for g in 1..n, -n..-1
    table = [ [None]*(2*n+1) for _ in range(1) ]  # index offset n for gen g: col = g-1 (pos), n+(-g)-1? use dict
    # use dict-based table: table[coset][gen] -> coset, gen in range(-n,n+1)\{0}
    table = [dict()]
    ncos = 1
    def define(c, g):
        nonlocal ncos
        table.append(dict())
        newc = ncos
        ncos += 1
        table[c][g] = newc
        table[newc][-g] = c
        return newc

    def trace(c, g):
        if g in table[c]:
            return table[c][g]
        return define(c, g)

    uf = {}
    def find(x):
        while uf.get(x,x)!=x:
            x = uf.get(x,x)
        return x
    def coincide(a0, b0):
        queue = [(a0, b0)]
        while queue:
            a, b = queue.pop()
            a = find(a); b = find(b)
            if a == b:
                continue
            lo, hi = (a, b) if a < b else (b, a)
            uf[hi] = lo
            for g, v in list(table[hi].items()):
                v = find(v)
                lo2 = find(lo)
                if g in table[lo2]:
                    queue.append((table[lo2][g], v))
                else:
                    table[lo2][g] = v
                    table[v][-g] = lo2
            table[hi] = None

    # subgroup relators (H generators act trivially from coset 1, i.e. define coset1 -> word -> coset1)
    def apply_word_from(c, word):
        for g in word:
            c = trace(find(c), g)
            c = find(c)
        return c

    changed = True
    rounds = 0
    while changed and ncos < max_cosets:
        changed = False
        rounds += 1
        # subgroup gens fix coset 0 (=H)
        for w in subgroup_words:
            if not w: continue
            end = apply_word_from(0, w)
            if find(end) != find(0):
                coincide(end, 0); changed = True
        # relators apply at every live coset
        c = 0
        seen = 0
        while c < ncos:
            if find(c) == c:
                for r in relators:
                    if not r: continue
                    end = apply_word_from(c, r)
                    if find(end) != find(c):
                        coincide(end, c); changed = True
            c += 1
        if ncos > max_cosets:
            return None
    live = sorted(set(find(c) for c in range(ncos)))
    return len(live)

if __name__ == '__main__':
    path = sys.argv[1]
    n, relators, events = parse_file(path)
    subgens = [[1]]  # m = g1
    for j,word,gens in events:
        if evtype(word) in ('A2','other'):
            subgens.extend(gens)
    idx = todd_coxeter(n, relators, subgens)
    print(path, "n=",n,"nrel=",len(relators),"nsubgens=",len(subgens),"INDEX=",idx)
