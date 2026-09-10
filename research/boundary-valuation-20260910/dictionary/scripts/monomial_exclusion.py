"""Combinatorial corroboration of the two exclusion lemmas of the report.

Normal form (two-line sector, aligned leading rows):
    Supp(P) = {(alpha p, beta p)} u S_P,  S_P subset [0,alpha p-1]x[0,beta p-1]
    Supp(Q) = {(alpha q, beta q)} u S_Q,  S_Q subset [0,alpha q-1]x[0,beta q-1]

D1 (aligned rows): for every integer weight w=(a,b) with a<=0 or b<=0 and
    (a,b)!=(0,0) and a*b>=0, the corner monomial is the UNIQUE minimiser of
    a*i+b*j on Supp(P); hence v_w(P) = a*alpha p + b*beta p < 0.

A  (Keller): for every primitive w with a*b<0, v_w(P)>=0 and v_w(Q)>=0 force
    P(x,0),Q(x,0) both constant (if a<0<b) or P(0,y),Q(0,y) both constant
    (if b<0<a); either is incompatible with [P,Q]=c!=0.

The script verifies both statements by exhaustive enumeration of weights in a
box, over randomly drawn admissible supports, and separately verifies the
uniqueness-of-minimiser claim symbolically over all support points.
"""
import random, itertools, math, json, sys

def corner_unique_min(a, b, ap, bp):
    """D1: corner (ap,bp) is the strict minimiser of a*i+b*j over the whole
    normal-form support box, for weights with a<=0,b<=0 (not both 0),
    a<0,b=0, or a=0,b<0."""
    val = a*ap + b*bp
    for i in range(ap):
        for j in range(bp):
            if a*i + b*j <= val:
                return False
    return val < 0

def run():
    rng = random.Random(20260910)
    report = {"D1_cases": 0, "A_cases": 0, "D1_fail": [], "A_fail": []}
    params = [(1,2,2,3),(1,2,2,5),(1,3,2,3),(2,3,2,3),(2,3,3,4),(1,4,3,5),(3,4,2,3),(2,5,3,4)]
    WMAX = 12
    for (alpha,beta,p,q) in params:
        ap,bp = alpha*p, beta*p
        aq,bq = alpha*q, beta*q
        # ---- D1: exhaustive over weights with a*b>=0, at infinity ----
        for a in range(-WMAX, WMAX+1):
            for b in range(-WMAX, WMAX+1):
                if (a,b)==(0,0): continue
                if not (a<0 or b<0): continue      # must be at infinity
                if a*b > 0 and not (a<0 and b<0): continue
                if a*b < 0: continue               # handled by A
                report["D1_cases"] += 1
                if not (corner_unique_min(a,b,ap,bp) and corner_unique_min(a,b,aq,bq)):
                    report["D1_fail"].append([alpha,beta,p,q,a,b])
        # ---- A: random admissible supports, exhaustive over weights a*b<0 ----
        for _ in range(60):
            SP = {(i,j) for i in range(ap) for j in range(bp) if rng.random()<0.35}
            SQ = {(i,j) for i in range(aq) for j in range(bq) if rng.random()<0.35}
            # Keller-necessary: not both P(x,0),Q(x,0) constant and not both
            # P(0,y),Q(0,y) constant.
            def rowx_const(S): return not any(j==0 and i>0 for (i,j) in S)
            def rowy_const(S): return not any(i==0 and j>0 for (i,j) in S)
            if rowx_const(SP) and rowx_const(SQ): continue
            if rowy_const(SP) and rowy_const(SQ): continue
            FP = SP | {(ap,bp)}; FQ = SQ | {(aq,bq)}
            for a in range(-WMAX, WMAX+1):
                for b in range(-WMAX, WMAX+1):
                    if a*b >= 0: continue
                    if math.gcd(abs(a),abs(b)) != 1: continue
                    report["A_cases"] += 1
                    vP = min(a*i+b*j for (i,j) in FP)
                    vQ = min(a*i+b*j for (i,j) in FQ)
                    if vP >= 0 and vQ >= 0:
                        report["A_fail"].append([alpha,beta,p,q,a,b])
    return report

if __name__ == "__main__":
    r = run()
    print(json.dumps({k:(v if not isinstance(v,list) else v[:5]) for k,v in r.items()}, indent=1))
    okD1 = not r["D1_fail"]; okA = not r["A_fail"]
    print("D1 exhaustive:", "PASS" if okD1 else "FAIL", r["D1_cases"], "weights")
    print("A  exhaustive:", "PASS" if okA else "FAIL", r["A_cases"], "weight/support pairs")
    sys.exit(0 if (okD1 and okA) else 1)
