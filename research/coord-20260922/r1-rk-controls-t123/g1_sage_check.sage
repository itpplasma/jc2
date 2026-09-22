# Independent Sage cross-checks: smoothness of V(f), Galois group by specialization, PP control.
R.<x,s,t> = QQ[]
f = (x^2 + 4*s*t^2)^2 - s
I = R.ideal([f, f.derivative(x), f.derivative(s), f.derivative(t)])
print("Sing V(f) empty (1 in ideal):", I.is_one())
print("f irreducible over QQ(s,t):", len(f.factor()) == 1)
K.<X> = QQ[]
for (sv, tv) in [(2, 1/3), (5/7, 3), (-3, 2/5)]:
    g = K(str(f.subs(s=sv, t=tv)).replace("x","X"))
    Gal = g.galois_group()
    print("specialize s=%s t=%s: order %s, %s" % (sv, tv, Gal.order(), Gal.structure_description()))
# radical tower bound: [Q(s,t)(sqrt s, sqrt(p-4st^2), sqrt(-p-4st^2)) : Q(s,t)] <= 8
# PP control: u = z^m + w^2 + w^3, v = w on C* x C; fibre polynomial in z
for m in [2, 3]:
    S.<z,u,v> = QQ[]
    h = z^m - (u - v^2 - v^3)
    print("PP m=%d: disc_z =" % m, h.discriminant(z).factor(), "; z=0 locus:", h.subs(z=0).factor())
