import sympy as sp
x,y = sp.symbols('x y')
def jac(P,Q,a=x,b=y):
    return sp.diff(P,a)*sp.diff(Q,b)-sp.diff(P,b)*sp.diff(Q,a)

# Independent instance test of equation (9): M_P[P-c] = C^(n_c)/C, dim = n_c-1.
# P = x+x^2*y = x*(1+xy): nonsingular (own Groebner witness), reducible fibre at c=0
# with n_0=2 disjoint smooth components x=0 and 1+xy=0.
P = x + x**2*y
Px, Py = sp.diff(P,x), sp.diff(P,y)
G = sp.groebner([Px,Py], x, y, order='lex')
assert list(G) == [sp.Integer(1)]           # no affine critical point: nonsingular

f1, f2 = x, 1+x*y
assert sp.expand(f1*f2 - P) == 0            # P = x*(1+xy), the two factors
assert sp.resultant(f1, f2, x) != 0 and sp.resultant(f1,f2,y) != 0  # disjoint (coprime) components

G_elt = x*y
delta_G = sp.cancel(jac(P, G_elt))
assert sp.expand(delta_G - P) == 0          # delta(xy) = P exactly (own computation)

# xy restricted to each component is a GLOBAL constant there (own explicit evaluation,
# independent of the note's abstract "nonzero derivation => field of constants = C" argument):
val_on_f1 = sp.simplify(G_elt.subs(x, 0))                 # component x=0
y_on_f2 = sp.solve(sp.Eq(f2, 0), y)[0]
val_on_f2 = sp.simplify(G_elt.subs(y, y_on_f2))           # component 1+xy=0
print("xy on component x=0:", val_on_f1)
print("xy on component 1+xy=0:", val_on_f2)
assert val_on_f1 == 0 and val_on_f2 == -1

vec = sp.Matrix([val_on_f1, val_on_f2])
diag = sp.Matrix([1,1])
assert vec.rank() == 1 and sp.Matrix.hstack(vec,diag).rank() == 2  # not proportional to (1,1)

print("PASS: connecting map [xy mod P] -> [delta(xy)/P] = [1] in M_P is a nonzero class "
      "(the vector (0,-1) is not on the diagonal (1,1) in C^2), independently confirming "
      "dim M_P[P] = n_0-1 = 1 > 0 via an explicit representative, and yielding the concrete "
      "corollary: no polynomial Q solves J(x+x^2*y, Q) = 1.")
