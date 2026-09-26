"""Independent oracle for Lemma 6 (A_2 cusp model), reviewer-written.

Three separate checks, none reusing author code:
 (a) algebra: z^2 = y^2 - x^3 is the quotient C^2/mu_3, weights (1,-1), via
     u=s^3, v=t^3, x=st, y=(u+v)/2, z=(v-u)/2; so L = S^3/mu_3, H_1 = Z/3.
 (b) plumbing: A_2 intersection matrix [[-2,1],[1,-2]] has cokernel Z/3
     (Smith normal form); K = image of {t=s} has weight (1,1) in the
     resolution fan, i.e. meets E1, E2 once each; (1,1) in im(A) => [K]=0,
     and its linking with itself and with the generator is 0 mod 1.
 (c) monodromy: lift the loop K to S^3; it closes up (deck element = 1),
     while the loop image of {s=0} ends at a nontrivial deck translate.
"""
import cmath, math
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

s, t = sp.symbols('s t')
u, v, x = s**3, t**3, s*t
y, z = (u + v) / 2, (v - u) / 2
assert sp.expand(z**2 - (y**2 - x**3)) == 0
assert sp.expand((y - z) * (y + z) - x**3) == 0          # uv = x^3 (A_2)
print("(a) z^2=y^2-x^3 equals C^2/mu_3 (1,-1): ok; {z=0} <-> t^3=s^3")

A = sp.Matrix([[-2, 1], [1, -2]])
snf = smith_normal_form(A, domain=sp.ZZ)
print("(b) SNF of A_2 plumbing:", list(snf.diagonal()), "=> H_1 = Z/%d" % abs(snf[1, 1]))
Ainv = A.inv()
k = sp.Matrix([1, 1])      # K = image of {t=s}: weight (1,1)=e1+e2 in fan
g = sp.Matrix([1, 0])      # image of {s=0}: meets one end curve
pre = Ainv * k
print("    A^-1 (1,1) =", list(pre), "integral:", all(c.is_integer for c in pre))
lk = lambda a, b: sp.Rational(-(a.T * Ainv * b)[0]) % 1
print("    lk(K,K) =", lk(k, k), " lk(K,gen) =", lk(k, g), " lk(gen,gen) =", lk(g, g))

w = cmath.exp(2j * math.pi / 3)
def orbit_rep(p):         # canonical invariants (u,v,x) of a point of S^3
    return (p[0]**3, p[1]**3, p[0]*p[1])
def deck_of_closed_lift(path):
    p0, p1 = path(0.0), path(1.0)
    for k_ in range(3):
        if abs(w**k_ * p0[0] - p1[0]) + abs(w**-k_ * p0[1] - p1[1]) < 1e-9:
            return k_
# K: theta -> (e^{i theta}, e^{i theta})/sqrt2 maps injectively to its image
K_loop = lambda a: (cmath.exp(2j*math.pi*a)/math.sqrt(2), cmath.exp(2j*math.pi*a)/math.sqrt(2))
# check the image loop of K is simple (parameter 0..1 is one traversal)
imgs = [orbit_rep(K_loop(a/60)) for a in range(60)]
simple = min(abs(imgs[i][0]-imgs[j][0])+abs(imgs[i][1]-imgs[j][1])+abs(imgs[i][2]-imgs[j][2])
             for i in range(60) for j in range(i+1, 60)) > 1e-6
# {s=0}: (0, e^{i theta}); its image closes after theta = 2pi/3
G_loop = lambda a: (0j, cmath.exp(2j*math.pi*a/3))
print("(c) K image simple:", simple, " deck(K lift) =", deck_of_closed_lift(K_loop),
      " deck({s=0} lift) =", deck_of_closed_lift(G_loop))
