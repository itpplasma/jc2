# Search REAL models of exact type (k_+,k_-) (A_{2k} at t=+-1) of minimal coprime degree,
# satisfying the class hypotheses (census) and the real criterion (R).
load('census.sage')
set_random_seed(1)
PS.<w> = PowerSeriesRing(QQ, default_prec=16)
def iota(sgn):
    # other root v of (p(c+v)-p(c+w))/(v-w)=0 near v=-w, c=sgn: 3*sgn*(w+v)+w^2+w*v+v^2=0
    v = -w
    for _ in range(8):
        F = 3*sgn*(w+v)+w^2+w*v+v^2; dF = 3*sgn+w+2*v
        v = v - F/dF
    return v.add_bigoh(15)
def jet_rows(s, sgn, k):
    v = iota(sgn); rows = []
    for j in range(s+1):  # coefficient of t^j
        d = (sgn+w)^j - (sgn+v)^j
        rows.append([d[i] for i in range(2*k+1)])
    return matrix(QQ, rows).transpose()  # conditions: odd diff vanishes below order 2k+1
def search(kp, km, smax=10, tries=25):
    for s in range(1, smax+1):
        if gcd(s,3)!=1: continue
        M = jet_rows(s, 1, kp).stack(jet_rows(s, -1, km))
        Kr = M.right_kernel().basis(); why=set()
        if not Kr: continue
        for _ in range(tries):
            c = sum(ZZ.random_element(-5,6)*b for b in Kr)
            if c[s]==0: continue
            q = sum(c[j]*t^j for j in range(s+1))
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ok = census('m', R(q))
            txt = buf.getvalue()
            if not ok or ('k_+=%d k_-=%d'%(kp,km)) not in txt:
                why.add('class' if ('k_+=%d k_-=%d'%(kp,km)) in txt else 'type'); continue
            buf2 = io.StringIO()
            with contextlib.redirect_stdout(buf2): realcrit('m', R(q))
            why.add('R-fail' if '(R) False' in buf2.getvalue() else 'R-ok')
            if '(R) True' in buf2.getvalue():
                print('type',(kp,km),'s',s,'MODEL q =',q, '|', txt.strip().split('other')[1][:60]); return s
        print('type',(kp,km),'s',s,'kernel dim',len(Kr),'no model found in',tries,'tries; failures:',sorted(why))
    return None
for kp,km in [(0,0),(1,0),(1,1),(2,0),(2,1),(2,2),(3,0),(3,1)]:
    search(kp,km)
