load('oracle_lib.sage')
def order_branch(pd, qd, prec=24):
    # x = p normalised to t^2 + ...  (pd[2] must be 1)
    t, sig = involution(pd, QQ, prec)
    q = lambda T: sum(qd[k]*T^k for k in qd)
    d = (q(t) - q(sig)).add_bigoh(prec)
    return d.valuation()
Rt.<tt> = QQ[]
ex = {
 17: ({2:1,3:1,4:QQ(-3)/20}, {10:QQ(-1656)/3125, 9:QQ(-1)/125, 8:QQ(2523)/1000, 7:3, 6:1}),
 13: ({2:1,3:1,4:1}, {10:2,9:5,8:QQ(11)/2,7:3,6:1}),
 11: ({2:1,3:1,4:-3}, {10:QQ(72)/5,9:-12,8:QQ(-19)/4,7:3,6:1}),
}
for N,(pd,qd) in ex.items():
    o = order_branch(pd,qd)
    lc = qd[10]
    a = infinity_coeffs(pd, {k:qd[k]/lc for k in qd if k<10}, 10, QQ, 6)
    # birationality: gcd of divided differences in Q[t,s]
    R2.<T,S> = QQ[]
    P = sum(pd[k]*T^k for k in pd); Q = sum(qd[k]*T^k for k in qd)
    dp = (P - P(S,S)) // (T-S) if False else (P - P.subs(T=S))//(T-S)
    dq = (Q - Q.subs(T=S))//(T-S)
    g = gcd(dp,dq)
    # j: first odd i with a_i != 0 ; a_i for monic q (w = q^(1/10))
    j = next(i for i in (1,3,5) if a[i]!=0)
    print("claimedN",N,"ord(q-q.sigma)",o,"a1,a3,a5(monic q)",a[1],a[3],a[5],"j",j,"gcd_divdiff",g)
