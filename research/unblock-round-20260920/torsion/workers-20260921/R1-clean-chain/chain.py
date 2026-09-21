# chain.py -- chain-based standard-disk configuration of a braid-monodromy factorization,
# Hurwitz moves, and the fibre-level generation test (Stallings folding). Pure Python.
import freegrp as F
from collections import deque

def load(name):
    ns = {}
    exec(open(f"{name}_words.py").read(), ns)
    return ns["DATA"]

def factor_gens(n, piece):
    """far-based local free factor X = F(D) . gamma^-1 as generator words."""
    ginv = [-a for a in reversed(piece["gamma"])]
    return [F.act(n, [a], ginv) for a in piece["strands"]]

class Basis:
    """A braid-monodromy factorization: words[i] (braid Tietze), and for each bad piece its X."""
    def __init__(self, n, words, bad):   # bad: list of (factor index, X gens, expsum)
        self.n = n; self.words = [list(w) for w in words]
        self.bad = [(i, [list(x) for x in X], e) for (i, X, e) in bad]
    def move(self, pos, sign):
        """Hurwitz move at position pos (0-based, factors pos,pos+1). sign=+1: (a,b)->(b, b^-1 a b);
           sign=-1: (a,b)->(a b a^-1, a). Returns a new Basis."""
        n = self.n; a, b = self.words[pos], self.words[pos + 1]
        words = list(self.words); bad = []
        if sign > 0:
            words[pos], words[pos + 1] = b, [-x for x in reversed(b)] + a + b
            for (i, X, e) in self.bad:
                if i == pos:      bad.append((pos + 1, [F.act(n, x, b) for x in X], e))
                elif i == pos + 1: bad.append((pos, X, e))
                else:             bad.append((i, X, e))
        else:
            words[pos], words[pos + 1] = a + b + [-x for x in reversed(a)], a
            ainv = [-x for x in reversed(a)]
            for (i, X, e) in self.bad:
                if i == pos:      bad.append((pos + 1, X, e))
                elif i == pos + 1: bad.append((pos, [F.act(n, x, ainv) for x in X], e))
                else:             bad.append((i, X, e))
        return Basis(n, words, bad)
    def key(self):
        """canonical key: images of generators under each factor (Artin rep is faithful)."""
        return tuple(tuple(tuple(F.act(self.n, [j], w)) for j in range(1, self.n + 1)) for w in self.words)

def clusters(n, bad):
    return [F.cluster(F.core_graph(n, X), n) for (_, X, _) in bad]

def chain_config(n, bad, j0, order=None):
    """Chain-based configuration from base sheet j0. Returns dict with gens, index, rank, order, ok(hypertree)."""
    S = clusters(n, bad)
    k = len(bad)
    acquired = {j0: [j0]}       # sheet -> word u with m_j = u g_j u^-1 acquired
    Xch = {}
    done = []
    ok = True
    remaining = list(range(k))
    seq = []
    while remaining:
        progressed = False
        for t in list(remaining):
            common = [j for j in S[t] if j in acquired]
            if not common:
                continue
            if len(common) != 1:
                ok = False
            j = common[0]
            X = bad[t][1]
            v = F.conjugator_containing(n, X, j)      # v g_j v^-1 in X
            u = acquired[j]
            c = F.mul(u, F.inv(v))                    # c X c^-1 contains u g_j u^-1
            Xc = [F.conj(c, x) for x in X]
            Xch[t] = Xc
            for jp in S[t]:
                if jp not in acquired:
                    w = F.conjugator_containing(n, Xc, jp)
                    acquired[jp] = w
            remaining.remove(t); seq.append(t); progressed = True
            break
        if not progressed:
            ok = False; break
    gens = [x for t in seq for x in Xch[t]]
    adj = F.core_graph(n, gens)
    return dict(gens=gens, index=F.index(adj, n), rank=F.rank(adj), order=seq, hypertree=ok,
                covered=(len(acquired) == n), clusters=S)

def bad_pieces(data):
    n = data["n"]
    return [(pc["braid"], factor_gens(n, pc), pc["expsum"]) for pc in data["pieces"] if pc["expsum"] != 2]

def clean_for_some_j0(n, bad):
    res = {}
    for j0 in range(1, n + 1):
        r = chain_config(n, bad, j0)
        res[j0] = (r["index"], r["rank"], r["hypertree"], r["covered"])
    return res
