import json
L=json.load(open('levels_h7free.json'))
f=lambda s: s.replace('**','^')
lines=['ring r=0,(z,u,h4,h5,h6,h7,b),dp;','option(redSB);']
for k in ['c14','A1','A3','A5','A7','A9','A11','r15','r17','r19','r21','r23']: lines.append('poly %s=%s;'%(k,f(L[k])))
rows={15:[],17:['r15'],19:['r15','r17'],21:['r15','r17','r19'],23:['r15','r17','r19','r21'],25:['r15','r17','r19','r21','r23']}
for j in (1,3,5,7,9,11,13):
  lev=['A%d'%i for i in range(1,j,2)]
  for N0 in (15,17,19,21,23,25):
    gens=rows[N0]+lev+['c14*z-1','b*u-1']
    lines.append('ideal I=%s; ideal G=std(I); int d=dim(G); if (G[1]==1) {d=-1;} printf("j>=%d N>=%d : dim %%s",d); kill I,G,d;'%(','.join(gens),j,N0))
lines.append('quit;')
open('ceiling_levels2.sing','w').write('\n'.join(lines)+'\n')
