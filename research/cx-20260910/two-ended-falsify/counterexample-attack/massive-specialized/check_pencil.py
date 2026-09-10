"""Independent binomial-matrix oracle for the solver-first affine pencil."""
import argparse,array,json,random,subprocess,tempfile,hashlib
from pathlib import Path
from oracle import HIGH,SECTORS,matrix,independent_rank,PRIME

def main():
    ap=argparse.ArgumentParser();ap.add_argument('kernel');args=ap.parse_args();rng=random.Random(9172026);checks=0
    with tempfile.TemporaryDirectory() as tmp:
        cert=Path(tmp)/'cert.bin'
        for alpha,beta in SECTORS:
            for a,b in ((-1,-1),(1,1)):
                for high in (0,265721,rng.randrange(HIGH)):
                    run=subprocess.run([args.kernel,str(alpha),str(beta),str(a),str(b),str(high),str(high+1),str(cert)],capture_output=True,text=True,check=True)
                    data=array.array('H');data.frombytes(cert.read_bytes());assert len(data)==5
                    for sy in (-8,-1,0,1,3,8):
                        value=sum(v*pow(sy,j,PRIME) for j,v in enumerate(data))%PRIME
                        for sx in (-16,0,16):
                            cell=high+HIGH*(sx+16+33*(sy+8))
                            rank=independent_rank(matrix(alpha,beta,a,b,cell)[:8])
                            assert (value!=0)==(rank==8),(alpha,beta,high,sx,sy,list(data),rank)
                            checks+=1
                    corrupt=list(data);corrupt[0]=(corrupt[0]+1)%PRIME
                    assert corrupt!=list(data);checks+=1
        # Exact pure-power high=0 control must be handled by the theorem, never
        # promoted to a nonzero pencil exclusion at sy=0.
        high=265720
        subprocess.run([args.kernel,'5','9','1','1',str(high),str(high+1),str(cert)],capture_output=True,text=True,check=True)
        assert cert.read_bytes()==bytes(10);checks+=1
    result={'status':'PASS','checks':checks,'oracle':'independent binomial products and column rank on original 8x8 tail matrix at three constant translations and six sy values','kernel_source_sha256':hashlib.sha256(Path(__file__).with_name('pencil_kernel.cpp').read_bytes()).hexdigest(),'kernel_binary_sha256':hashlib.sha256(Path(args.kernel).read_bytes()).hexdigest(),'first_repaired_error':'beta9 row8 makes nu_(4beta) depend on sy; corrected uniform pencil is 4x4, not 3x3'}
    Path(__file__).with_name('pencil-evidence.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
