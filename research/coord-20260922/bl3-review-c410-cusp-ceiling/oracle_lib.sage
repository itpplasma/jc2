# Independent oracle (Sage/Singular), formulation: local deck involution sigma of the
# order-2 coordinate x, kernel of q -> q - q o sigma, Groebner in Singular via Sage.
# Infinity coefficients: explicit reversion of W = 1/w, w = q^(1/10) (normalised c_top=1).
def involution(pcoeffs, S, prec):
    """sigma(t) = -t + ..., with x(sigma(t)) = x(t), x = t^2 + sum_{k>=3} pcoeffs[k] t^k.
    Solved by Newton iteration in S[[t]] truncated at t^prec."""
    P.<t> = PowerSeriesRing(S, default_prec=prec)
    x = lambda T: sum(pcoeffs.get(k,0)*T^k for k in pcoeffs)
    xt = x(t).add_bigoh(prec)
    sig = (-t).add_bigoh(prec)
    dx = lambda T: sum(k*pcoeffs.get(k,0)*T^(k-1) for k in pcoeffs)
    # fixed-point: sigma_{n+1} = sigma_n - (x(sigma_n)-x(t))/x'(sigma_n); x'(sigma)=-2t+..., divide by t
    for _ in range(prec):
        num = (x(sig) - xt)
        den = dx(sig)
        # num has valuation >= 2, den = -2t*(unit); compute quotient via shift
        q = (num.shift(-1)) / (den.shift(-1))
        new = (sig - q).add_bigoh(prec)
        if new == sig: break
        sig = new
    return t, sig

def infinity_coeffs(pdict, cdict, deg_q, S, nmax=6):
    """p=sum pdict[k] t^k (deg 4), q = t^deg_q + sum_{k<deg_q} cdict[k] t^k (monic).
    Returns [a_0..a_nmax] with p = sum a_i w^(4-i), w = q^(1/deg_q)."""
    L.<W> = PowerSeriesRing(S, default_prec=nmax+2)
    # q = t^D (1 + eps(T)), T=1/t, eps = sum_{i>=1} c_{D-i} T^i
    # w = t (1+eps)^(1/D);  W=1/w = T (1+eps(T))^(-1/D).  Invert: T = W (1+eps(T))^(1/D).
    prec = nmax+2
    def eps(T): return sum(cdict.get(deg_q-i,0)*T^i for i in range(1,deg_q+1))
    def binom_pow(e, alpha):
        return sum(binomial(alpha,k)*e^k for k in range(prec+1)).add_bigoh(prec)
    T = W.add_bigoh(prec)
    for _ in range(prec+1):
        T = (W*binom_pow(eps(T), QQ(1)/deg_q)).add_bigoh(prec)
    # p = sum_k pk T^(-k) ; T^(-k) = W^(-k) (T/W)^(-k)
    R = (T.shift(-1))  # T/W, unit
    Rinv = R^(-1)
    a = [0]*(nmax+1)
    for k,pk in pdict.items():
        ser = (Rinv^k).add_bigoh(prec)  # coefficient of W^m in (T/W)^(-k) contributes to w^(k-m)
        for m in range(prec):
            i = 4-(k-m)
            if 0 <= i <= nmax:
                a[i] += pk*ser[m]
    return a
