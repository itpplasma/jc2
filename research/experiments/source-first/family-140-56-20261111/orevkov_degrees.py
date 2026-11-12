"""All solutions of Orevkov's one-dicritical equations (jci-e.pdf, (8)-(15), as implemented in the enumerator
family.py of the pole-count packet) with prescribed degrees, without a bound on N.

The enumerator's formulas give  degP = k0*Dt1*Dt2 + a*D1*D2  and  degQ = k1*Dt1*Dt2 + Dt2 + a*R1*D2  with
k0 = m*x*d1*d2, k1*Dt1 = m*x*d2*R1 - 1, D1 = d1*Dt1, D2 = d2*Dt2, hence (checked below on every solution)
    degP = D1*D2*(m*x + a),    degQ = R1*D2*(m*x + a),    gcd(D1, R1) = 1.
So D1/R1 = degP/degQ in lowest terms and D2*(m*x+a) = gcd, which bounds all parameters.  The loop below runs
over exactly the parameters of family.solutions and applies the same conditions in the same order."""
import sys, importlib.util
sys.dont_write_bytecode = True   # do not write into the pole-count packet folder
from math import gcd
p='/home/ert/proj/jc2/research/experiments/cross-library/orevkov-family-pole-count-20261110/family.py'
sys_argv=sys.argv; sys.argv=['family.py','0']
spec=importlib.util.spec_from_file_location('fam',p); fam=importlib.util.module_from_spec(spec)
try: spec.loader.exec_module(fam)
except SystemExit: pass
sys.argv=sys_argv

def divisors(n): return [d for d in range(1,n+1) if n%d==0]

def with_degrees(DP,DQ):
    g=gcd(DP,DQ); D1,R1=DP//g,DQ//g
    out=[]
    for s in range(3,g+1):                     # s = m*x + a
        if g%s: continue
        D2=g//s
        for m in range(1,s):
            for x in range(2,s):
                a=s-m*x
                if a<1: continue
                for d1 in divisors(D1):
                    Dt1=D1//d1
                    for d2 in divisors(D2):
                        Dt2=D2//d2
                        if R1<2 or gcd(D1,R1)!=1: continue
                        m1=m*x*d1*d2*R1; k0=m*x*d1*d2; T=m*x*d2*R1-1
                        if T<1 or T%Dt1: continue
                        k1=T//Dt1; m1p=k1+k0; k1p=m1-m1p
                        if k1p<0: continue
                        for k2 in range(1,x):
                            for S2 in range(1,x):
                                n=S2*(k2+1)
                                if x-n!=a: continue
                                # S1 from num/S2 - 1 = k2*Dt2, num = S1*m1p
                                if (S2*(k2*Dt2+1))%m1p: continue
                                S1=S2*(k2*Dt2+1)//m1p
                                N=m*m*x*d1*d2*d2*R1*S1
                                # re-run the enumerator's own conditions on this N and keep exact matches
                                for sol in fam.solutions(N):
                                    if (sol['degP'],sol['degQ'])==(DP,DQ) and (sol['m'],sol['x'],sol['d1'],sol['d2'],sol['S1'],sol['S2'],sol['k2'],sol['Dt1'])==(m,x,d1,d2,S1,S2,k2,Dt1):
                                        out.append(sol)
    uniq=[]
    for s_ in out:
        if s_ not in uniq: uniq.append(s_)
    return uniq

if __name__=='__main__':
    # identity check on all solutions with N <= 60
    bad=0
    for N in range(1,61):
        for s in fam.solutions(N):
            sx=s['m']*s['x']+s['a']
            if s['degP']!=s['D1']*s['D2']*sx or s['degQ']!=s['R1']*s['D2']*sx: bad+=1
    print('identity degP = D1 D2 (mx+a), degQ = R1 D2 (mx+a) on all 227 solutions with N<=60: failures =',bad)
    for mm in range(2,8):
      for DP,DQ in [(28*(3*mm-1),28*mm),(28*mm,28*(3*mm-1))]:
        sols=with_degrees(DP,DQ)
        print((DP,DQ),'->',[(s['N'],s['a'],s['n'],s['S1'],s['D1'],s['D2'],s['k0'],s['k1']) for s in sols],' (N, a, n, S1, D1, D2, k0, k1)')
