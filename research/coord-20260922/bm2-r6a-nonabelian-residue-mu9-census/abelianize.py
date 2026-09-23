import re
def exps(word, gens):
    # word like x0^-1*x3*x0*x3^-1  or (x0*x2*x3)^2*x2*...
    # expand simple ^n on parenthesized/atomic tokens by repeating tokens
    e = {g:0 for g in gens}
    # tokenize: split by '*' but first expand ( ... )^k
    def expand_pow(s):
        # repeatedly expand innermost (....)^k
        while '(' in s:
            i = s.rindex('(')
            j = s.index(')', i)
            k_match = re.match(r'\)\^(-?\d+)', s[j:])
            exp = int(k_match.group(1))
            k_len = k_match.end()
            inner = s[i+1:j]
            tokens = inner.split('*')
            if exp < 0:
                tokens = [invtok(t) for t in reversed(tokens)]
                exp = -exp
            rep = '*'.join(tokens*exp)
            s = s[:i] + rep + s[j+k_len:]
        return s
    def invtok(t):
        m = re.match(r'(x\d+)(\^-1)?$', t)
        g = m.group(1); inv = m.group(2)
        return g if inv else g+'^-1'
    s = expand_pow(word)
    for t in s.split('*'):
        m = re.match(r'(x\d+)(\^(-?\d+))?$', t)
        g = m.group(1)
        e[g] += int(m.group(3)) if m.group(3) else 1
    return e

gensB = ['x0','x2','x3']
relsB = [
 "x0^-1*x3*x0*x3^-1",
 "x3*x2^-1*x3^-1*x2^-1*x0^-1*x2*x0*x2*x3*x2*x3^-1*x2^-1",
 "(x0*x2*x3)^2*x2*(x3^-1*x2^-1)^2*x0^-1*x3^-1*x2^-1",
 "x0^-1*x2*x3*x2*x3^-1*x2^-1*x0*x2*x3*x2*x0^-1*x2^-1*x3^-1*x2^-1",
]
print("GB (c=8/81) abelianized relators (e0,e2,e3):")
for r in relsB:
    print(" ", exps(r, gensB))

gensF = ['x1','x2','x3']
relsF = [
 "x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2",
 "(x2^-1*x1^-1)^2*x2^-1*(x1*x2)^2*x1",
 "x1*x2*x1^-1*x2^-1*x1^-2*x2*x3*x1*x2^2*x3*x2^-2*x1^-1*x3^-1*x2^-1*x1",
 "x1^-1*x2*x1*x2^2*x3*x2^-2*x1^-1*x2^-1*x1^2*x2*x1*x3^-1*x1^-1*x2^-1*x1^-1",
]
print("GCF (c=-12) abelianized relators (e1,e2,e3):")
for r in relsF:
    print(" ", exps(r, gensF))
