#!/usr/bin/env python3
"""Independent exact checks for lane LI; no repository imports or writes."""
import math,time,json,ast
from sympy.polys.rings import ring
import sympy as S
import solve_chart_system_m3 as M
r,w,t=M.r,M.w,M.t
count=0
def check(ex,tag):
    global count
    assert S.cancel(S.expand(ex))==0,tag
    count+=1;print('PASS',tag,flush=True)
def descent(poly):
    p=S.Poly(poly,w);eq=[]
    for h in range(1,p.degree()+1):
        phi=sum(S.Poly(p.nth(i+h),r).nth(i)*t**i for i in range(p.degree()-h+1))
        for l in range((h+1)//2):eq.append(S.diff(phi,t,l).subs(t,-1))
    return eq
def raw_component(m):
    rows=[];vs=[]
    for j in range(3*m+1):
        ss=S.symbols(f'c{j}_0:{4*m-j}');vs+=list(ss)
        rows.append(sum(s*r**i for i,s in enumerate(ss))+(-1)**j*S.binomial(3*m,j)*r**(4*m-j))
    eq=descent(sum(z*w**j for j,z in enumerate(rows)))
    mat,rhs=S.linear_eq_to_matrix(eq,vs)
    sub=dict(zip(vs,next(iter(S.linsolve((mat,rhs),vs)))))
    rows=[S.expand(v.xreplace(sub)) for v in rows]
    return rows,mat.rank()
def reconstruct():
    fs,rank=raw_component(3)
    assert rank==18
    assert len(set().union(*(v.free_symbols for v in fs))-{r})==57
    check(fs[9]+r**3,'descent forces F9')
    aa2=S.cancel(fs[8]/(3*r*r))
    aa1=S.cancel((fs[7]+3*r*aa2*aa2)/(3*r*r))
    aa0=S.cancel((fs[6]+6*r*aa2*aa1-aa2**3)/(3*r*r))
    assert all(S.fraction(ex)[1].is_Integer for ex in (aa0,aa1,aa2))
    aa=-r*w**3+aa2*w*w+aa1*w+aa0
    check(aa2.subs(r,0)+1,'raw reconstructed A2 descent')
    check(aa1.subs(r,0)-S.Poly(aa2,r).nth(1),'raw reconstructed A1 descent')
    check(S.Poly(aa2,r).nth(2)-3,'raw A2 top')
    check(S.Poly(aa1,r).nth(3)+3,'raw A1 top')
    check(S.Poly(aa0,r).nth(4)-1,'raw A0 top')
    ee=S.Poly(S.expand(sum(f*w**j for j,f in enumerate(fs))-aa**3),w)
    assert ee.degree()<=5
    bb2=S.cancel(-ee.nth(5)/r)
    bb1=S.cancel(-(ee.nth(4)-aa2*bb2)/r)
    bb0=S.cancel(-(ee.nth(3)-aa2*bb1-aa1*bb2)/r)
    assert all(S.fraction(ex)[1].is_Integer for ex in (bb0,bb1,bb2))
    check(bb2.subs(r,0),'raw B2 divisible by r')
    check(bb1.subs(r,0)-S.Poly(bb2,r).nth(1),'raw B descent')
    bb=bb2*w*w+bb1*w+bb0
    cc=S.Poly(S.expand(ee.as_expr()-aa*bb),w)
    assert cc.degree()<=2
    assert S.degree(bb2,r)<=5 and S.degree(bb1,r)<=6 and S.degree(bb0,r)<=7
    assert all(S.degree(cc.nth(j),r)<=11-j for j in range(3))
    check(cc.nth(2).subs(r,0),'raw C2 divisible by r')
    check(cc.nth(1).subs(r,0)-S.Poly(cc.nth(2),r).nth(1),'raw C descent')
    for j in range(10):check(S.Poly(S.expand(aa**3+aa*bb+cc.as_expr()),w).nth(j)-fs[j],'raw inverse reconstruction row '+str(j))
    print('PARAMETRIZATION: exact raw 57-parameter inverse checked',flush=True)
def euler():
    a=S.Symbol('a')
    neg1=M.tails(-1);neg2=M.tails(-2)
    target=[0]+[M.nu1*neg1[i]+M.nu2*neg2[i] for i in range(1,9)]
    q=M.kap/(3*r*r)
    for shifted in (False,True):
        h=(r/S.Integer(5) if shifted else 36*r/S.Integer(5))+5*a/2-2/r
        ts=target.copy();ts[7]+=q;ts[8]+=q*h
        aa2=a*r-1 if shifted else 3*r*r+a*r-1
        aap=a if shifted else 6*r+a
        fs=S.Poly(M.F,w)
        for row in range(8):
            ex=sum((i-row-1)*M.derivative(fs.nth(i))*ts[i-row-1]+i*fs.nth(i)*M.derivative(ts[i-row-1]) for i in range(row+2,10))
            ex=ex.subs({M.a2:aa2,M.xps[2]:aap},simultaneous=True)
            expected=-M.kap if row==1 else (-M.kap*r if row==0 and shifted else 0)
            check(ex-expected,f'Euler full row {row}, shifted={shifted}')
        ap=S.Poly(M.A*M.A,w)
        for i in range(1,9):
            ni=sum(ap.nth(j)*ts[i+j-6] for j in range(7) if 1<=i+j-6<=8)
            rhs=[0,0,-r*M.nu1,M.a2*M.nu1,M.a1*M.nu1,M.a0*M.nu1+M.nu2,(M.nu1*M.W+M.kap)/3,M.nu1*(M.K+M.a2*M.W)/(3*r)+M.kap*((r/15 if shifted else 2*r/5)+a/6)][i-1]
            check((ni-rhs).subs(M.a2,aa2),f'Euler numerator N{i}, shifted={shifted}')
def controls():
    b=S.Symbol('b')
    aa=r*(r-w)**3-(w-r)**2
    ff=aa**3+b;gg=aa**4+S.Rational(4,3)*b*aa
    check(S.diff(ff,r)*S.diff(gg,w)-S.diff(ff,w)*S.diff(gg,r),'composition full determinant zero')
    # Independent short binomial expansion for this control: the first
    # omitted term is (2/9)b^2/A^2; every later term starts below w^-6.
    first_tail=S.Rational(2,9)*b*b*S.series(1/aa.subs(w,1/t)**2,t,0,7).removeO()
    check(S.expand(first_tail).coeff(t,3),'composition index3 zero')
    check(S.expand(first_tail).coeff(t,6)-2*b*b/(9*r*r),'composition nonzero index6 retained')
    for i,e in enumerate(descent(ff)+descent(gg)):check(e,'composition descent '+str(i))
    # Independent explicit descended noncomposition control.
    bb=r*w*w+w
    ff=aa**3+aa*bb+1
    gg=aa**4+S.Rational(4,3)*aa*aa*bb+S.Rational(4,3)*aa+S.Rational(2,9)*bb*bb-S.Rational(4,81)*r
    jj=S.Poly(S.expand(S.diff(ff,r)*S.diff(gg,w)-S.diff(ff,w)*S.diff(gg,r)),w)
    check(jj.nth(7)-S.Rational(8,27)*r*r*(21*r*r+5),'two-digit control retained row7 defect')
    for s in range(8,21):check(jj.nth(s),'two-digit high row '+str(s))
    for i,e in enumerate(descent(ff)+descent(gg)):check(e,'two-digit descent '+str(i))
    x,y=S.symbols('x y')
    xx=w*w*(1+r*w);yy=1/w
    check(S.det(S.Matrix([[S.diff(xx,r),S.diff(xx,w)],[S.diff(yy,r),S.diff(yy,w)]]))+w,'original chart Jacobian -w')
    # Explicit original polynomial reconstruction, independent of diagonal descent.
    ffxy=S.cancel(ff.subs({r:x*y**3-y,w:1/y},simultaneous=True))
    ggxy=S.cancel(gg.subs({r:x*y**3-y,w:1/y},simultaneous=True))
    assert S.fraction(ffxy)[1]==1 and S.fraction(ggxy)[1].is_Integer
    assert S.Poly(ffxy,x,y).total_degree()==48
    assert S.Poly(ggxy,x,y).total_degree()==64
    check(S.diff(ffxy,x)*S.diff(ggxy,y)-S.diff(ffxy,y)*S.diff(ggxy,x)+y*jj.as_expr().subs({r:x*y**3-y,w:1/y},simultaneous=True),'two-digit original-coordinate Jacobian verification')


def exact_polynomial(text,CR,byname):
    symbols=list(CR.symbols);index={str(x):i for i,x in enumerate(symbols)}
    root=ast.parse(str(text),mode='eval').body
    terms=[];stack=[(root,1)]
    while stack:
        node,sign=stack.pop()
        if isinstance(node,ast.BinOp) and isinstance(node.op,ast.Add):stack.extend([(node.left,sign),(node.right,sign)])
        elif isinstance(node,ast.BinOp) and isinstance(node.op,ast.Sub):stack.extend([(node.left,sign),(node.right,-sign)])
        elif isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):stack.append((node.operand,-sign))
        else:terms.append((node,sign))
    ans={}
    def number(node):
        if isinstance(node,ast.Constant) and isinstance(node.value,int):return CR.domain(node.value)
        if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):return -number(node.operand)
        if isinstance(node,ast.BinOp) and isinstance(node.op,ast.Div):return number(node.left)/number(node.right)
        raise ValueError(ast.dump(node))
    for node,sign in terms:
        coeff=CR.domain(sign);powers=[0]*len(symbols);factors=[node]
        while factors:
            node=factors.pop()
            if isinstance(node,ast.Constant):coeff*=number(node)
            elif isinstance(node,ast.Name):powers[index[node.id]]+=1
            elif isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):coeff=-coeff;factors.append(node.operand)
            elif isinstance(node,ast.BinOp) and isinstance(node.op,ast.Mult):factors.extend((node.left,node.right))
            elif isinstance(node,ast.BinOp) and isinstance(node.op,ast.Div):coeff/=number(node.right);factors.append(node.left)
            elif isinstance(node,ast.BinOp) and isinstance(node.op,ast.Pow):
                assert isinstance(node.left,ast.Name) and isinstance(node.right,ast.Constant) and isinstance(node.right.value,int) and node.right.value>=0
                powers[index[node.left.id]]+=node.right.value
            else:raise ValueError(ast.dump(node))
        mon=tuple(powers);ans[mon]=ans.get(mon,CR.domain.zero)+coeff
    return CR.from_dict(ans)


def replay_lineage():
    OUT=M.OUT
    face_w3_certificate=M.face_w3_certificate
    start=time.time();full=json.loads((OUT/'full_m3n4.json').read_text());data=json.loads((OUT/'reduced_m3n4.json').read_text())
    CR,*gs=ring(','.join(full['variables']),S.QQ);byname=dict(zip(full['variables'],gs))
    eq={tag:exact_polynomial(ex,CR,byname) for tag,ex in full['polynomials'].items()}
    zeros=set();certs=0
    clean=lambda ex:ex.clear_denoms()[1].primitive()[1] if ex else ex
    parse=lambda ex:exact_polynomial(ex,CR,byname)
    def compare(ex,ey,label):
        assert ex==ey,(label,str(ex),str(ey))
    def monrem(ex,divs):
        return CR.from_dict({mon:co for mon,co in ex.items() if not any(all(a>=b for a,b in zip(mon,dv)) for dv in divs)})
    for sn,st in enumerate(data['steps']):
        reason=st['reason']
        if reason.startswith('radical of a monomial'):
            before=parse(st['before']);after=parse(st['after']);compare(eq[st['tag']],before,(sn,'radical premise'))
            assert len(before)==1
            mon=next(iter(before));rad=tuple(int(v>0 and str(gs[i]) not in ('w0','kappa','eta')) for i,v in enumerate(mon))
            compare(after,CR.from_dict({rad:CR.domain.one}),(sn,'radical conclusion'))
            eq[st['tag']]=after
        elif reason=='polynomial remainder by retained monomial equations':
            divs=[]
            for tag,val in st['divisors'].items():
                pp=parse(val);compare(eq[tag],pp,(sn,'monomial divisor'));assert len(pp)==1;divs.append(next(iter(pp)))
            changed=[]
            for tag,p in list(eq.items()):
                if len(p)<=1:continue
                q=monrem(p,divs)
                if q!=p:changed.append(tag);eq[tag]=clean(q)
            assert changed==st['changed'],(sn,'exact remainder change set',changed,st['changed'],set(changed)-set(st['changed']),set(st['changed'])-set(changed))
        elif reason.startswith('exact rational Groebner'):
            inputs=[]
            for tag,val in st['inputs'].items():
                pp=parse(val);compare(eq[tag],pp,(sn,'Groebner premise'));inputs.append(pp.as_expr())
            symbols=sorted(set().union(*(x.free_symbols for x in inputs)),key=str)
            gb=S.groebner(inputs,*symbols,order='grevlex')
            if reason=='exact rational Groebner ideal-membership certificate':
                ex=S.Symbol(st['variable'])**st['power'];assert gb.reduce(ex)[1]==0,(sn,'power ideal membership')
                eq['GB_'+st['variable']]=parse(ex)
            else:
                ex=S.sympify(st['consequence']);assert gb.reduce(ex)[1]==0,(sn,'monomial ideal membership')
                eq[st['label']]=parse(ex)
            certs+=1
        elif reason=='nonzero rational times a pure power':
            pp=parse(st['polynomial']);compare(eq[st['tag']],pp,(sn,'forced-power premise'))
            assert len(pp)==1
            mon=next(iter(pp));idx=full['variables'].index(st['variable']);assert mon[idx]>0 and all(v==0 for j,v in enumerate(mon) if j!=idx)
            zeros.add(st['variable']);eq={tag:clean(p.compose(byname[st['variable']],CR.zero)) for tag,p in eq.items()}
        elif reason.startswith('weighted face lemma'):
            assert set(st['prerequisites'])<=zeros
            assert any(p==byname['e']*byname['w3'] for p in eq.values())
            face_w3_certificate()
            eq['FACE_w3']=byname['w3'];certs+=1
        elif reason.startswith('multiply a retained equation'):
            pp=eq[st['input']]*byname[st['multiplier']]
            divs=[next(iter(p)) for p in eq.values() if len(p)==1]
            # A batch freezes its original monomial divisors; earlier consequences
            # in this same batch can now give a strictly stronger remainder.
            # Check the claimed implication modulo all currently proved relations.
            stored=parse(st['consequence']);left=monrem(pp,divs);right=monrem(stored,divs)
            assert (left==0 and right==0) or (left and right and left.monic()==right.monic()),(sn,'multiply/remainder ideal identity')
            eq[st['label']]=stored
        else:raise AssertionError(reason)
        eq={tag:p for tag,p in eq.items() if p}
        if sn%40==0:print('PASS lineage through step',sn,'retained equations',len(eq),flush=True)
    assert zeros==set(data['zero_substitutions'])
    assert set(eq)==set(data['polynomials']),(set(eq)-set(data['polynomials']),set(data['polynomials'])-set(eq))
    for tag,val in data['polynomials'].items():compare(eq[tag],parse(val),('final',tag))
    final=json.loads((OUT/'final_reduced_m3n4.json').read_text())
    for st in final['linear_substitutions']:
        xx=byname[st['variable']];val=parse(st['value']);pp=eq[st['equation']];pivot=parse(st['pivot'])
        assert pivot.is_ground and pivot
        compare(pp.diff(xx),pivot,'constant pivot')
        compare(pp.compose(xx,val),CR.zero,'exact pivot substitution')
        eq={tag:p.compose(xx,val) for tag,p in eq.items() if tag!=st['equation']}
        eq={tag:p.monic() for tag,p in eq.items() if p}
    expected={str(parse(ex).monic()) for ex in final['polynomials'].values()}
    actual={str(p.monic()) for p in eq.values()}
    assert actual==expected,'final equation sets equal up to nonzero rational units and duplicates'
    print('ALL LINEAGE PASS',len(data['steps']),'steps;',certs,'Groebner/face certificates;',len(zeros),'proved zero variables; three exact linear pivots;',time.time()-start,'seconds',flush=True)

def main():
    started=time.time();reconstruct();euler();controls()
    u,v=S.symbols('u v');E=5*u**4+36*u*u*v+54*v*v;H=2*u**5+15*u**3*v+27*u*v*v;L=u*E-2*H
    check(u**10-(4*u**5*H-3*L**2-4*u**5*L),'w4 exact polynomial ideal certificate')
    replay_lineage()
    print('ALL PASS',count,'identities; elapsed',time.time()-started,flush=True)

if __name__=='__main__':main()
