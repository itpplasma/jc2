R.<x,y>=QQ[]
F=load('research/coord-20260924/r6-noneven-k0/F-anchor.sobj')
print('F total degree:',F.total_degree())
print('F y degree:',F.degree(y))
S.<z>=QQ[]
# Homogeneous degree-six parametrization near t=infinity, with z=1/t.
X=z^2*(1-QQ(2)/3*z-2*z^2+2*z^3)
Y=1-z-QQ(17)/6*z^2+QQ(217)/54*z^3+QQ(8)/3*z^4-QQ(127)/18*z^5
Z=z^6
print('X,Y,Z:',X,Y,Z)
print('Y(0):',Y(0))
print('orders in chart Y=1 at infinity: ord(X/Y)=2, ord(Z/Y)=6')
