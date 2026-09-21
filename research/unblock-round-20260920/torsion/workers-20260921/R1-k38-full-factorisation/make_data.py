#!/usr/bin/env python3
"""make_data.py NAME_bm.json OUTPREFIX [frozen_data.g ...]
Step 2: from the sirocco braid data (bm_sirocco.sage) build, with the independent Artin action of artin.py,
  (a) the FULL affine ZvK relator set  rels[(i-1)n+j] = g_j^-1 (g_j . beta_i)  (one per fibre generator per braid),
      the sheet permutations braid_perm[i][j] = pi_{beta_i}(j) and cocycles braid_conj[i][j] = c_{beta_i,j}
      (g_j . beta_i = c g_pi(j) c^-1),
  (b) the local pieces: X_k = g_k . gamma^-1 (k in the strands of alpha), cluster S and conjugators v with
      X_k = v_k g_{S_k} v_k^-1, exactly as R1-nofold's bm_curve/nofold_bm drivers define them,
  (c) the pieces (Puiseux-form) relator set: one local relator per piece in the transported generators X,
  (d) an EXACT free-group certificate that (a) and (c) have the same normal closure: every full relator is
      written as an explicit product of conjugates of piece relators and vice versa; each identity is verified
      by free reduction.
Writes OUTPREFIX_data.g (full set, c295_data.g format), OUTPREFIX_pieces_data.g (pieces set, K38n_data.g format),
OUTPREFIX_cert.json.  Optional frozen files are compared field by field."""
import sys, json, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artin import *

def D(n, braid, y): return mul(inv(y), act(n, y, braid))          # y^-1 (y . braid)

def D_cert(n, braid, y):
    """certificate: list of (u, k, e) with D(y) = prod_k  u D(g_k)^e u^-1  (product in list order).
       Induction: D(y a) = a^-1 D(y) a . D(a);  D(g_k^-1) = g_k D(g_k)^-1 g_k^-1."""
    cert = []
    for a in y:
        cert = [(mul([-a], u), k, e) for (u, k, e) in cert]
        if a > 0: cert.append(([], a, 1))
        else: cert.append(([-a], -a, -1))
    return cert

def eval_cert(n, cert, base):    # base: dict k -> word D(g_k)
    out = []
    for (u, k, e) in cert: out = mul(out, u, base[k] if e == 1 else inv(base[k]), inv(u))
    return out

def transport(n, cert, gamma_inv):   # apply the automorphism (. gamma^-1) to conjugators
    return [(act(n, u, gamma_inv), k, e) for (u, k, e) in cert]

def main():
    bm = json.load(open(sys.argv[1])); pre = sys.argv[2]; n = bm['n']
    gens = {j: [j] for j in range(1, n + 1)}
    rels, perm, cocy = [], [], []
    for b in bm['braids']:
        pr, cj = [], []
        for j in range(1, n + 1):
            w = act(n, [j], b); k, v = split_conj(w)
            rels.append(mul([-j], w)); pr.append(k); cj.append(v)
        perm.append(pr); cocy.append(cj)
    pieces, prels, cert_out = [], [], []
    ok_all = True
    for pc in bm['pieces']:
        i = pc['braid']; beta = bm['braids'][i - 1]; alpha = pc['alpha']; gamma = pc['gamma']; ginv = inv(gamma)
        assert pc['exact_conjugation'] and act(n, [1], beta) == act(n, [1], gamma + alpha + ginv)
        strands = pc['strands']; m = pc['expsum']; assert len(strands) == 2 and strands[1] == strands[0] + 1
        s0, s1 = strands
        X = [act(n, [k], ginv) for k in strands]
        SV = [split_conj(x) for x in X]; S = [k for k, v in SV]; V = [v for k, v in SV]
        r_piece = local_relator(X[0], X[1], m)
        pieces.append(dict(braid=i, m=2, expsum=m, X=X, S=S, v=V, alpha=alpha, gamma=gamma)); prels.append(r_piece)
        # ---- (d) exact certificates ----
        # base relations between D_alpha(g_s0), D_alpha(g_s1) and the single local relator r (in standard gens)
        r = local_relator([s0], [s1], m); W = [s0, s1]
        Da = {k: D(n, alpha, [k]) for k in range(1, n + 1)}
        for k in range(1, n + 1):
            if k not in strands: assert Da[k] == []
        if m % 2 == 1:
            base_in_r = {s1: ([], 1), s0: ([s1], -1)}                  # D(g_s1) = r, D(g_s0) = g_s1 r^-1 g_s1^-1
        else:
            h = m // 2
            base_in_r = {s0: (power(W, h), -1), s1: (mul([-s1], power(W, h)), 1)}   # D(g_s0)=W^h r^-1 W^-h; D(g_s1)=g_s1^-1 D(g_s0)^-1 g_s1
        for k, (u, e) in base_in_r.items(): assert Da[k] == conj(u, r if e == 1 else inv(r)), (k, m)
        # (->) each full relator D_beta(g_j) = D_alpha(h_j).gamma^-1, h_j = g_j.gamma, as conjugates of r_piece
        fwd = []
        for j in range(1, n + 1):
            hj = act(n, [j], gamma); c = D_cert(n, alpha, hj)
            assert eval_cert(n, c, Da) == D(n, alpha, hj)
            c2 = [(mul(u, base_in_r[k][0]), base_in_r[k][1] * e) for (u, k, e) in c if k in strands]   # conjugates of r^{+-1}
            c3 = [(act(n, u, ginv), e) for (u, e) in c2]                                              # transported
            full = rels[(i - 1) * n + j - 1]; val = []
            for (u, e) in c3: val = mul(val, u, r_piece if e == 1 else inv(r_piece), inv(u))
            good = (val == full) and (act(n, D(n, alpha, hj), ginv) == full)
            ok_all &= good; fwd.append(dict(j=j, terms=len(c3), ok=good, cert=[(u, e) for (u, e) in c3]))
        # (<-) r_piece = (conj of D_alpha(g_s1) or D_alpha(g_s0)^-1).gamma^-1 = conj of D_beta(X_.)^{+-1}
        #      and D_beta(y) is a product of conjugates of D_beta(g_j) = full relators.
        if m % 2 == 1: u0, k0, e0 = [], s1, 1
        else: u0, k0, e0 = inv(power(W, m // 2)), s0, -1
        # r = u0 D_alpha(g_k0)^e0 u0^-1 ; transported: r_piece = (u0.ginv) D_beta(X_k0)^e0 (u0.ginv)^-1, X_k0 = g_k0.ginv
        Xk0 = act(n, [k0], ginv); assert conj(act(n, u0, ginv), D(n, beta, Xk0) if e0 == 1 else inv(D(n, beta, Xk0))) == r_piece
        c = D_cert(n, beta, Xk0); Db = {j: rels[(i - 1) * n + j - 1] for j in range(1, n + 1)}
        assert eval_cert(n, c, Db) == D(n, beta, Xk0)
        terms = c if e0 == 1 else [(u, k, -e) for (u, k, e) in reversed(c)]     # D(X)^-1 = reversed product of inverted conjugates
        bwd = [(mul(act(n, u0, ginv), u), k, e) for (u, k, e) in terms]
        val = eval_cert(n, bwd, Db); good = (val == r_piece); ok_all &= good
        cert_out.append(dict(braid=i, m=m, strands=strands, forward=fwd, backward_terms=len(bwd), backward_ok=good, backward=bwd))
        print(f"piece braid {i}: alpha=s{s0}^{m} S={S} |X|={[len(x) for x in X]} |v|={[len(v) for v in V]} |r_piece|={len(r_piece)} "
              f"full->piece certs ok={all(f['ok'] for f in fwd)} (terms {[f['terms'] for f in fwd]}) piece->full ok={good} (terms {len(bwd)})")
    print("NORMAL CLOSURE EQUALITY (full ZvK set <-> pieces set), exact free-group certificates:", ok_all)
    def gstr(x): return str(x).replace('[]', '[ ]')
    def write(fn, R, withcocycle):
        out = [f"n := {n};;", "rels := " + gstr(R) + ";;",
               "braid_perm := " + (gstr(perm) if withcocycle else "[ ]") + ";;",
               "braid_conj := " + (gstr(cocy) if withcocycle else "[ ]") + ";;", "pieces := ["]
        for pc in pieces: out.append(f"  rec(braid:={pc['braid']}, m:={pc['m']}, expsum:={pc['expsum']}, X:={gstr(pc['X'])}, S:={pc['S']}, v:={gstr(pc['v'])}),")
        out.append("];;"); open(fn, 'w').write("\n".join(out) + "\n")
    write(pre + "_data.g", rels, True); write(pre + "_pieces_data.g", prels, False)
    json.dump(dict(n=n, rels_full=rels, braid_perm=perm, braid_conj=cocy, pieces=pieces, rels_pieces=prels, certificates=cert_out, ok=ok_all),
              open(pre + "_cert.json", "w"))
    print(f"wrote {pre}_data.g ({len(rels)} full relators, lengths {[len(r) for r in rels]}), {pre}_pieces_data.g ({len(prels)} relators, lengths {[len(r) for r in prels]}), {pre}_cert.json")
    print("braid_perm:", perm)
    for fz in sys.argv[3:]:
        txt = open(fz).read()
        def getfield(name):
            mm = re.search(name + r' := (.*?);;', txt, re.S); return eval(mm.group(1).replace('[ ]', '[]'))
        recs = re.findall(r'rec\(braid:=(\d+), m:=(\d+), expsum:=(\d+), X:=(.*?), S:=(.*?), v:=(.*?)\),\n', txt, re.S)
        frozen = [(int(a), int(b), int(c), eval(X.replace('[ ]', '[]')), eval(Sx), eval(v.replace('[ ]', '[]'))) for a, b, c, X, Sx, v in recs]
        mine = [(pc['braid'], pc['m'], pc['expsum'], pc['X'], pc['S'], pc['v']) for pc in pieces]
        fr = getfield('rels')
        print(f"compare with frozen {fz}: pieces(braid,m,expsum,X,S,v) identical: {frozen == mine}; rels identical to full set: {fr == rels}; "
              f"rels identical to pieces set: {fr == prels}; braid_perm identical: {getfield('braid_perm') == perm}; braid_conj identical: {getfield('braid_conj') == cocy}")
main()
