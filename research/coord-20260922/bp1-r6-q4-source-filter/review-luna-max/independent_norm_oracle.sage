# Sage 10.9. Rebuild q from the Laurent definition and compute its norm
# through a multiplication matrix, not the candidate's t-resultant.
Q.<a0> = PolynomialRing(QQ)
q4 = Q([
 -QQ(31953468400000000000)/77379,
 QQ(54668196128000000000)/232137,
 -QQ(4437535883200000000)/77379,
 QQ(5466054119120000000)/696411,
 -QQ(1408327661944000000)/2089233,
 QQ(27095448318400000)/696411,
 -QQ(90100647081760000)/56409291,
 QQ(8162476858616000)/169227873,
 -QQ(19984696991600)/18803097,
 QQ(11722518220)/696411,
 -QQ(40313792)/232137, 1
])
assert q4.degree()==11 and q4.is_irreducible()
K.<alpha> = NumberField(q4)

def pp(m):
    return sum(binomial(QQ(m)/2,k)*4^k*t^(2*m-3*k)
               for k in range(floor(2*m/3)+1))
T.<t> = PolynomialRing(K)
p = t^4+4*t
q = pp(7)-3*alpha/10*pp(5)+alpha*pp(3)+(70-6*alpha)*pp(1)
q_expanded = (t^14+14*t^11+70*t^8+140*t^5+70*t^2) \
    -3*alpha/10*(t^10+10*t^7+30*t^4+20*t) \
    +alpha*(t^6+6*t^3+6)+(70-6*alpha)*t^2
assert q==q_expanded

# Multiplication by q in K[x][t]/(t^4+4t-x); charpoly_y is the norm.
X.<x> = PolynomialRing(K)
R.<tau> = PolynomialRing(X)
mod = tau^4+4*tau-x
qred = R(q)
cols = []
for j in range(4):
    rem = (qred*tau^j) % mod
    cols.append([rem[i] for i in range(4)])
M = matrix(X,4,4,lambda i,j: cols[j][i])
Y.<y> = PolynomialRing(X)
F = M.charpoly('y')
assert F.degree()==4 and F.leading_coefficient()==1
D = F.discriminant()
assert D.degree()==27
fac = list(D.factor())
fold = [f for f,m in fac if f.degree()==1 and m==1]
rep = [f for f,m in fac if f.degree()==1 and m==4]
cusp = [f for f,m in fac if f.degree()==2 and m==3]
node = [f for f,m in fac if f.degree()==8 and m==2]
assert len(fold)==len(rep)==len(cusp)==len(node)==1
assert fold[0].monic()==X(x+3)
assert cusp[0].monic()==X(x^2-3*x+9)
assert node[0].gcd(node[0].derivative()).degree()==0
assert node[0].gcd(X(x+3)*(x^2-3*x+9)).degree()==0
x0 = -rep[0][0]/rep[0][1]
assert rep[0].monic()==X(x-x0)
assert x0!=-3 and x0^2-3*x0+9!=0
assert (tau^4+4*tau-x0).discriminant()!=0

# Specialize the norm polynomial at x0: one double y-value, two simple ones.
Z.<z> = PolynomialRing(K)
F0 = Z([c(x0) for c in F.list()])
f0 = list(F0.factor())
assert sorted((f.degree(),m) for f,m in f0)==[(1,2),(2,1)]
lin_y = [f for f,m in f0 if f.degree()==1 and m==2][0]
y0 = -lin_y[0]/lin_y[1]

# Verify the two preimages are smooth and have contact exactly two.
U.<u> = PolynomialRing(K)
pU = u^4+4*u
qU = (u^14+14*u^11+70*u^8+140*u^5+70*u^2) \
    -3*alpha/10*(u^10+10*u^7+30*u^4+20*u) \
    +alpha*(u^6+6*u^3+6)+(70-6*alpha)*u^2
h = (pU-x0).gcd(qU-y0).monic()
assert h.degree()==2 and h.gcd(h.derivative()).degree()==0 and h.is_irreducible()
p1,p2 = pU.derivative(),pU.derivative(2)
q1,q2 = qU.derivative(),qU.derivative(2)
assert h.gcd(p1).degree()==0
v = -h[1]-u
assert (p1(u)*q1(v)-p1(v)*q1(u)) % h == 0
n2u = q2(u)*p1(u)-q1(u)*p2(u)
n2v = q2(v)*p1(v)-q1(v)*p2(v)
second = n2u*p1(v)^3-n2v*p1(u)^3
assert h.gcd(second).degree()==0

# Critical-branch check, including the smooth projection fold.
crit = p1.gcd(q1).monic()
assert crit==u^2-u+1 and crit.gcd(p2).degree()==0
cross23 = p2*qU.derivative(3)-q2*pU.derivative(3)
assert crit.gcd(cross23).degree()==0
fold_derivative = q1(-1)
assert fold_derivative!=0

print("Q4: irreducible degree 11; Laurent q agrees with the displayed polynomial")
print("norm-matrix discriminant factor degrees/multiplicities:",
      sorted((f.degree(),m) for f,m in fac))
print("factors: x=-3 fold; x0 multiplicity 4; cusp quadratic multiplicity 3;")
print("degree-eight node factor multiplicity 2, squarefree and disjoint")
print("at x0, y-factor degrees/multiplicities:", sorted((f.degree(),m) for f,m in f0))
print("double-y preimage quadratic irreducible; equal tangent, second derivative differs")
print("two cusps pass derivative tests; q'(-1) norm:", fold_derivative.norm())
print("INDEPENDENT EXACT ORACLE: PASS")
