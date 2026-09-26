# Independent behavioural oracle: preimage counts of t -> (p(t),q(t)) at random points,
# and the hand identity (X,Y)=(v^2,v^3) for the affine change found in c0_nonbirational.log.
set_random_seed(20260923)
Rt.<t> = QQ[]
def pq(s,m,k):
    return (t^4+(2*m-2*s^2)*t^2+4*s*m*t,
            t^6+(4*s*m-2*s^3+k/3)*t^3+(3*s^2*m-3*m^2-s*k/2)*t^2+m*k*t)
def deg_map(s,m,k):
    p,q = pq(s,m,k); t0 = QQ.random_element(50,50)
    return gcd(p-p(t0), q-q(t0)).degree()
gen = [deg_map(QQ.random_element(20,20),QQ.random_element(20,20),QQ.random_element(20,20)) for _ in range(20)]
id12 = []
for _ in range(10):
    s,m = QQ.random_element(20,20), QQ.random_element(20,20)
    id12.append(deg_map(s,m,6*s*(s^2+m)))
c0 = [deg_map(s,0,6*s^3) for s in [QQ.random_element(20,20) for _ in range(10)] if s!=0]
s0 = [deg_map(0,m,0) for m in [QQ.random_element(20,20) for _ in range(10)] if m!=0]
print("generic C^3 map degrees:", gen); print("id-12 off residues:", id12)
print("c=0 residue:", c0); print("s=0 residue:", s0)
for (s,m,k,sg) in [(1,0,6,-1),(0,1,0,1)]:
    p,q = pq(s,m,k); X = p+1; Y = q + sg*(3*p + 1)
    v = t^2 + sg
    print((s,m,k), "X==v^2:", X==v^2, " Y==v^3:", Y==v^3)
