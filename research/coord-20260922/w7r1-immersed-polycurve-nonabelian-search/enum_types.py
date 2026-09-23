from math import gcd
DEGX_MAX = 12
results=[]
for p1 in range(2, DEGX_MAX+1):
    for q1 in range(p1+1, DEGX_MAX+1):
        if gcd(p1,q1)!=1: continue
        d1 = p1+q1
        for p2 in range(2, DEGX_MAX+1):
            degx = p1*p2
            if degx > DEGX_MAX: continue
            for q2 in range(p2+1, DEGX_MAX+1):
                if gcd(p2,q2)!=1: continue
                Delta2 = p2 - p1*q1*q2
                d2 = q2*d1 + Delta2
                if d2 <= 1:
                    results.append((p1,q1,p2,q2,degx,d1,Delta2,d2))
results.sort(key=lambda r:(r[4], -r[7]))
print(f"total types with d<=1 (p<q, both <=12), degx<=12: {len(results)}")
for r in results:
    print("p1=%d q1=%d p2=%d q2=%d degx=%d d1=%d Delta2=%d d2=%d"%r)
