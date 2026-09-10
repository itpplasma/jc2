"""Exact characteristic-zero replay for a chosen rational lift of a modular chart."""
import argparse,json,sys
from fractions import Fraction
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent.parent))
import exact_intersection as ex

def solve(config,high):
    sector,sign=divmod(config,4);alpha,beta=((5,9),(5,11),(7,9),(7,11))[sector];a=-1 if sign<2 else 1;b=-1 if sign%2==0 else 1
    high=[Fraction(v) for v in high];rows=list(range(1,beta+2));m0=ex.fm(alpha,beta,a,b,high,0,rows);m1=ex.fm(alpha,beta,a,b,high,1,rows)
    f=ex.pencil(m0[:8],m1[:8]);ii=list(range(7))+[beta];g=ex.pencil([m0[i] for i in ii],[m1[i] for i in ii]);common=ex.gcd(f,g)
    return {'config':config,'alpha':alpha,'beta':beta,'a':a,'b':b,'high':[str(v) for v in high],'first':[str(v) for v in f],'second':[str(v) for v in g],'common_sy_polynomial_ascending':[str(v) for v in common],'status':'EXACT_COMPLEX_LOW_EXCLUDED' if len(common)==1 else 'EXACT_ALGEBRAIC_SY_LOCUS' if len(common)>1 else 'EXACT_RANK_CHART_UNRESOLVED','scope':'all complex LOW coefficients/Magnus existential at the selected necessary rows; a nonconstant polynomial represents all its complex sy roots, not a full tail branch'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('config',type=int);ap.add_argument('high',nargs=6);args=ap.parse_args();print(json.dumps(solve(args.config,args.high)),flush=True)
