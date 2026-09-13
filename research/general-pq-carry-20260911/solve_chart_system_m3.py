#!/usr/bin/env python3
"""Exact m=3 chart lane; writes only alongside this script. Python/SymPy 1.14.
Run --all for n4 reduction plus n5 setup (several minutes), --eliminate to
replay n4 coefficient reductions, or --n5 for that setup alone. The n4
84-equation residual ideal is OPEN here: this is NOT an UNSAT certificate.
No subprocesses, repository access, network, models, or delegation.
"""
import argparse, json, time
from pathlib import Path
import sympy as S
from sympy.polys.rings import ring
OUT=Path(__file__).resolve().parent/'formal'/'m3'  # committed systems of chart-system-m3-reduction.md
r,w,t=S.symbols('r w t')
a0,a1,a2,W,K,U,Z,L,V=S.symbols('A0 A1 A2 W K U Z L V')
lam,mu,kap,nu1,nu2=S.symbols('lambda2 lambda1 kappa nu1 nu2')
xs=(a0,a1,a2,W,K,U,Z,L,V)
xps=S.symbols('A0p A1p A2p Wp Kp Up Zp Lp Vp')
A=-r*w**3+a2*w**2+a1*w+a0
B=r*W*w**2+K*w+U
C=r*Z*w**2+L*w+V
F=A**3+A*B+C
Q=-r*W*Z*w-W*L-Z*K-a2*W*Z
R=r*W**3
P={0:S.S.One,1:A,2:A*A+S.Rational(2,3)*B,3:F}
P[4]=A**4+S.Rational(4,3)*(A*A*B+A*C)+S.Rational(2,9)*B*B+S.Rational(4,9)*Q-S.Rational(4,81)*R

def derivative(ex):
    return S.diff(ex,r)+sum(S.diff(ex,x)*xp for x,xp in zip(xs,xps))
def jac(X,Y):return S.expand(derivative(X)*S.diff(Y,w)-S.diff(X,w)*derivative(Y))
def check(ex,tag):
    v=S.cancel(S.expand(ex)); assert v==0,(tag,S.factor(v))
    print('PASS',tag,flush=True)
def mul(x,y,N):
    out=[S.S.Zero]*(N+1)
    for i,xi in enumerate(x[:N+1]):
        if xi==0:continue
        for j,yj in enumerate(y[:N-i+1]):
            if yj!=0:out[i+j]+=xi*yj
    return [S.expand(v) for v in out]
def power_series(exponent,N):
    # (1-A2/r*t-A1/r*t^2-A0/r*t^3)^exponent
    h=[0,-a2/r,-a1/r,-a0/r]+[0]*max(0,N-3)
    ans=[S.S.Zero]*(N+1);q=[S.S.One]+[S.S.Zero]*N
    for j in range(N+1):
        for i in range(N+1):ans[i]+=S.binomial(exponent,j)*q[i]
        q=mul(q,h,N)
    return [S.expand(v) for v in ans]
def tails(n,N=8):
    # A^n (1+B/A^2+C/A^3)^(n/3); k Bs and l Cs.
    ans=[S.S.Zero]*(N+1)
    for k in range((3*n+N)//4+1):
        for l in range((3*n+N)//7+1):
            e=n-2*k-3*l; shift=3*n-4*k-7*l
            if e>=0 or shift < -N:continue
            c=S.binomial(S.Rational(n,3),k+l)*S.binomial(k+l,k)
            if c==0:continue
            top=N+shift
            bc=S.Poly((r*W+K*t+U*t*t)**k*(r*Z+L*t+V*t*t)**l,t)
            v=mul([bc.nth(i) for i in range(min(bc.degree(),top)+1)],power_series(e,top),top)
            c*=(-r)**e
            for i in range(1,N+1):
                if 0<=i+shift<len(v):ans[i]+=c*v[i+shift]
    return [S.factor(v) for v in ans]
def prefixes(n):
    dom=S.QQ.frac_field(r,*xs)
    ans=0
    for k in range(3*n//4+1):
        for l in range(3*n//7+1):
            if 3*n-4*k-7*l<0:continue
            c=S.binomial(S.Rational(n,3),k+l)*S.binomial(k+l,k)
            if c==0:continue
            e=n-2*k-3*l
            q=A**e*B**k*C**l if e>=0 else S.div(B**k*C**l,A**(-e),w,domain=dom)[0]
            ans+=c*q
    return S.expand(ans)
def residual_rows(n=4, modes=None):
    if modes is None:modes={2:lam,1:mu} if n==4 else {4:S.Symbol('lambda4'),2:lam,1:mu}
    ts=tails(n)
    for j,c in modes.items():ts=[S.factor(a+c*b) for a,b in zip(ts,tails(j))]
    fs=S.Poly(F,w)
    rows=[]
    for s in range(8):
        row=sum((i-s-1)*derivative(fs.nth(i))*ts[i-s-1]+i*fs.nth(i)*derivative(ts[i-s-1]) for i in range(s+2,10))
        rows.append(S.factor(row))
    return ts,rows

def generic():
    start=time.time()
    check(prefixes(1)-P[1],'P1 exact binomial quotient')
    check(prefixes(2)-P[2],'P2 exact binomial quotient')
    check(prefixes(4)-P[4],'P4 exact binomial quotient')
    check(P[4].subs(V,V+3*mu/4)-P[4]-mu*A,'lambda1 removal by F translation')
    ts,rows=residual_rows()
    J=S.Poly(jac(F,P[4]+lam*P[2]+mu*P[1]),w)
    for s in range(21):check(J.nth(s)-(rows[s] if s<8 else 0),'direct/tail Jacobian row '+str(s))
    data={'scope':'m=3,n=4; generic coefficient functions; primes are independent derivative jets','symbols':list(map(str,(r,*xs,*xps,lam,mu,kap))), 'A':str(A),'B':str(B),'C':str(C),'P4':str(P[4]),'tails':[str(v) for v in ts[1:]],'rows':[str(v) for v in rows]}
    (OUT/'generic_m3n4.json').write_text(json.dumps(data,indent=2)+'\n')
    with (OUT/'generic_m3n4.txt').open('w') as out:
        for i,v in enumerate(ts[1:],1):out.write(f't{i} = {v}\n\n')
        for i,v in enumerate(rows):out.write(f'J{i} = {v}\n\n')
    print('GENERIC COMPLETE',time.time()-start,flush=True)
    return ts,rows

def make_numerators(ts):
    X,Y=S.symbols('X Y')
    ts=[v.subs(mu,0) for v in ts]
    aas=S.Poly(A*A,w)
    ns=[S.S.Zero]
    for i in range(1,9):
        ex=sum(aas.nth(j)*ts[i+j-6] for j in range(7) if 1<=i+j-6<=8)
        ex=S.factor(ex.subs({K:r*Y-a2*W,L:r*X-a2*Z},simultaneous=True))
        ns.append(ex)
        print('N',i,'=',ex,flush=True)
        print('DEN',S.fraction(ex)[1],flush=True)
    (OUT/'numerators.json').write_text(json.dumps({'variables':list(map(str,(r,a0,a1,a2,W,Y,U,Z,X,V,lam))), 'N':[str(v) for v in ns[1:]]},indent=2)+'\n')

    return ns[1:]

def coefficient_system(ns):
    X,Y=S.symbols('X Y')
    names='a b d e f g h '+' '.join(f'w{i}' for i in range(5))+' '+' '.join(f'y{i}' for i in range(6))+' '+' '.join(f'u{i}' for i in range(8))+' '+' '.join(f'z{i}' for i in range(9))+' '+' '.join(f'x{i}' for i in range(10))+' '+' '.join(f'v{i}' for i in range(12))+' lambda2 nu1 nu2 kappa eta'
    CR,*gens=ring(names,S.QQ);PP=dict(zip(names.split(),gens));RR,rr=ring('r',CR)
    c=lambda name:RR(PP[name])
    poly=lambda prefix,N:sum((c(prefix+str(i))*rr**i for i in range(N+1)),RR.zero)
    values={r:rr,a0:c('e')*rr**3+c('f')*rr**2+c('g')*rr+c('h'),a1:c('b')*rr**2+c('d')*rr+c('a'),a2:c('a')*rr-1,W:poly('w',4),Y:poly('y',5),U:poly('u',7),Z:poly('z',8),X:poly('x',9),V:poly('v',11),lam:c('lambda2')}
    def ev(expr):
        num,den=S.fraction(expr);assert den.is_Integer
        pows={g:[RR.one] for g in values};val=RR.zero
        for ex,co in S.Poly(num,*values).terms():
            term=RR(S.Rational(co))
            for g,powr in zip(values,ex):
                while len(pows[g])<=powr:pows[g].append(pows[g][-1]*values[g])
                term*=pows[g][powr]
            val+=term
        return val/den
    rhs=[RR.zero,RR.zero,-rr*c('nu1'),values[a2]*c('nu1'),values[a1]*c('nu1'),values[a0]*c('nu1')+c('nu2'),(c('nu1')*values[W]+c('kappa'))/3,c('nu1')*values[Y]/3+c('kappa')*(rr/15+c('a')/6)]
    eqs={}
    for i,expr in enumerate(ns,1):
        val=ev(expr)-rhs[i-1]
        for mon,co in sorted(val.items()):
            if co:eqs[f'N{i}_r{mon[0]}']=co.clear_denoms()[1].primitive()[1]
        print('ROW',i,'degree',val.degree(),'equations',len(val),'terms',sum(len(co) for co in val.values()),flush=True)
    eqs['nonzero']=PP['eta']*PP['kappa']-1
    (OUT/'full_m3n4.json').write_text(json.dumps({'scope':'EXACT equivalent complete normalized m3n4 system, lambda1 removed by target translation, w_old=w+r; no zero strata discarded','variables':names.split(),'A':str(values[a0].as_expr()+values[a1].as_expr()*w+values[a2].as_expr()*w*w-rr.as_expr()*w**3),'degrees':{'W':4,'Y':5,'U':7,'Z':8,'X':9,'V':11},'polynomials':{k:str(v.as_expr()) for k,v in eqs.items()},'numerator_rhs':[str(v.as_expr()) for v in rhs]},indent=2)+'\n')
    print('SAVED',len(eqs),'equations',len(gens),'variables',sum(len(e) for e in eqs.values()),'terms',flush=True)
    for label,ex in eqs.items():
        if len(ex)<=6:print('SMALL',label,ex,flush=True)

    return CR,PP,eqs,names,gens

def face_w3_certificate():
    X,Y=S.symbols('X Y')
    exsub={K:r*Y-a2*W,L:r*X-a2*Z}
    gens=(a0,a1,a2,W,Y,U,Z,X,V,r,w)
    weights=(4,4,2,6,6,10,10,12,14,2,1)
    for label,ex,bound in [('F',F,15),('P4',P[4],20),('P2',P[2],20),('A',A,20)]:
        pp=S.Poly(S.expand(ex.subs(exsub,simultaneous=True)),*gens)
        mx=max(sum(i*j for i,j in zip(mon,weights)) for mon,co in pp.terms())
        assert mx<=bound,(label,mx)
        print('PASS face support',label,mx,flush=True)
    v,s,b,z,u,x,d2,d1,d0=S.symbols('v s b z u x d2 d1 d0')
    M=-v**3+b*v
    f=M**3+M*(z*v*v+u)+x*v
    corr=d2*v*v+d1*v+d0
    for deg,var,subs in [(8,d2,{}),(7,d1,{d2:0}),(6,d0,{d2:0,d1:0})]:
        check(S.expand(((M+corr)**3-M**3).subs(subs)).coeff(v,deg)-3*var,'cube comparison degree '+str(deg))
    check(S.expand(f-M**3).coeff(v,5)+z,'face W3 forced zero')
    ff=S.Function('f')(v);gg=S.Function('g')(v)
    # r=s^2,w=s*v gives determinant of chart map 2s^2.
    j=S.diff(s**15*ff,s)*S.diff(s**20*gg,v)-S.diff(s**15*ff,v)*S.diff(s**20*gg,s)
    check(j/(2*s*s)-S.Rational(5,2)*s**32*(3*ff*S.diff(gg,v)-4*S.diff(ff,v)*gg),'weighted Jacobian face')
    print('FACE CERTIFICATE PASS: the e=0 face forces W3=0, and e*W3=0 handles its complement',flush=True)

def scalar_certificate(ns):
    X,Y=S.symbols('X Y');a,h=S.symbols('a h')
    sub={r:0,a2:-1,a1:a,a0:h};q=[S.factor(v.subs(sub,simultaneous=True)) for v in ns]
    E=18*U*Z+18*V*W+2*W**3+18*a*W*Z+27*lam*Z
    Ktarget=W*(W*W*(4*U+2*a*W+3*lam)-18*Z*Z)
    check(81*(3*q[6]+q[3]*W)-Ktarget-(2*U+4*a*W)*E,'nonzero scalar boundary factor W0')
    print('PROVED W(0)!=0 for every complete kappa!=0 solution',flush=True)

def eliminate(CR,PP,eqs,names,gens):
    substitutions={};steps=[]

    def clean(e):
        return e.clear_denoms()[1].primitive()[1] if e else e
    while True:
        # Written weighted-face lemma, with its exact previously proved prerequisites.
        required={'v11','x9','z8','u7','y5','v10','w4','x8','z7','u6','v9','x7','y4','z6','v8'}
        if 'w3' not in substitutions and required.issubset(substitutions) and any(ex==PP['e']*PP['w3'] for ex in eqs.values()):
            face_w3_certificate()
            steps.append({'reason':'weighted face lemma in candidate P10, exact support/identity replay in solve_m3.py','variable':'w3','value':'0','prerequisites':sorted(required),'product':'e*w3=0'})
            eqs['FACE_w3']=PP['w3']
            print('FACE FORCE w3=0; e*w3=0 and weight (2,1) cube comparison',flush=True)
        # Radicalize single monomials over C, retaining their unions of strata.
        for tag,ex in list(eqs.items()):
            if len(ex)==1:
                mon,co=next(iter(ex.items())); rad=tuple(int(i>0 and str(gens[j]) not in ('w0','kappa','eta')) for j,i in enumerate(mon))
                if rad!=mon:
                    steps.append({'reason':'radical of a monomial over C; w0,kappa,eta are proved nonzero','tag':tag,'before':str(ex.as_expr()),'after':str(CR.from_dict({rad:CR.domain.one}).as_expr())})
                    eqs[tag]=CR.from_dict({rad:CR.domain.one})
        # Reduce by exact monomial equations while retaining those equations.
        monos=[(tag,next(iter(ex))) for tag,ex in eqs.items() if len(ex)==1]
        changed=[]
        for tag,ex in list(eqs.items()):
            if len(ex)<=1:continue
            reduced=CR.from_dict({mon:co for mon,co in ex.items() if not any(all(a>=b for a,b in zip(mon,div)) for _,div in monos)})
            if reduced!=ex:changed.append(tag);eqs[tag]=clean(reduced)
        if changed:
            steps.append({'reason':'polynomial remainder by retained monomial equations','divisors':{tag:str(eqs[tag].as_expr()) for tag,_ in monos},'changed':changed.copy()})
            print('MONOMIAL REDUCTION',len(changed),'equations',flush=True)
            eqs={tag:ex for tag,ex in eqs.items() if ex}
        if any(ex and ex.is_ground for ex in eqs.values()):
            print('UNSAT: nonzero constant in the exact reduced ideal',flush=True)
            break
        candidates=[]
        for tag,ex in eqs.items():
            if len(ex)!=1:continue
            mon,co=next(iter(ex.items()));active=[i for i,n in enumerate(mon) if n]
            if len(active)==1:
                idx=active[0];candidates.append((str(gens[idx]),idx,tag,mon[idx],co))
        if not candidates:
            # Exact small-system Groebner radical certificates, no specialization.
            groups={}
            for tag,ex in eqs.items():
                active=tuple(i for i in range(len(gens)) if ex.degree(gens[i])>0)
                if 1<len(active)<=5:groups.setdefault(active,[]).append((tag,ex))
            for active,seed in sorted(groups.items(),key=lambda item:len(item[0])):
                items=[(tag,ex) for tag,ex in eqs.items() if all(ex.degree(gens[i])<=0 for i in range(len(gens)) if i not in active)]
                if len(items)<2 or sum(len(ex) for _,ex in items)>120:continue
                sx=[S.Symbol(str(gens[i])) for i in active]
                gb=S.groebner([ex.as_expr() for _,ex in items],*sx,order='grevlex')
                print('GROEBNER', [tag for tag,_ in items],'basis size',len(gb),'terms',sum(len(S.Poly(p,*sx).terms()) for p in gb),flush=True)
                known=[next(iter(ex)) for ex in eqs.values() if len(ex)==1]
                newmonomial=False
                for expr in gb:
                    pp=CR.from_expr(expr)
                    if len(pp)!=1:continue
                    mm=next(iter(pp));rad=tuple(int(v>0) for v in mm)
                    if any(all(a>=b for a,b in zip(rad,old)) for old in known):continue
                    if sum(rad)<=1:continue
                    label='GBM_'+str(len(steps))
                    eqs[label]=pp
                    steps.append({'reason':'exact rational Groebner monomial consequence','inputs':{tag:str(ex.as_expr()) for tag,ex in items},'consequence':str(expr),'label':label})
                    print('RETAIN PRODUCT',expr,flush=True)
                    known.append(rad);changed.append(label);newmonomial=True
                for idx,x in zip(active,sx):
                    for power in range(1,21):
                        if gb.reduce(x**power)[1]==0:
                            name=str(gens[idx]); tag='GB_'+name
                            print('RADICAL FORCE',name,'power',power,flush=True)
                            steps.append({'reason':'exact rational Groebner ideal-membership certificate','inputs':{tag:str(ex.as_expr()) for tag,ex in items},'power':power,'variable':name,'value':'0'})
                            eqs[tag]=gens[idx]**power
                            candidates.append((name,idx,tag,power,S.S.One))
                            break
                if candidates or newmonomial:break
            if not candidates:
                if changed:continue
                # Sparse exact multiples reduced by retained monomial relations.
                mm=[next(iter(ex)) for ex in eqs.values() if len(ex)==1]
                multipliers=sorted({i for mon in mm for i,v in enumerate(mon) if v})
                made=[]
                for tag,ex in list(eqs.items()):
                    if not 2<=len(ex)<=16:continue
                    for idx in multipliers:
                        product=ex*gens[idx]
                        red=CR.from_dict({mon:co for mon,co in product.items() if not any(all(a>=b for a,b in zip(mon,dv)) for dv in mm)})
                        if not red or len(red)>=len(ex):continue
                        active=[i for i in range(len(gens)) if red.degree(gens[i])>0]
                        if len(active)>5:continue
                        red=clean(red)
                        if any(red==p or red==-p for p in eqs.values()):continue
                        label='MUL_'+str(len(steps));eqs[label]=red;made.append(label)
                        steps.append({'reason':'multiply a retained equation and reduce by retained monomial equations','input':tag,'multiplier':str(gens[idx]),'consequence':str(red.as_expr()),'label':label})
                        print('MULTIPLY CONSEQUENCE',tag,'*',gens[idx],'=>',red,flush=True)
                if made:continue
                break
        unique={v[0]:v for v in candidates}
        for name,idx,tag,power,co in unique.values():
            print('FORCE',tag,co,'*',name,'^',power,'=0',flush=True)
            steps.append({'tag':tag,'polynomial':str(eqs[tag].as_expr()),'variable':name,'value':'0','reason':'nonzero rational times a pure power'})
            substitutions[name]='0'
        replacements=[(gens[v[1]],CR.zero) for v in unique.values()]
        eqs={tag:clean(ex.compose(replacements)) for tag,ex in eqs.items()}
        eqs={tag:ex for tag,ex in eqs.items() if ex}
        print('REMAIN',len(eqs),'eqs',len(substitutions),'zero vars',sum(len(ex) for ex in eqs.values()),'terms',flush=True)
    print('DONE ZERO ELIMINATION',substitutions,flush=True)
    for label,ex in eqs.items():
        if len(ex)<=12:print('SMALL',label,ex,flush=True)
    (OUT/'reduced_m3n4.json').write_text(json.dumps({'scope':'Equivalent complete m3n4 system after proved all-stratum reductions; w0,kappa,eta nonzero', 'status':'UNSAT' if any(ex and ex.is_ground for ex in eqs.values()) else 'OPEN', 'zero_substitutions':substitutions, 'variables':[x for x in names.split() if x not in substitutions], 'polynomials':{k:str(v.as_expr()) for k,v in eqs.items()},'steps':steps},indent=2)+'\n')

    return eqs,substitutions,steps

def final_reduce():
    data=json.loads((OUT/'reduced_m3n4.json').read_text())
    vs=S.symbols(' '.join(data['variables']));CR,*gs=ring(','.join(data['variables']),S.QQ);dct=dict(zip(data['variables'],gs))
    eq={tag:CR.from_expr(S.sympify(ex)) for tag,ex in data['polynomials'].items()}
    sub=[]
    def clean(ex):
        if not ex:return ex
        return ex.monic()
    for name,tag in [('nu1','N4_r0'),('nu2','N6_r0'),('kappa','N7_r0')]:
        x=dct[name];q=eq[tag];c=q.diff(x)
        assert c.is_ground and c!=0,(name,c)
        value=clean(x-q/c) if False else x-q/c
        assert value.diff(x)==0
        sub.append({'variable':name,'equation':tag,'pivot':str(c.as_expr()),'value':str(value.as_expr())})
        print('LINEAR ELIMINATE',name,'=',value,flush=True)
        eq={k:clean(v.compose(x,value)) for k,v in eq.items() if k!=tag}
        eq={k:v for k,v in eq.items() if v}
    unique={}
    for tag,v in eq.items():
        key=str(v)
        if key not in unique:unique[key]=(tag,v)
    eq={tag:v for tag,v in unique.values()}
    removed={v['variable'] for v in sub};names=[s for s in data['variables'] if s not in removed]
    for v in eq.values():assert not any(v.degree(dct[x])>0 for x in removed)
    result={'scope':'EXACT equivalent complete normalized m3n4 system after 27 proved zero coefficients and three constant-pivot eliminations','status':'OPEN','variables':names,'polynomials':{tag:str(ex.as_expr()) for tag,ex in eq.items()},'zero_substitutions':data['zero_substitutions'],'linear_substitutions':sub,'steps':data['steps'],'original_reduction_file':'reduced_m3n4.json','kappa_nonzero':'The retained nonzero equation is eta times the eliminated kappa expression minus 1. w0!=0 follows, and no other coefficient is assumed nonzero.'}
    (OUT/'final_reduced_m3n4.json').write_text(json.dumps(result,indent=2)+'\n')
    print('FINAL REDUCED',len(eq),'equations',len(names),'variables',sum(len(ex) for ex in eq.values()),'monomial terms',flush=True)

def setup_n5():
    start=time.time();X,Y=S.symbols('X Y');l4=S.Symbol('lambda4')
    qbb=-r*W*W*w-2*W*K-a2*W*W
    sig=S.Poly(S.expand(B*B-A*qbb),w);ee=sig.nth(2)/r
    q3=B*qbb-r*W*ee*w-W*sig.nth(1)-(K+a2*W)*ee
    qcc=-r*Z*Z*w-2*Z*L-a2*Z*Z
    p5=A**5+S.Rational(5,3)*(A**3*B+A*A*C)+S.Rational(5,9)*A*B*B+S.Rational(10,9)*B*C+S.Rational(5,9)*qcc-S.Rational(5,81)*q3-S.Rational(5,27)*r*W*W*Z
    check(prefixes(5)-p5,'n5 exact multinomial quotient')
    check(p5.subs(V,V+3*lam/5)-p5-lam*P[2],'n5 target translation removes lambda2')
    pp=S.cancel(p5.subs({K:r*Y-a2*W,L:r*X-a2*Z},simultaneous=True))
    assert S.fraction(pp)[1].is_Integer
    print('PASS n5 polynomiality after exact descent variables',flush=True)
    ts,rows=residual_rows(5,{4:l4,1:mu})
    jj=S.Poly(jac(F,p5+l4*P[4]+mu*A),w)
    for row in range(24):check(jj.nth(row)-(rows[row] if row<8 else 0),'n5 direct/tail determinant row '+str(row))
    ns=[];ap=S.Poly(A*A,w)
    for i in range(1,9):
        ni=sum(ap.nth(j)*ts[i+j-6] for j in range(7) if 1<=i+j-6<=8)
        ni=S.factor(ni.subs({K:r*Y-a2*W,L:r*X-a2*Z},simultaneous=True))
        assert S.fraction(ni)[1].is_Integer,(i,S.fraction(ni)[1])
        ns.append(ni)
        print('PASS n5 polynomial numerator',i,'terms',len(S.Add.make_args(S.expand(ni))),flush=True)
    data={'scope':'Complete m3n5 high-row form modulo determinant-zero target shears, lambda2 removed bijectively. Eight residual rows retained; NO inconsistency or solution claim.','P5':str(pp),'variables':list(map(str,(r,a0,a1,a2,W,Y,U,Z,X,V,l4,mu,nu1,nu2,kap))), 'N':[str(v) for v in ns], 'raw_tail_row_variables':list(map(str,(r,*xs,*xps,l4,mu))), 'tail_rows':[str(v) for v in rows], 'shifted_rhs':['0','0','-r*nu1','A2*nu1','A1*nu1','A0*nu1+nu2','nu1*W/3+kappa/3','nu1*Y/3+kappa*(r/15+a/6)'],'coefficient_budgets':{'A2':'a*r-1','A1':'b*r**2+d*r+a','A0':'e*r**3+f*r**2+g*r+h','W':4,'Y':5,'U':7,'Z':8,'X':9,'V':11},'nonzero':'eta*kappa-1=0'}
    (OUT/'reduced_m3n5_formulas.json').write_text(json.dumps(data,indent=2)+'\n')
    print('N5 SETUP COMPLETE',time.time()-start,flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--all',action='store_true',help='reproduce n4 reduction and n5 complete setup')
    parser.add_argument('--generic',action='store_true',help='n4 generic row/projection identities only')
    parser.add_argument('--eliminate',action='store_true',help='reuse exact numerator JSON for n4 reduction')
    parser.add_argument('--n5',action='store_true',help='n5 complete setup only')
    args=parser.parse_args();started=time.time()
    if args.n5:setup_n5();return
    if args.eliminate:
        ns=[S.sympify(v) for v in json.loads((OUT/'numerators.json').read_text())['N']]
    else:
        ts,rows=generic()
        if args.generic:return
        ns=make_numerators(ts)
    scalar_certificate(ns)
    CR,PP,eqs,names,gens=coefficient_system(ns)
    eliminate(CR,PP,eqs,names,gens)
    final_reduce()
    if args.all:setup_n5()
    print('RUN COMPLETE',time.time()-started,'seconds',flush=True)
if __name__=='__main__':main()
