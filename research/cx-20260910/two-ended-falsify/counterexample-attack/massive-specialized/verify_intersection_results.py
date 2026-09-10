"""Independent SymPy replay of every returned exact common-root gcd certificate."""
import gzip,json
from pathlib import Path
import sympy as s

def main():
    root=Path(__file__).resolve().parent;Y=s.Symbol('Y');count=0
    for path in sorted((root/'intersection-returned').glob('*/*/exact-common-roots.jsonl.gz')):
        with gzip.open(path,'rt') as inp:
            for line in inp:
                result=json.loads(line)
                f=s.Poly.from_list(list(reversed([int(v) for v in result['first']])),Y,domain=s.ZZ)
                g=s.Poly.from_list(list(reversed([int(v) for v in result['second']])),Y,domain=s.ZZ)
                assert s.gcd(f,g).degree()==0,(str(path),result['high'])
                count+=1
    assert count==354
    evidence={'status':'PASS','independent_exact_gcds':count,'oracle':'SymPy primitive polynomial gcd, independent of production pseudo-remainder implementation','sympy_version':s.__version__,'scope':'all 354 returned rational common-root exceptions; does not claim full replay of modular certificates'}
    (root/'intersection-gcd-replay.json').write_text(json.dumps(evidence,indent=2)+'\n');print(json.dumps(evidence,indent=2))
if __name__=='__main__':main()
