"""Bounded exact good-prime one-interior-coefficient deformation experiment."""
import argparse, hashlib, importlib.util, json, math, signal, time
from pathlib import Path
from flint import nmod_poly as NP
HERE=Path(__file__).resolve().parent
COMPILER=HERE.parents[1]/'exceptional-locus/full_tail_locus.py'
spec=importlib.util.spec_from_file_location('ft',COMPILER);ft=importlib.util.module_from_spec(spec);spec.loader.exec_module(ft)
def enc(v):return [int(c) for c in v.coeffs()]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def determinant(M,q):
    a=[r[:] for r in M];p=q.modulus();d=NP([1],p)
    for k in range(len(a)):
        pivot=next((i for i in range(k,len(a)) if a[i][k].gcd(q).degree()==0),None)
        if pivot is None:raise ValueError('nonunit pivot: determinant unresolved')
        if pivot!=k:a[k],a[pivot]=a[pivot],a[k];d=-d
        lead=a[k][k];d=d*lead%q;iv=ft.inverse(lead,q)
        for i in range(k+1,len(a)):
            scale=a[i][k]*iv%q
            for j in range(k+1,len(a)):a[i][j]=(a[i][j]-scale*a[k][j])%q
    return d

def division_free(M,q):
    # Leibniz subset recurrence: independent of division/pivot assumptions.
    n=len(M);p=q.modulus();dp={0:NP([1],p)}
    for i in range(n):
        nxt={}
        for mask,v in dp.items():
            for j in range(n):
                if mask>>j&1:continue
                sign=-1 if (mask>>(j+1)).bit_count()%2 else 1
                m=mask|(1<<j);nxt[m]=(nxt.get(m,NP([],p))+sign*v*M[i][j])%q
        dp=nxt
    return dp[(1<<n)-1]

def matrix(f,beta,rows,q):
    p=q.modulus();out=[[NP([],p) for _ in ft.HS] for _ in rows]
    for col,h in enumerate(ft.HS):
        off=beta*(9-h);v=ft.series(f,(9-h)*pow(6,-1,p)%p,off+max(rows),q)
        for i,r in enumerate(rows):
            if off+r>=0:out[i][col]=v[off+r]
    return out

def interpolate(points,q):
    p=q.modulus();out=[NP([],p) for _ in points]
    for x,y in points:
        basis=NP([1],p);den=1
        for t,_ in points:
            if t!=x:basis*=NP([-t,1],p);den=den*(x-t)%p
        for j,c in enumerate(basis):out[j]=(out[j]+int(c)*pow(den,-1,p)*y)%q
    return out

def evaluate(coeff,x,q):
    out=NP([],q.modulus())
    for c in reversed(coeff):out=(out*x+c)%q
    return out

def run(args):
    start=time.monotonic();data=json.loads(args.input.read_text());factor=data['factors'][args.factor]
    assert data['status']=='PROJECTED_LOCUS_COMPUTED' and factor['remaining_common_degree']==1
    alpha,beta=data['alpha'],data['beta'];i,j=args.x_power,args.y_power;n=6*beta
    assert 0<i<6*alpha and 1<j<n-1 and j-i<=6*(beta-alpha)
    assert args.prime>1000 and all(args.prime%d for d in range(2,math.isqrt(args.prime)+1))
    q,sy,f,_=ft.make_matrix(data,factor,args.prime);p=q.modulus()
    assert q.gcd(q.derivative()).degree()==0, 'nonreduced prime: no characteristic-zero nonunit inference'
    rows=[1,2,3,4,5,6,7,beta,beta+2,2*beta,3*beta,4*beta,5*beta]
    assert len(set(rows))==13 and max(rows)<=n-2
    J=n-j;degree=(13*9*beta-beta*sum(ft.HS)+sum(rows))//J
    assert 9*beta+max(rows)<p and degree+24<p
    points=[];skipped=[];pre=[];saved={}
    preliminary_rows=list(range(1,beta))+[beta+1]
    preliminary_rows=preliminary_rows[:8]
    cols=[ft.HS.index(h) for h in (1,2,4,5,6,7,8,0)]
    for x in range(degree+24):
        ff=f[:];ff[J]=(ff[J]+x)%q;M=matrix(ff,beta,rows,q)
        if x in (0,1):
            preM=matrix(ff,beta,preliminary_rows,q)
            residual=division_free([[r[c] for c in cols] for r in preM],q)
            pre.append({'xi':x,'rows':preliminary_rows,'minor_residual':enc(residual),'vanishes':not bool(residual)})
        try:d=determinant(M,q)
        except ValueError:skipped.append(x);continue
        points.append((x,d));saved[x]=M
        if len(points)>=degree+3:break
    if len(points)<degree+3:raise ValueError('insufficient unit-pivot samples')
    coeff=interpolate(points[:degree+1],q)
    for x,d in points[degree+1:]:assert evaluate(coeff,x,q)==d
    # Full independent division-free determinant at an off-grid sample.
    x,d=points[-1];assert division_free(saved[x],q)==d
    corrupted=coeff[:];corrupted[0]=(corrupted[0]+1)%q
    assert evaluate(corrupted,x,q)!=d
    assert coeff[0].gcd(q).degree()==0, 'baseline determinant is not certified unit'
    positive=any(coeff[1:])
    return {'status':'NONCONSTANT_FIXED_MINOR_ON_REDUCED_PARAMETER_ALGEBRA' if positive else 'CONSTANT_MOD_PRIME_INCONCLUSIVE',
      'input':str(args.input),'input_sha256':sha(args.input),'script_sha256':sha(__file__),'compiler_sha256':sha(COMPILER),
      'factor_index':args.factor,'configuration':[alpha,beta,data['a'],data['b']], 'prime':p,'parameter_degree':q.degree(),'parameter_modulus':enc(q),'parameter_squarefree_mod_prime':True,
      'interior_monomial':[i,j],'normalized_coefficient_index':J,'rows':rows,'columns':list(ft.HS),'determinant_degree_bound':degree,
      'determinant_constant_is_unit':coeff[0].gcd(q).degree()==0,
      'determinant_coefficients':list(map(enc,coeff)),'samples':[{'xi':x,'determinant':enc(d)} for x,d in points],
      'preliminary_minor_recomputed':pre,'skipped_nonunit_pivots':skipped,'checks':{'off_grid_interpolation':2,'independent_division_free_13_determinants':1,'corrupt_constant_rejected':True},
      'scope':'Support/descent-preserving deformation of P only. Old parameter and sy relations define the base algebra, not a solved deformed preliminary locus. A nonconstant minor disproves its unrestricted polynomial-unit persistence, not a full-tail exclusion theorem. Determinant zeros are not Keller candidates.', 'seconds':time.monotonic()-start}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',type=Path);ap.add_argument('--factor',type=int,default=0);ap.add_argument('--x-power',type=int,default=1);ap.add_argument('--y-power',type=int,default=2);ap.add_argument('--prime',type=int,default=65521);ap.add_argument('--seconds',type=int,default=1800);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    def timeout(*_):raise TimeoutError('bounded runtime exhausted')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(args.seconds)
    try:out=run(args)
    except (TimeoutError,ValueError) as e:out={'status':'UNRESOLVED','reason':str(e)}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    args.output.with_suffix(args.output.suffix+'.receipt.json').write_text(json.dumps({'status':out['status'],'output_sha256':sha(args.output),'script_sha256':sha(__file__)},indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k in ('status','seconds','reason','checks','determinant_degree_bound')}))
if __name__=='__main__':main()
