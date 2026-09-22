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
