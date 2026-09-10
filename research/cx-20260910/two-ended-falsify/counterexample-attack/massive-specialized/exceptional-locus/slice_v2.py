"""Exact complex affine-line sections of the HIGH-coefficient exceptional locus.

No division by high-parameter pivots: full tail determinants and exact Sylvester
resultants retain rank/degree drops. All coefficients and operations are over QQ.
"""
import argparse, hashlib, itertools, json, signal, time
from pathlib import Path
from flint import fmpq, fmpq_poly as P

HS=(1,2,4,5,6,7,8,0)

def enc(p): return [str(c) for c in p.coeffs()]
def dec(a): return P([fmpq(c) for c in a])
def det(m):
    m=[r[:] for r in m]; n=len(m); old=P([1]); sign=1
    if not n:return old
    for k in range(n-1):
        pivot=next((i for i in range(k,n) if m[i][k]),None)
        if pivot is None:return P([])
        if pivot!=k:m[pivot],m[k]=m[k],m[pivot];sign=-sign
        v=m[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                q,r=divmod(m[i][j]*v-m[i][k]*m[k][j],old)
                if r:raise ArithmeticError('Bareiss division not exact')
                m[i][j]=q
            m[i][k]=P([])
        old=v
    return sign*m[-1][-1]

def series(f,e,K):
    if K<0:return []
    v=[P([1])]+[P([]) for _ in range(K)]
    nz=[(j,c) for j,c in enumerate(f) if j and c]
    for k in range(1,K+1):
        total=P([])
        for j,c in nz:
            if j>k:break
            total+=((e+1)*j-k)*c*v[k-j]
        v[k]=total/k
    return v

def build(alpha,beta,a,b,base,direction):
    n=6*beta; root=[0]*(beta+1);root[0]=1;root[alpha]=b;root[beta]=a;v=[1]
    for _ in range(6):
        w=[0]*(len(v)+beta)
        for i,c in enumerate(v):
            for j,d in enumerate(root):
                if d:w[i+j]+=c*d
        v=w
    f=[P([c]) for c in v]
    for i,(u,d) in enumerate(zip(base,direction)):f[i+2]+=P([u,d])
    # Rows beta are omitted: their h=10 column is 1, whereas h=10 vanishes
    # at beta+1 by the depressed t^(n-1) coefficient. h>=11 also vanish.
    rows=list(range(1,beta))+[beta+1]
    out=[]
    for sy in (0,1):
        ff=f[:];ff[n-1]+=sy;mat=[[P([]) for _ in HS] for _ in rows]
        for j,h in enumerate(HS):
            k0=beta*(9-h);v=series(ff,fmpq(9-h,6),k0+max(rows))
            for i,l in enumerate(rows):mat[i][j]=v[k0+l]
        out.append(mat)
    return rows,out[0],[[q-p for p,q in zip(r,s)] for r,s in zip(*out)]

def interpolate(values):
    out=[P([]) for _ in values]
    for k,v in enumerate(values):
        basis=P([1]);den=1
        for j in range(len(values)):
            if j!=k:basis*=P([-j,1]);den*=k-j
        for j,c in enumerate(basis.coeffs()):out[j]+=v*(c/den)
    while out and not out[-1]:out.pop()
    return out

def minor(m,d,indices):
    # Only h=0,1,2,4 depend on sy in these rows, so degree <=4.
    return interpolate([det([[m[i][j]+k*d[i][j] for j in range(8)] for i in indices]) for k in range(5)])

def sylvester(f,g):
    if not f or not g:return P([])
    a,b=len(f)-1,len(g)-1
    if a==0 and b==0:return f[0].gcd(g[0])
    if a==0:return f[0]**b
    if b==0:return g[0]**a
    rows=[]
    for shift in range(b):rows.append([P([])]*shift+list(reversed(f))+[P([])]*(b-1-shift))
    for shift in range(a):rows.append([P([])]*shift+list(reversed(g))+[P([])]*(a-1-shift))
    return det(rows)

def monic(p):return p/p.leading_coefficient() if p else p

def fixed_rank_drop(m):
    # Gcd of ALL maximal minors is exactly the rank<4 locus on this A1.
    g=P([]);visited=0
    for rows in itertools.combinations(range(len(m)),4):
        q=det([[m[i][j] for j in (3,4,5,6)] for i in rows]);g=g.gcd(q);visited+=1
        if g.degree()==0:break
    return monic(g),visited

def ytrim(a):
    while a and not a[-1]:a.pop()
    return a

class SplitLocus(Exception):
    pass

def ygcd(f,g,q):
    # Pseudo-remainders use no expensive inverses in large number algebras.
    # A nonunit leading coefficient splits the squarefree parameter locus.
    f=ytrim([v%q for v in f]);g=ytrim([v%q for v in g])
    while g:
        r=f[:];gg=g[-1].gcd(q)
        if gg.degree()!=0:raise SplitLocus(monic(gg))
        while len(r)>=len(g):
            shift=len(r)-len(g);v=r[-1];lead=g[-1]
            r=[c*lead%q for c in r]
            for j,c in enumerate(g):r[shift+j]=(r[shift+j]-v*c)%q
            ytrim(r)
        f,g=g,r
    if f:
        divisor=f[-1].gcd(q)
        if divisor.degree()!=0:raise SplitLocus(monic(divisor))
    return f

def run(alpha,beta,a,b,base,direction,extra=True,projection_only=False,checkpoint=None):
    start=time.monotonic();rows,m,d=build(alpha,beta,a,b,base,direction);print('BUILT',time.monotonic()-start,flush=True)
    first=tuple(range(8));second=tuple(range(7))+(len(rows)-1,)
    f=minor(m,d,first);g=minor(m,d,second)
    print('PENCILS',time.monotonic()-start,[len(v) for v in (f,g)],flush=True);rankdrop,rankminors=fixed_rank_drop(m)
    print('RANK',time.monotonic()-start,flush=True);result=sylvester(f,g);factors=[];print('RESULTANT',time.monotonic()-start,result.degree(),flush=True)
    projected=result;projection_steps=[];cache={first:f,second:g}
    if result and extra:
        for indices in itertools.combinations(range(len(rows)),8):
            if indices in (first,second):continue
            h=minor(m,d,indices);cache[indices]=h
            eliminant=sylvester(f,h);projected=monic(projected.gcd(eliminant))
            projection_steps.append({'rows':[rows[i] for i in indices],'eliminant':enc(eliminant),'gcd_degree':projected.degree()})
            print('REFINED',projected.degree(),time.monotonic()-start,flush=True)
            if projected.degree()<=1:break
    checkpoint_data={'schema':'jc2-exceptional-high-line/1','alpha':alpha,'beta':beta,'a':a,'b':b,'base':base,'direction':direction,'domain':'high_i=base_i+direction_i*T, T in C; all six low coefficients in C','rows':rows,'first':[enc(v) for v in f],'second':[enc(v) for v in g],'sylvester':enc(result),'projected_gcd':enc(projected),'projection_steps':projection_steps,'fixed_four_column_rank_drop':enc(rankdrop),'rank_drop_minors_checked':rankminors,'seconds':time.monotonic()-start,'status':'PROJECTED_LOCUS_LIFT_PENDING','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    if checkpoint:Path(checkpoint).write_text(json.dumps(checkpoint_data,indent=2)+'\n')
    if projection_only:return checkpoint_data
    if projected:
        # Squarefree factorization only. Regular-gcd pivot splitting below
        # stratifies reducible root sets exactly, without costly Q factorization.
        _,ff=projected.factor_squarefree();pending=[(monic(q),mult) for q,mult in ff]
        print('SQUAREFREE',[(q.degree(),v) for q,v in pending],time.monotonic()-start,flush=True)
        while pending:
            q,mult=pending.pop()
            try:
                common=ygcd(f,g,q);record={'factor':enc(q),'multiplicity':mult,'two_pencil_common_degree':len(common)-1}
                tested=2
                if extra and len(common)>1:
                    for indices in itertools.combinations(range(len(rows)),8):
                        if indices in (first,second):continue
                        if indices not in cache:cache[indices]=minor(m,d,indices)
                        common=ygcd(common,cache[indices],q);tested+=1
                        if len(common)==1:break
                record.update({'all_selected_minors_tested':tested,'remaining_common_degree':len(common)-1,'common_polynomial_y':[enc(v) for v in common], 'status':'EXCLUDED_BY_SELECTED_TAIL_MINORS' if len(common)==1 else 'NECESSARY_LOCUS_REMAINS'})
                factors.append(record)
            except SplitLocus as split:
                divisor=split.args[0];quotient,remainder=divmod(q,divisor)
                assert not remainder and divisor.degree()>0 and quotient.degree()>0
                pending.extend([(monic(divisor),mult),(monic(quotient),mult)])
    return {'schema':'jc2-exceptional-high-line/1','alpha':alpha,'beta':beta,'a':a,'b':b,'base':base,'direction':direction,'domain':'high_i=base_i+direction_i*T, T in C; all six low coefficients in C','rows':rows,'first':[enc(v) for v in f],'second':[enc(v) for v in g],'first_y_degree':len(f)-1,'second_y_degree':len(g)-1,'sylvester':enc(result),'projected_gcd':enc(projected),'projection_steps':projection_steps,'fixed_four_column_rank_drop':enc(rankdrop),'rank_drop_minors_checked':rankminors,'factors':factors,'status':'PROJECTED_LOCUS_COMPUTED' if result else 'WHOLE_LINE_REQUIRES_MORE_EQUATIONS','seconds':time.monotonic()-start,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--alpha',type=int,default=5);ap.add_argument('--beta',type=int,default=9);ap.add_argument('--a',type=int,default=1);ap.add_argument('--b',type=int,default=1);ap.add_argument('--base',default='[0,0,0,0,0,0]');ap.add_argument('--direction',default='[0,0,0,0,0,1]');ap.add_argument('--seconds',type=int,default=120);ap.add_argument('--output',required=True);ap.add_argument('--no-extra',action='store_true');ap.add_argument('--projection-only',action='store_true');args=ap.parse_args();signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError()));signal.alarm(args.seconds)
    try:r=run(args.alpha,args.beta,args.a,args.b,json.loads(args.base),json.loads(args.direction),not args.no_extra,args.projection_only,args.output)
    except TimeoutError:r={**(json.loads(Path(args.output).read_text()) if Path(args.output).exists() else {}),'status':'TIMEOUT_UNRESOLVED','alpha':args.alpha,'beta':args.beta,'base':json.loads(args.base),'direction':json.loads(args.direction),'budget_seconds':args.seconds}
    Path(args.output).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k not in ('first','second','sylvester')},indent=2),flush=True)
if __name__=='__main__':main()
