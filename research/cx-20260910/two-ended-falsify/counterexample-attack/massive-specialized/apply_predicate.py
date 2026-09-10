"""Non-mutating overlay of the controller-approved linear-remainder predicate.

Preserves the frozen run's unresolved records and gives a separate trust tier.
"""
import argparse,hashlib,json
from pathlib import Path
from oracle import decode
from run import atomic,weight

def main():
    ap=argparse.ArgumentParser();ap.add_argument('runs');ap.add_argument('--output',required=True);args=ap.parse_args()
    rows=[];other=[];seen=set();root=Path(args.runs)
    for specpath in sorted(root.glob('*/spec.json')):
        spec=json.loads(specpath.read_text())
        for pending in sorted(specpath.parent.glob('*.unresolved.json')):
            for result in json.loads(pending.read_text()):
                cell=result['cell'];key=(spec['config'],cell)
                if key in seen:raise RuntimeError('duplicate original cell in coverage input')
                seen.add(key)
                entry={'config':spec['config'],'cell':cell,'tuple_weight':weight(cell),'source_spec_sha256':spec['spec_sha256'],'source_unresolved_artifact':str(pending)}
                high,_,_=decode(cell)
                if not any(high):rows.append(entry)
                else:other.append(entry)
    theorem=Path(__file__).with_name('linear-remainder-theorem.md')
    output={'schema':'jc2-predicate-overlay/1','predicate':'linear-remainder-beta-at-least3-v1','status':'locally_proved_controller_approved; independent mathematical review pending','proof_sha256':hashlib.sha256(theorem.read_bytes()).hexdigest(),'resolved_cells':len(rows),'resolved_weighted_tuples':sum(v['tuple_weight'] for v in rows),'other_unresolved_cells':len(other),'other_unresolved_weighted_tuples':sum(v['tuple_weight'] for v in other),'excluded':rows,'remaining':other,'nonclaim':'Original run records are preserved. This overlay is a theorem application, not additional modular enumeration or independent proof review.'}
    atomic(Path(args.output),output)
    print(json.dumps({k:v for k,v in output.items() if k not in ('excluded','remaining')}),flush=True)
if __name__=='__main__':main()
