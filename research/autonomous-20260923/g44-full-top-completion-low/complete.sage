exec(preparse(open('research/autonomous-20260923/g44-full-top-completion-low/probe.sage').read().split('for n in range')[0]))
C=PolynomialRing(K,['t1','t2','t3','t4','t5','t6','w']);pars=C.gens(); W=PolynomialRing(C,'z');zz=W.gen();us=[W(u)];vs=[W(v)];used=0
for n in range(1,5):
 I=list(range(max(0,ceil((2-n)/3)),floor((24-n)/4)+1)); J=list(range(max(0,ceil((3-n)/3)),floor((36-n)/4)+1))
 cols=[-3*(z^i).derivative()*v-(n-2)*z^i*v.derivative() for i in I]+[(n-3)*u.derivative()*z^j+2*u*(z^j).derivative() for j in J]
 M=matrix(K,[[c[k] for c in cols] for k in range(15)])
 cross=sum(((n-i-3)*us[i].derivative()*vs[n-i]-(i-2)*us[i]*vs[n-i].derivative() for i in range(1,n)),W(0))
 rhs=vector(C,[-cross[k] for k in range(15)])
 if n==4:
  M=M.stack(matrix(K,[[1 if k==I.index(5) else 0 for k in range(len(cols))],[1 if k==len(I)+J.index(8) else 0 for k in range(len(cols))]]));rhs=vector(C,list(rhs)+[6*a[5]*pars[-1],9*b[8]*pars[-1]])
 pc=list(M.pivots());pr=list(M.matrix_from_columns(pc).transpose().pivots()); sq=M.matrix_from_rows_and_columns(pr,pc)
 ans=vector(C,[0]*M.ncols());sol=sq.inverse().change_ring(C)*vector(C,[rhs[i] for i in pr])
 for j,k in enumerate(pc):ans[k]=sol[j]
 residual=M.change_ring(C)*ans-rhs
 print('defect',n,'compatibility',list(set(residual)-{C(0)}),flush=True)
 for ker in M.right_kernel().basis():
  ans+=pars[used]*vector(C,list(ker));used+=1
 us.append(sum((ans[k]*zz^i for k,i in enumerate(I)),W(0)));vs.append(sum((ans[len(I)+k]*zz^j for k,j in enumerate(J)),W(0)))
 print('params',used,'terms',sum(len(c.dict()) for c in list(us[-1])+list(vs[-1])),flush=True)
json.dump({'U':[str(q) for q in us],'V':[str(q) for q in vs]},open('research/autonomous-20260923/g44-full-top-completion-low/jet.json','w'),indent=2)
