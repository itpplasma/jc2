import sys, ast, mpmath as mp
mp.mp.dps=60
s=open(sys.argv[1]).read().strip().rstrip(':').strip()
o=eval(s.replace('^','**'))
par=o[1]; vars_=par[3]; body=par[5][1]
elim,den,nums=body[0][1],body[1][1],body[2]
ev=lambda co,x: mp.polyval(list(reversed(co)),x)
rts=mp.polyroots(list(reversed(elim)),maxsteps=800,extraprec=4000)
ci=vars_.index('c')
out=[]
for a in rts:
    numc,cc=nums[ci][0][1],nums[ci][1]
    out.append(-ev(numc,a)/(cc*ev(den,a)))
for x in sorted(out,key=lambda z:(float(mp.re(z)))):
    print(mp.nstr(x,8), ' |k-1/4|=',mp.nstr(abs(x-0.25),6))
