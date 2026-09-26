# Independent discriminant oracle: trace pairing in the normalization fibre algebra.
K.<v,x>=PolynomialRing(QQ)
L=K.fraction_field()
R.<t>=PolynomialRing(L)
p=t^4-2*t^2-x
q=t^6-3*t^4+3*t^2+v*(t^3-3*t)
def tr(f):
    return sum((f*t^i % p)[i] for i in range(4))
D=matrix(L,4,4,lambda i,j: tr(q^(i+j))).det()
H=v^4+12*v^2*x+4*x^3-4*v^2+12*x^2+12*x+4
expected=-256*x*(x-3)^2*v^4*(x+1)^6*H^2
assert D==expected
assert D!=expected+1
print('trace-pairing discriminant matches; mutated identity rejected')
print('cusp determinants=',[(a,(diff(p,t,2)*diff(q,t,3)-diff(p,t,3)*diff(q,t,2))(t=a).factor()) for a in [-1,1]])
