# Reviewer's own parser: sirocco relator strings -> letter lists (gen g -> 2g, inverse -> 2g+1).
import re, sys, ast
def parse(s, names):
    pos = 0
    def atom():
        nonlocal pos
        if s[pos] == '(':
            pos += 1; w = expr(); assert s[pos] == ')'; pos += 1
        else:
            m = re.match(r'x\d+', s[pos:]); pos += m.end(); w = [(names.index(m.group()), 1)]
        m = re.match(r'\^(-?\d+)', s[pos:])
        e = 1
        if m: pos += m.end(); e = int(m.group(1))
        if e < 0: w = [(g, -d) for (g, d) in reversed(w)]; e = -e
        return w * e
    def expr():
        nonlocal pos
        w = atom()
        while pos < len(s) and s[pos] == '*':
            pos += 1; w = w + atom()
        return w
    w = expr(); assert pos == len(s); return w
def freereduce(w):
    out = []
    for a in w:
        if out and out[-1][0] == a[0] and out[-1][1] == -a[1]: out.pop()
        else: out.append(a)
    return out
rels = ast.literal_eval(open(sys.argv[1]).read().split('RELS ')[1].strip())
names = sorted(set(re.findall(r'x\d+', ' '.join(rels))), key=lambda n: int(n[1:]))
W = [freereduce(parse(r, names)) for r in rels]
with open(sys.argv[2], 'w') as f:
    f.write(f"#define NG {len(names)}\n#define NR {len(W)}\n")
    f.write("static const int RLEN[NR]={%s};\n" % ",".join(str(len(w)) for w in W))
    f.write("static const int RW[NR][32]={%s};\n" % ",".join("{" + ",".join(str(2*g + (d < 0)) for g, d in w) + "}" for w in W))
# GAP cross-check file: letter reps
with open(sys.argv[2] + '.gap', 'w') as f:
    f.write("F:=FreeGroup(%d);; %s\n" % (len(names), " ".join(f"{n}:=F.{i+1};;" for i, n in enumerate(names))))
    f.write("ok:=true;; ")
    for r, w in zip(rels, W):
        f.write("if LetterRepAssocWord(%s)<>%s then ok:=false; fi;\n" % (r, [(g+1)*d for g, d in w]))
    f.write('Print("parse-agrees-with-GAP ", ok, "\\n"); QUIT;\n')
print(names, [len(w) for w in W])
