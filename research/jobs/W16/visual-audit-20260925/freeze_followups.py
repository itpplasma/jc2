#!/usr/bin/env python3
"""Append explicitly named local followups; default replay verifies frozen bytes."""
import argparse
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path
from extract_data import HERE,ROOT,W16,CHAR,table,dump,sources

SPECS=[
 ('q>1 deck characters',CHAR,'method no-go','The forced Jacobian has the required determinant character; complete coefficient compatibility remains open.'),
 ('Two actual primes',W16+'uniform-chart-exact-j/two-prime-coefficient-coupling/','coefficient narrowing','One unchanged pair gives coupled membership and a beta-sensitive common leading-coefficient bound; no exclusion or integrality.'),
 ('Multiple vertical fibers',W16+'strict-source-obstructions/continuation-20260925/multiple-vertical-fibres/','coefficient narrowing','Conditional divisibility and residue relations in the selected strict carrier; full nonzero-J arrays remain open.'),
 ('Reduced Xi cofactors',W16+'strict-source-obstructions/continuation-20260925/primitive-xi-cofactors/','method no-go','Denominators can occur at leading-degree drops; clearing them supplies no vertical-pole contradiction.'),
 ('Deck trace',W16+'uniform-chart-exact-j/deck-trace-pole-cancellation/','method no-go','Trace is a character projector; vanishing or integral trace does not remove the retained reciprocal pole.'),
 ('Selected source-row block',W16+'strict-source-obstructions/continuation-20260925/source-row-block/','block countercontrol','The selected nilpotence rows do not force F into the coordinate ideal; the full coefficient ideal is not decided.')]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--capture',action='store_true');args=ap.parse_args()
    m=json.loads((HERE/'source-manifest.json').read_text());existing={(s['commit'],s['path']):s for s in m['sources']}
    catalog=[]
    for label,directory,kind,scope in SPECS:
        folder=ROOT/directory
        paths=[folder/'result.md',folder/'freeze.json',*sorted(folder.glob('review*/*.md')),*sorted(folder.glob('review*/*.json'))]
        if args.capture:
            for p in paths:
                if not p.is_file():continue
                path=str(p.relative_to(ROOT));raw=p.read_bytes();digest=hashlib.sha256(raw).hexdigest()
                if (None,path) in existing:
                    assert existing[(None,path)]['sha256']==digest,path
                    continue
                dest=HERE/'raw'/'worktree'/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
                record=dict(kind='worktree-followup',path=path,commit=None,raw=str(dest.relative_to(HERE)),bytes=len(raw),sha256=digest,local_mtime_utc=datetime.fromtimestamp(p.stat().st_mtime,timezone.utc).isoformat())
                m['sources'].append(record);existing[(None,path)]=record
        read=sources(m);freeze=json.loads(read(directory+'freeze.json'))
        result=existing[(None,directory+'result.md')]
        reviews=[s for s in m['sources'] if s['path'].startswith(directory+'review') and s['path'].endswith('review.md')]
        assert reviews,(directory,'independent review missing')
        catalog.append(dict(label=label,kind=kind,scope=scope,source=directory+'result.md',
            source_base=freeze.get('base_commit',freeze.get('full_head',freeze.get('base',freeze.get('frozen_base','see freeze')))),
            result_sha256=result['sha256'],result_mtime_utc=result['local_mtime_utc'],review=reviews[0]['path'],review_sha256=reviews[0]['sha256'],
            status='independently reviewed scoped result; no graph promotion in this audit'))
    if args.capture:(HERE/'source-manifest.json').write_text(json.dumps(m,indent=2)+'\n')
    table('followup-catalog.csv',catalog);dump('followup-catalog.json',catalog)
    print('frozen followups:',len(catalog),'total source files:',len(m['sources']))

if __name__=='__main__':main()
