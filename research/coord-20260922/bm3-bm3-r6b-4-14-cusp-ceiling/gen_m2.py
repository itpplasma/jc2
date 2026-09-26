import json
L=json.load(open('levels_h7free.json'))
f=lambda s: s.replace('**','^')
out=['A = QQ[z,u,h4,h5,h6,h7,b];']
for k in ['c14','A1','A3','A5','A7','A9','r15','r17','r19','r21','r23']: out.append('%s = %s;'%(k,f(L[k])))
rows={15:[],17:['r15'],19:['r15','r17'],21:['r15','r17','r19'],23:['r15','r17','r19','r21'],25:['r15','r17','r19','r21','r23']}
for j,N0 in [(1,25),(3,23),(5,19),(7,17),(9,15)]:
    g=rows[N0]+['A%d'%i for i in range(1,j,2)]+['c14*z-1','b*u-1']
    out.append('I = ideal(%s); stderr << "j>=%d N>=%d unit ideal: " << toString(1 %% I == 0) << endl;'%(','.join(g),j,N0))
out.append('exit 0')
open('ceiling_check.m2','w').write('\n'.join(out)+'\n')
