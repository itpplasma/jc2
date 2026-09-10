"""Keep only exact matrix inputs; preserve the full raw source provenance."""
import argparse
import json
from pathlib import Path
import mine

def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',type=Path)
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--remote-source',required=True);args=ap.parse_args()
    data=json.loads(args.input.read_text())
    if data.get('status')!='PROJECTED_LOCUS_COMPUTED':
        raise ValueError('only completed exact locus inputs may be adapted')
    out={k:data[k] for k in ('alpha','beta','a','b','base','direction')}
    out.update(schema='jc2-exact-miner-input/1',status='PROJECTED_LOCUS_COMPUTED',
               provenance={'raw_source_sha256':mine.digest(args.input),
                           'remote_source':args.remote_source,
                           'raw_schema':data.get('schema'),'raw_status':data.get('status'),
                           'scope':'exact factor/linear relation extracted; no new elimination claim'},factors=[])
    for i,f in enumerate(data.get('factors',[])):
        if f.get('remaining_common_degree')!=1 or mine.highzero(data,f):continue
        out['factors'].append({k:f[k] for k in ('factor','remaining_common_degree','common_polynomial_y')})
        out['factors'][-1]['raw_factor_index']=i
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'output':str(args.output),'sha256':mine.digest(args.output),
                      'factors':len(out['factors']),'bytes':args.output.stat().st_size}))

if __name__=='__main__':main()
