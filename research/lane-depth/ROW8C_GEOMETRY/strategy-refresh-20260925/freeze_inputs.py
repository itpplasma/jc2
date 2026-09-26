"""Freeze only reproducible plotting inputs and source digests, not authority state."""
from pathlib import Path
import hashlib
import json
import subprocess
import yaml

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASE = '99e6908c17286b38e0cc497e09fe5fe709efb00a'
INITIAL_BASE = '2bbc15bc041e8fed4a4b961c449d4336924e81e5'
ARCHIVE = 'c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7'
PREFIX = 'research/lane-depth/ROW8C_GEOMETRY/'
ADDITION_KEY = 'd0_infinity_review'
ADDITION_SHA = 'fd18045b4603bca51b2d5fb7cafb25ac15a6e354cf196be847f95530b638b648'
ADDITION_PATCH_SHA = '8e42e501accdfb92cc26a58962ced46570437636dd11a7a3b3b02062d224aca7'

CURRENT = {
    'graph': 'docs/proof-graph.yaml',
    'queue': 'docs/queue/row8c-geometry.yaml',
    'plan': 'PLAN.md',
    'target': 'docs/target.md',
    'm9_contact': PREFIX+'m9-all-source-obstruction/residue-mod-three/continuation-20260925/contact-table/result.md',
    'm9_contact_review': PREFIX+'m9-all-source-obstruction/residue-mod-three/continuation-20260925/contact-table/review-independent-luna-20260925/review.md',
    'm9_source': PREFIX+'m9-all-source-obstruction/nonlinear-rh/continuation-20260925/result.md',
    'm9_source_review': PREFIX+'m9-all-source-obstruction/nonlinear-rh/review-independent-luna-20260925/review.md',
    'm9_chart_jets': PREFIX+'m9-all-source-obstruction/source-polynomiality/continuation-common-ring-20260925/result.md',
    'm9_chart_jets_review': PREFIX+'m9-all-source-obstruction/source-polynomiality/continuation-common-ring-20260925/review-independent/audit.md',
    'm9_pencil': PREFIX+'m9-all-source-obstruction/pencil-sections/repair-20260925/result.md',
    'm9_pencil_review': PREFIX+'m9-all-source-obstruction/pencil-sections/repair-20260925/review-independent-luna-20260925/review.md',
    'm9_rh_refutation': PREFIX+'m9-all-source-obstruction/pencil-sections/continuation-20260925/review-independent-luna-20260925/review.md',
    'm7_different': PREFIX+'m7-global-incidence/two-output-coupling/continuation-20260925/full-different-bound/repair-20260925/result.md',
    'm7_different_review': PREFIX+'m7-global-incidence/two-output-coupling/continuation-20260925/full-different-bound/repair-20260925/review-independent-luna-20260925/review.md',
    'm7_wronskian': PREFIX+'m7-global-incidence/two-output-coupling/result.md',
    'm7_wronskian_review': PREFIX+'m7-global-incidence/two-output-coupling/review-luna-low/review.md',
    'm7_ideal': PREFIX+'m7-global-incidence/source-ideal/result.md',
    'm7_family': PREFIX+'m7-offline-residual/residual-control/continuation-20260924.md',
    'm7_family_review': PREFIX+'m7-offline-residual/residual-control/review-luna-low/review.md',
    'd0_contact': PREFIX+'geometry-scope/distinct-image/coincidence-contact-complement-20260925/result.md',
    'd0_contact_review': PREFIX+'geometry-scope/distinct-image/coincidence-contact-complement-20260925/review-independent-luna-max/review.md',
    'd0_infinity': PREFIX+'geometry-scope/distinct-image/coincidence-no-crossing-20260925/result.md',
    'd0_infinity_review': PREFIX+'geometry-scope/distinct-image/coincidence-no-crossing-20260925/review-independent-luna/review.md',
    'picard': PREFIX+'joint-divisor-mechanisms/relative-picard/result.md',
    'picard_review': PREFIX+'joint-divisor-mechanisms/relative-picard/review-luna-low/review.md',
    'm9_tree_control': PREFIX+'m9-incidence/after-separation-synthesis-20260924.md',
    'm9_degree_control': PREFIX+'m9-degree-ceiling/trace-rank/result.md',
}
HISTORICAL = {
    'atlas_lookup': 'docs/repo-atlas.md',
    'route_lookup': 'docs/route-ledger.md',
    'triage_lookup': 'docs/idea-triage.md',
    'unbounded_support': 'research/autonomous-20260923/row8c-multichart-support-low/proof.md',
    'unbounded_support_review': 'research/autonomous-20260923/row8c-multichart-support-low/review-luna/review.md',
}

def blob(ref, path):
    return subprocess.check_output(['git', 'show', ref+':'+path], cwd=ROOT,
                                   stderr=subprocess.DEVNULL)

def digest(content):
    return hashlib.sha256(content).hexdigest()

def frozen_addition():
    patch = (OUT/'data/uncommitted-inputs.patch').read_bytes()
    if digest(patch) != ADDITION_PATCH_SHA:
        raise ValueError('Frozen input patch does not match its pinned digest')
    content = b''.join(line[1:] for line in patch.splitlines(keepends=True)
                       if line.startswith(b'+') and not line.startswith(b'+++'))
    if digest(content) != ADDITION_SHA:
        raise ValueError('Frozen review bytes do not match their pinned digest')
    return content, patch

def main():
    (OUT/'data').mkdir(exist_ok=True)
    sources = {}
    uncommitted = b''
    for ref, paths in [(BASE, CURRENT), (ARCHIVE, HISTORICAL)]:
        for key, path in paths.items():
            source_ref = ref
            try:
                content = blob(ref, path)
            except subprocess.CalledProcessError:
                if ref != BASE or key != ADDITION_KEY:
                    raise
                content, patch = frozen_addition()
                source_ref = 'working-tree-addition-at-'+BASE
                uncommitted += patch
            sources[key] = dict(path=path, ref=source_ref, sha256=digest(content))
    manifest = dict(base=BASE, initial_task_base=INITIAL_BASE, archive=ARCHIVE, sources=sources,
        scope='Immutable plot inputs and inspected-source hashes; not a new status registry.')
    if uncommitted:
        (OUT/'data/uncommitted-inputs.patch').write_bytes(uncommitted)
        manifest['uncommitted_input_patch_sha256'] = digest(uncommitted)
    (OUT/'sources.json').write_text(json.dumps(manifest, indent=2)+'\n')
    graph = yaml.safe_load(blob(BASE, CURRENT['graph']))
    nodes = [n for n in graph['nodes'] if n['id'].startswith('ROW8C')
             or n['id']=='NORMALIZER_DIVISOR_BRIDGE']
    ids = {n['id'] for n in nodes}
    edges, unknown = [], []
    def requirements(owner, value, logic=''):
        if isinstance(value, str) and value in ids:
            edges.append(dict(source=value, target=owner, kind='required', logic=logic))
        elif isinstance(value, list):
            for v in value: requirements(owner, v, logic)
        elif isinstance(value, dict):
            for k,v in value.items():
                if k=='unknown': unknown.append(dict(target=owner, requirement=v, logic=logic))
                else: requirements(owner, v, logic+'/'+k)
    for n in nodes:
        for e in n.get('evidence_refs',[]):
            if e in ids: edges.append(dict(source=e, target=n['id'], kind='evidence'))
        requirements(n['id'], n.get('requires',{}))
    payload = dict(source_sha256=sources['graph']['sha256'], base=BASE,
        nodes=[dict(id=n['id'], statement=n.get('statement','')) for n in nodes],
        edges=edges, unknown=unknown,
        consumer_logic=next(n['requires'] for n in nodes if n['id']=='ROW8C_GEOM_CONSUMPTION'))
    (OUT/'data/graph.json').write_text(json.dumps(payload, indent=2)+'\n')
    print(f'Frozen {len(sources)} source hashes; {len(nodes)} graph nodes and {len(edges)} typed edges.')

if __name__ == '__main__':
    main()
