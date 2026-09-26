import json
R.<r>=PolynomialRing(QQ);K.<r>=NumberField(1291756832812537*r^2-314828451840*r+150994944)
C=PolynomialRing(K,['t1','t2','t3','t4','t5','t6','w']);env=dict(zip(C.variable_names(),C.gens()));env['r']=r
T.<x,y>=PolynomialRing(C); P=T(0);Q=T(0)
data=json.load(open('research/autonomous-20260923/g44-full-top-completion-low/jet.json'))
Z.<z>=PolynomialRing(C);env['z']=z
for n in range(5):
 for key in ['U','V']:
  f=Z(sage_eval(data[key][n],locals=env));shift=2 if key=='U' else 3
  for i,c in enumerate(f):
   if c:
    assert 3*i+n-shift>=0
    if key=='U':P+=c*x^i*y^(3*i+n-shift)
    else:Q+=c*x^i*y^(3*i+n-shift)
E=P.derivative(x)*Q.derivative(y)-P.derivative(y)*Q.derivative(x)+x
assert all(3*i-j < -1 for (i,j) in E.dict())
assert P.monomial_coefficient(x^5*y^17)==6*r*env['w']
face=json.load(open('research/autonomous-20260923/row8c-g44-bracketx-consumer-low/control.json'));b8=K(sage_eval(face['b'][8],locals={'r':r}))
assert Q.monomial_coefficient(x^8*y^25)==9*b8*env['w']
assert all(i+j<=22 for i,j in P.dict());assert all(i+j<=33 for i,j in Q.dict())
print('PASS direct bivariate oracle: all bracket defects 0..4 vanish for six free parameters and w; prescribed first off-face top coefficients hold.')
