# bm1-r6a-c0-trefoil-deck: exact checks that the id-12 residues c=0 and s=0 are the
# non-birational locus of the bb6 (4,6) family, and that their image is a cuspidal cubic.
R.<s,m,k,a,t> = QQ[]
p = t^4 + (2*m-2*s^2)*t^2 + 4*s*m*t
q = t^6 + (4*s*m-2*s^3+k/3)*t^3 + (3*s^2*m-3*m^2-s*k/2)*t^2 + m*k*t
# (A) Lueroth: [C(t):C(p,q)] divides gcd(4,6)=2; degree 2 <=> an affine involution
# t -> 2a-t fixes p and q.  Ideal of the coefficient conditions, a eliminated.
sig = lambda f: f.subs(t=2*a-t)
conds = []
for f in [p, q]:
    d = f - sig(f)
    conds += [d.coefficient({t: i}) for i in range(0, 7)]
I = R.ideal([c for c in conds if c != 0])
J = I.elimination_ideal([a, t])
print("(A) elimination ideal in s,m,k:", J.gens())
print("(A) minimal primes:", [P.gens() for P in J.minimal_associated_primes()])
id12 = 6*s^3 + 6*s*m - k
print("(A) id-12 factor vanishes on each prime:",
      [id12 in P for P in J.minimal_associated_primes()])
# (B) at (1,0,6) and (0,1,0): F = Res_t(p-x, q-y) is a square of a cubic G
S.<x,y> = QQ[]
T.<tt> = S[]
def curve(sv, mv, kv):
    pp = p.subs(s=sv, m=mv, k=kv); qq = q.subs(s=sv, m=mv, k=kv)
    pt = T(pp.subs(t=tt).polynomial(t)(tt)) if False else None
    P1 = sum(QQ(pp.coefficient({t:i}).constant_coefficient())*tt^i for i in range(7))
    Q1 = sum(QQ(qq.coefficient({t:i}).constant_coefficient())*tt^i for i in range(7))
    F = (P1 - x).resultant(Q1 - y)
    return P1, Q1, F
for pt_ in [(1,0,6), (0,1,0)]:
    P1, Q1, F = curve(*pt_)
    fa = F.factor()
    print("(B)", pt_, "p =", P1, " q =", Q1, " factor(F) =", fa)
