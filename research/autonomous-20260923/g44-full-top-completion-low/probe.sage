import json
R.<r>=PolynomialRing(QQ)
K.<r>=NumberField(1291756832812537*r^2-314828451840*r+150994944)
Z.<z>=PolynomialRing(K)
data=json.load(open('research/autonomous-20260923/row8c-g44-bracketx-consumer-low/control.json'))
a=Z([K(sage_eval(t,locals={'r':r})) for t in data['a']]);b=Z([K(sage_eval(t,locals={'r':r})) for t in data['b']]);u=z*a;v=z*b
for n in range(1,5):
 I=list(range(max(0,ceil((2-n)/3)),floor((24-n)/4)+1)); J=list(range(max(0,ceil((3-n)/3)),floor((36-n)/4)+1))
 cols=[-3*(z^i).derivative()*v-(n-2)*z^i*v.derivative() for i in I]+[(n-3)*u.derivative()*z^j+2*u*(z^j).derivative() for j in J]
 M=matrix(K,[[c[k] for c in cols] for k in range(15)])
 print('n',n,'variables',len(cols),'rank',M.rank(),'kernel',M.right_kernel().dimension(),flush=True)
 print('kernel',M.right_kernel().basis(),flush=True)
 if n==4:
  extra=matrix(K,[[1 if k==I.index(5) else 0 for k in range(len(cols))],[1 if k==len(I)+J.index(8) else 0 for k in range(len(cols))]])
  T=M.stack(extra); rhs=vector(K,[0]*15+[6*a[5],9*b[8]])
  print('n4 forced top consistency',T.rank(),T.augment(rhs).rank(),flush=True)
