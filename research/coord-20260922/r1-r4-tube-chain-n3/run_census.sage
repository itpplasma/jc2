load('census.sage')
Tt = QQ['tt'].gen()
def integ(A):  # q = int (t^2-1) A dt, q(0)=0, A given as list of coeffs over K
    Q = K['z']; z = Q.gen()
    a = sum(K(c)*z^i for i,c in enumerate(A))
    qq = ((z^2-1)*a).integral()
    return sum(c*t^i for i,c in enumerate(qq.list()))
models = {'M00': t, 'M01': (t+1)^2, 'M11=B4': t^4-2*t^2, 'L5': t^5-5/2*t^4+5*t^2-5*t}
for nm,q in models.items():
    census(nm, R(q)); realcrit(nm, R(q))
C7 = integ([2+I, -1, 3-2*I, 1, 1+I])        # deg 7, A2 at both +-1 expected
C8 = integ([1, 2*I, -3, 1-I, 2, 1])          # deg 8
print('C7 q =', C7); census('C7', C7)
print('C8 q =', C8); census('C8', C8)
