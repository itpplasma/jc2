# Build F(x,y) at two id-12 points: D = NEW generic point of U12 (not A,B,C used
# before), E = a point on residue curve c=0 (m=0), and save both for the pi_1 step.
R.<t,s,m,x,y> = QQ[]

def pq(sv, mv, kv):
    k = kv
    p = t^4 + (2*m-2*s^2)*t^2 + 4*s*m*t
    q = t^6 + (4*s*m - 2*s^3 + k/3)*t^3 + (3*s^2*m - 3*m^2 - s*k/2)*t^2 + m*k*t
    return p.subs(s=sv, m=mv), q.subs(s=sv, m=mv)

Rt.<tt> = QQ[]

def build_F(sv, mv):
    kv = 6*sv*(sv^2+mv)
    p, q = pq(sv, mv, kv)
    F = (p - x).resultant(q - y, t)
    return F, kv

# point D: new generic (s,m)=(1,2), avoiding all 9 bad factors (checked below)
sD, mD = QQ(1), QQ(2)
bad = {
 's': sD, 'm': mD,
 's2-4m': sD^2-4*mD, '81m-8s2': 81*mD-8*sD^2, '2s2+m': 2*sD^2+mD,
 '3m-4s2': 3*mD-4*sD^2, '32s2+m': 32*sD^2+mD, '3s2+4m': 3*sD^2+4*mD,
 '12s2+m': 12*sD^2+mD,
}
print("point D=(1,2): bad-factor values (all must be nonzero):", bad)
assert all(v != 0 for v in bad.values())

sE, mE = QQ(1), QQ(0)  # residue curve c=m/s^2=0
print("point E=(1,0): on m=0 (residue curve c=0) by construction")

FD, kD = build_F(sD, mD)
FE, kE = build_F(sE, mE)
print("k_D =", kD, " k_E =", kE)
print("FD: deg_y", FD.degree(y), "deg_x", FD.degree(x))
print("FE: deg_y", FE.degree(y), "deg_x", FE.degree(x))

save(FD, 'FD')
save(FE, 'FE')
print("saved FD, FE")
