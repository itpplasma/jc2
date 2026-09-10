"""Characteristic-zero followup for rational HIGH vectors; LOW remains complex."""
import argparse,json,sys
from fractions import Fraction
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import exact_intersection as ex

def solve(alpha,beta,a,b,values):
    c=[Fraction(v) for v in values];rows=list(range(1,beta+2))
    m0=ex.fm(alpha,beta,a,b,c,0,rows);m1=ex.fm(alpha,beta,a,b,c,1,rows)
    f=ex.pencil(m0[:8],m1[:8]);ix=[0,1,2,3,4,5,6,beta]
    g=ex.pencil([m0[i] for i in ix],[m1[i] for i in ix]);common=ex.gcd(f,g)
    status='EXACT_ALL_COMPLEX_LOW_EXCLUSION' if len(common)==1 else ('EXACT_RANK_CHART_UNRESOLVED' if not common else 'EXACT_COMPLEX_COMMON_ROOT_SYSTEM')
    return {'high':[str(v) for v in c],'first':[str(v) for v in f],'second':[str(v) for v in g],'gcd':[str(v) for v in common],'status':status,'complex_root_representation':{'polynomial_ascending':[str(v) for v in common],'variable':'sy','scope':'all complex roots, multiplicities retained'} if len(common)>1 else None,'nonclaim':'Necessary early-pencil condition only; full shared tails, Q descent, plane Jacobian, noninvertibility unverified.'}
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for name in ('alpha','beta','a','b'):ap.add_argument(name,type=int)
    ap.add_argument('high',nargs=6);args=ap.parse_args()
    print(json.dumps(solve(args.alpha,args.beta,args.a,args.b,args.high)),flush=True)
