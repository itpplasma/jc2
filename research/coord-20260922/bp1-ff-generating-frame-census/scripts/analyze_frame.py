import re, sys

def parse_gfile(path):
    txt = open(path).read()
    m = re.search(r'FreeGroup\((\d+)\)', txt)
    n = int(m.group(1))
    evts_block = re.search(r'EVTS\s*:=\s*\[(.*)\];;\s*$', txt, re.S).group(1)
    # split top-level entries by matching brackets
    events = []
    depth = 0; start = None
    for i, ch in enumerate(evts_block):
        if ch == '[':
            if depth == 0: start = i
            depth += 1
        elif ch == ']':
            depth -= 1
            if depth == 0:
                events.append(evts_block[start:i+1])
    parsed = []
    for e in events:
        # e = [j, [w1,w2,...], [gen1, gen2, ...]]
        jm = re.match(r'\[(\d+),\s*\[([^\]]*)\],\s*\[(.*)\]\]$', e.strip(), re.S)
        j = int(jm.group(1))
        word = [int(x) for x in jm.group(2).split(',')]
        gens_str = jm.group(3)
        # split gens by top-level comma
        gens = []
        d2 = 0; s2 = 0
        for i,ch in enumerate(gens_str):
            if ch in '([': d2+=1
            elif ch in ')]': d2-=1
            elif ch==',' and d2==0:
                gens.append(gens_str[s2:i].strip()); s2=i+1
        gens.append(gens_str[s2:].strip())
        parsed.append((j, word, gens))
    return n, parsed

def evtype(word):
    if len(word)==1: return 'fold'
    if len(word)==2 and word[0]==word[1]: return 'node'
    if len(word)==3 and word[0]==word[1]==word[2]: return 'A2'
    return 'other'

def bare_gen_index(s):
    # returns generator index if s is a bare generator like 'g[3]', else None
    m = re.match(r'^g\[(\d+)\]$', s)
    return int(m.group(1)) if m else None

if __name__ == '__main__':
    path = sys.argv[1]
    n, events = parse_gfile(path)
    unibranch_bare = set()
    unibranch_all_bare = True
    report = []
    for j, word, gens in events:
        t = evtype(word)
        idxs = [bare_gen_index(g) for g in gens]
        report.append((j, t, gens, idxs))
        if t in ('A2','other'):
            for g, idx in zip(gens, idxs):
                if idx is not None:
                    unibranch_bare.add(idx)
                else:
                    unibranch_all_bare = False
    m_idx = 1  # meridian = g[1]
    covered = unibranch_bare | {m_idx}
    full = set(range(1, n+1))
    print("file:", path, "n:", n)
    for j,t,gens,idxs in report:
        print(" event", j, t, gens, "bare_idx", idxs)
    print("unibranch bare-generator indices:", sorted(unibranch_bare), "all_bare:", unibranch_all_bare)
    print("covered with m=g[1]:", sorted(covered), "== full gens", sorted(full), "?", covered==full)
