#!/usr/bin/env python3
"""Register R28 additively on a freshly fetched main; never promote evidence."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import yaml

ROOT=Path(__file__).resolve().parents[2]
PACK='research/r28-integrable-systems/'
NODES=[
    {'id':'R28_ALL_ORDER_NATIVE_VARIATIONAL_GAUGE','status':'AUTHOR-PROOF','review':'pending',
     'statement':'For every polynomial Keller pair and every constant target-translation direction, the complete order-N variational connection has an invertible horizontal polynomial jet gauge over C[x,y], with determinant kappa^binom(N+2,3).',
     'result':'All finite variational orders are rectified over the native solution field. A P-only nontrivial variational group can still exclude a mate; local rectification after assuming a mate does not prove completeness or a polynomial inverse.',
     'boundary':'No assertion about global inverse-time monodromy, flow completeness, derivative-series termination, or JC2. Rational escape controls lack a polynomial second component.',
     'files':[PACK+'01-all-order-variational-gauge.md',PACK+'check_all_order_variations.py'],
     'checker':PACK+'check_all_order_variations.py'},
    {'id':'R28_COMPLETE_NATIVE_POLAR_TORSION','status':'AUTHOR-PROOF','review':'pending',
     'depends_on':['R19_FIBRE_TORSION'],
     'statement':'For nonsingular primitive P, with n_c components of P=c, Tor_C[P](C[x,y]/J(P,C[x,y])) is canonically the direct sum over c of (C^n_c/C.diagonal) tensor (C[w_c,w_c^-1]/C[w_c]), w_c=P-c.',
     'result':'All higher layers have dim M_P[(P-c)^m]=m(n_c-1). Given a rational primitive, its componentwise polar vectors modulo the diagonal exactly decide polynomial descent and its annihilator. The rational-time family x+x^(kd+1)y^d has Ann([1])=(P^k); for k=2 its inverse-time monodromy is S_(d+1).',
     'boundary':'No rational time is constructed for arbitrary RNS P. Nonzero torsion somewhere does not establish that the distinguished time class [1] is nonzero. No Kaliman/RNS normalization transfer, finite generation, or new no-mate sector is claimed.',
     'files':[PACK+'02-native-polar-torsion.md',PACK+'check_native_polar_torsion.py'],
     'checker':PACK+'check_native_polar_torsion.py'}]
BLOCKED=[
    {'id':'native_variational_gauge_implies_global_time_completeness','status':'BLOCKED-INFERENCE',
     'reason':'R28 supplies every finite jet gauge for a Keller pair but no global flow. Its rational control has a nowhere-zero polynomial Hamiltonian field and finite-time poles; that control deliberately lacks polynomial Q. P-only variational obstructions are not retired.'},
    {'id':'summed_vertical_polar_coefficients_detect_polynomial_time','status':'REFUTED',
     'reason':'For P=x+x^(kd+1)y^d, d>=2, the nonzero-component leading coefficients C_(d,k)*alpha_i sum to zero, while the full vector (0,C alpha_1,...,C alpha_d) modulo the diagonal is nonzero and Ann([1])=(P^k).'},
    {'id':'nonzero_fibre_torsion_identifies_the_time_class','status':'BLOCKED-INFERENCE',
     'reason':'The R28 complete torsion module classifies possible obstructions. A JC2 producer must establish a nonzero distinguished class [1], not merely nonzero torsion for some other polynomial right-hand side.'}]


def add_list_entries(text,key,entries):
    data=yaml.safe_load(text)
    existing={n['id']:n for n in data.get(key,[])}
    missing=[]
    for n in entries:
        if n['id'] in existing:
            # Never silently replace a concurrent revision or review.
            old=existing[n['id']]
            if any(old.get(k)!=v for k,v in n.items() if k not in ('status','review')):
                raise RuntimeError('concurrent incompatible node: '+n['id'])
        else: missing.append(n)
    if missing:
        anchor=key+':\n'
        if text.count(anchor)!=1: raise RuntimeError('nonunique graph anchor '+key)
        text=text.replace(anchor,anchor+yaml.safe_dump(missing,sort_keys=False,allow_unicode=True,width=110),1)
    yaml.safe_load(text)
    return text


def apply(root):
    graph=root/'docs/proof-graph.yaml'
    if not graph.is_file() or not (root/'AGENTS.md').is_file():
        raise RuntimeError('not a JC2 checkout')
    for n in NODES:
        for f in n['files']:
            if not (root/f).is_file(): raise RuntimeError('missing input '+f)
    expected={
        PACK+'01-all-order-variational-gauge.md':'ba12bf0da3e9dc7f275ff0091bc27d13995d4eed4cf7907b4e9665869fb3fb28',
        PACK+'02-native-polar-torsion.md':'8bfb66679c6bb296b8e76cae4dfd6bf4048cf5da9755871dd457734be9a740ee',
        PACK+'check_all_order_variations.py':'cc91a9b204c4c7f74fbcdef924d3264a8e6fcf8d18fb23ae0c466786f7d372f1',
        PACK+'check_native_polar_torsion.py':'4affc6550820f4f803c53d075991b180cfa34ed54db6574ae28577c3dff9cb9c',
    }
    for name,digest in expected.items():
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:
            raise RuntimeError('checkpoint input changed: '+name)
    old=graph.read_text()
    new=add_list_entries(add_list_entries(old,'nodes',NODES),'blocked_inferences',BLOCKED)
    graph.write_text(new)
    fpath=root/'scripts/frozen-checks.yaml'
    frozen=yaml.safe_load(fpath.read_text()) or {}
    extra={}
    for n in NODES:
        if n['id'] not in frozen:
            extra[n['id']]={'command':['python3 '+n['checker']],'cwd':'.','cap_seconds':120,
                           'expect':'"status": "PASS"'}
    correction='R24_RESONANCE_TOTAL_DEFECT_CORRECTION'
    ids={n['id'] for n in yaml.safe_load(new)['nodes']}
    if correction in ids and correction not in frozen:
        extra[correction]={'command':['python3 research/r24-common-prefix/check_resonance_total_class.py'],
                           'cwd':'.','cap_seconds':120,'expect':'PASS total-residual'}
    if extra:
        prefix=fpath.read_text().rstrip() if frozen else ''
        fpath.write_text((prefix+'\n' if prefix else '')+yaml.safe_dump(extra,sort_keys=False,width=110))
    plan=root/'PLAN.md'; text=plan.read_text()
    marker='   - R28 integrable-systems checkpoint'
    line=('   - R28 integrable-systems checkpoint (AUTHOR-PROOF; independent review pending): all-order native variational gauges are explicit, but do not prove global completeness. The full native fibre-torsion module is now classified at every pole order: `Tor M_P = direct_sum_c (C^n_c/C) tensor H_c`, `dim M_P[(P-c)^m]=m(n_c-1)`. A supplied rational Hamiltonian time descends polynomially exactly when its componentwise polar vectors are diagonal. The R17 rational-time family has exact `Ann([1])=(P^k)` and, for k=2, inverse-time monodromy `S_(d+1)`. These are global-time controls, not an RNS closer; the primary R27 work is unchanged.\n')
    if marker not in text:
        anchor='   Exact next calculation:'
        if text.count(anchor)!=1: raise RuntimeError('PLAN calculation anchor moved')
        text=text.replace(anchor,line+'\n'+anchor,1)
        if len(text.splitlines())>230: raise RuntimeError('PLAN length guard')
        plan.write_text(text)
    ledger=root/'docs/route-ledger.md'; text=ledger.read_text()
    head='## R28 integrable systems: native gauges and complete polar torsion'
    if head not in text:
        ledger.write_text(text.rstrip()+'\n\n'+head+'\n\n18 September 2026. AUTHOR-PROOF, independent review pending. The new packets are `'+PACK+'01-all-order-variational-gauge.md` and `'+PACK+'02-native-polar-torsion.md`.\n\nEvery finite variational order of a Keller translation field has a polynomial horizontal jet gauge. This is not global completeness and does not retire P-only variational obstruction calculations. The second packet completes R19 first fibre torsion to all pole orders, with literal source CRT representatives and a necessary-and-sufficient polynomial descent test for a supplied rational primitive.\n\nThe exact control `P=x+x^(kd+1)y^d` has componentwise time vector `(0,C alpha_1,...,C alpha_d)P^-k`, nonzero modulo the diagonal, and `Ann([1])=(P^k)`. For d>=2 its summed nonzero-component coefficient is zero: the vector must not be summed away. At k=2 the nonlinear inverse-time monodromy is `S_(d+1)` despite rational native variational gauges. This no-mate family was already banked in R17; the complete torsion placement and all-component invariant are the present additions.\n\nThe total-residual countercontrol checker had a transcription-only extra shift of two in its terminal row assertions; the corrected replay checks E3=8W^2 and E4=-2, matching the published proof. No mathematical statement was promoted by that repair. Neither a rational-time producer for arbitrary RNS P nor a universal nonzero class [1] is supplied. JC2 remains OPEN.\n')
    ideas=root/'docs/unorthodox-ideas.md'; text=ideas.read_text()
    head='### R28 refinement: variational gauge versus global Hamiltonian time'
    if head not in text:
        ideas.write_text(text.rstrip()+'\n\n'+head+'\n\nThe L9 diagnostic is extended by an all-order polynomial jet gauge for an assumed Keller pair. This does not close the P-only variational route and does not imply completeness. The useful global object is the full componentwise polar torsion of a rational time, now computed in `'+PACK+'02-native-polar-torsion.md`. Its diagonal quotient gives exact native polynomial descent; the sum of coefficients does not. The rational-time controls have arbitrary symmetric inverse-time monodromy and explicit nonzero polar class. No global JC2 termination mechanism is claimed.\n')
    lit=root/'docs/literature.md'; text=lit.read_text()
    for ident,entry in [
      ('arXiv:1707.04446','Acosta-Humanez, Lazaro, Morales-Ruiz and Pantazi, *Differential Galois Theory and non-Integrability of Planar Polynomial Vector Fields*, arXiv:1707.04446. Primary abstract checked 18 September 2026. It concerns variational necessary conditions for rational first integrals. Does not give completeness or a JC2 proof; no theorem imported in R28.'),
      ('arXiv:1901.01566','Adamus, Crespo and Hajto, *Jacobian Conjecture via Differential Galois Theory*, arXiv:1901.01566v3, SIGMA 15 (2019), 034. Primary abstract and bibliographic metadata checked 18 September 2026. It characterizes invertibility using a differential-ring homomorphism. Does not establish its bijectivity for arbitrary Keller input; no completeness theorem imported in R28.')]:
        if ident not in text:text+='\n\n'+entry+'\n'
    lit.write_text(text)
    # Self-test uniqueness and preservation of all earlier nodes and blocked entries.
    before=yaml.safe_load(old); after=yaml.safe_load(new)
    for key in ('nodes','blocked_inferences'):
        am={n['id']:n for n in after[key]}
        assert len(am)==len(after[key])
        for n in before[key]:assert am[n['id']]==n
    return {'status':'PASS','registered':[n['id'] for n in NODES],
            'old_nodes_preserved':len(before['nodes']),'new_nodes':len(after['nodes'])}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    if not args.apply:parser.error('explicit --apply is required')
    print(json.dumps(apply(ROOT),indent=2))
