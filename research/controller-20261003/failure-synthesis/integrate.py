#!/usr/bin/env python3
"""Apply this frozen architecture synthesis; validation is not theorem review."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import yaml

BASE = 'f12ca2283608031a6fab7bd7da6cd6bee6e42ccb'
PACKET = 'research/jobs/B0/failure-synthesis-20261003'
AUDIT = 'B0_FAILURE_SYNTHESIS_20261003'
REVIEW = 'B0_REVIEW_FAILURE_SYNTHESIS'
COMPARE = 'B0_MAP_COUPLED_COMPARISON'
COMPARE_REVIEW = 'B0_REVIEW_MAP_COUPLED_COMPARISON'
ROOT = Path(__file__).resolve().parents[3]
SOURCES = [
 'docs/research-programme.md', 'docs/agent/rules.md', 'docs/finite-boundary-carrier.md',
 'research/jobs/B0/whole-source-completion-sol-20261002/complete-boundary-ideal/sol-result.md',
 'research/jobs/B0/whole-source-completion-sol-20261002/complete-boundary-ideal/sol-review.md',
 'research/autonomous-20260922/a1-source-canonical/proof.md',
 'research/jobs/W16_GLOBAL/algebra/ramified-connection-obstruction/review-independent-luna-20261002.md',
 'research/jobs/W16_REFILL/interior-cancellation-obstruction/principal-cover-gluing-class/astra-xhigh-20260926T013522Z/result.md',
 'research/jobs/B0/sol-global-dmodule-20261002/sol-weyl-20261002-no-finite-defect.md',
 'research/connector-20260923/y-normalizer-constraints/y_fibration_scope.md',
 'research/jobs/B0/structural-global-20261003/positive-euler-normalizer/transfer-audit-20261003/result.md',
 'research/jobs/B0/structural-global-20261003/positive-euler-normalizer/affine-normalizer-rigidity-20261003/result.md',
 'research/jobs/B0/structural-extraction-20261003/q1-symbolic-recurrence/centre-transport-20261003/result.md',
 'research/jobs/B0/nonlinear-sign-mechanisms/sign-countercontrol/campaign-20261002/luna-review-delta.md',
 'research/jobs/B0/joint-factor-divisors/source-cross/consumer-lower-bound-20261001/review.md',
]
HELD = ('trace-form-extension', 'whole-plane-extension-class', 'affine-symmetry-producer')


def git(*args: str) -> bytes:
    return subprocess.check_output(['git', '-C', str(ROOT), *args], timeout=60)


def block(text: str, key: str) -> re.Match:
    pattern = r'^- id: ' + re.escape(key) + r'\n.*?(?=^- id: |^[A-Za-z_][\w-]*:|\Z)'
    found = re.search(pattern, text, flags=re.M | re.S)
    if found is None:
        raise ValueError('Missing exact block: ' + key)
    return found


def repair_baseline(text: str) -> tuple[str, list[str]]:
    """Repair only two known recently inserted plain scalars containing ': '."""
    repairs = []
    for key, field in [('B0_NEW_GLOBAL_INPUT', 'next_test'), ('GLOBAL_CLOSING_LEMMA', 'statement')]:
        match = block(text, key)
        body = match.group()
        first = re.search(r'^  ' + field + r': (.+)$', body, re.M)
        if first and not first[1].startswith(('>', '|', "'", '"')):
            replacement = '  ' + field + ': >-\n    ' + first[1]
            body = body[:first.start()] + replacement + body[first.end():]
            text = text[:match.start()] + body + text[match.end():]
            repairs.append(key + '.' + field)
    return text, repairs


def replace_block(text: str, key: str, value: dict) -> str:
    match = block(text, key)
    rendered = yaml.safe_dump([value], sort_keys=False, allow_unicode=True, width=108)
    return text[:match.start()] + rendered + text[match.end():]


def node(key: str, statement: str, boundary: str, **extra) -> dict:
    return dict(id=key, status='OPEN', statement=statement, boundary=boundary,
                source_ref=BASE, **extra)


def contract(kind: str, claim: str, gain: str, failure: str) -> dict:
    return dict(kind=kind, claim=claim,
                quantifiers='Every source at the explicitly declared original polynomial-plane scope; no degree, q, N or branch cutoff.',
                gain=gain, failure=failure)


def apply() -> None:
    git('merge-base', '--is-ancestor', BASE, 'HEAD')
    graph_path = ROOT / 'docs/proof-graph.yaml'
    queue_path = ROOT / 'docs/queue/b0.yaml'
    raw = graph_path.read_text()
    if '\n- id: ' + AUDIT + '\n' in raw:
        raise ValueError('Already integrated; use --validate, not a second mutation')
    # All authority inputs must still be the pinned versions before edits.
    for rel in ('docs/proof-graph.yaml', 'docs/queue/b0.yaml', 'docs/research-programme.md', 'docs/agent/rules.md', 'AGENTS.md'):
        if (ROOT / rel).read_bytes() != git('show', BASE + ':' + rel):
            raise ValueError('Changed authority input: ' + rel)
    try:
        yaml.safe_load(raw)
        baseline_error = None
    except yaml.YAMLError as exc:
        baseline_error = str(exc)
    text, repairs = repair_baseline(raw)
    baseline = yaml.safe_load(text)
    nodes = {n['id']: n for n in baseline['nodes']}
    before_status = {k: (v['status'], v.get('gate_accepted')) for k, v in nodes.items()}
    additions = [
      node(AUDIT, 'Controller synthesis of recurring boundary-information and source-transfer failures; compare three architectures and retain one map-coupled design direction.',
           'Architecture evidence only; no new source exclusion, sign law, vanishing theorem or calibrated completion estimate. Independent scope reconstruction has not run.',
           kind='strategy-synthesis', gate_accepted=False, review='pending', files=[PACKET + '/result.md', PACKET + '/sources.json']),
      node(REVIEW, 'Independently reconstruct the scope distinctions in the frozen failure synthesis and its control-to-source comparison before admitting the new construction.',
           'Acceptance certifies this scope audit only, not the existence of the comparison or a JC2 theorem.',
           kind='review-gate', gate_accepted=False, review='pending', files=[PACKET + '/result.md', PACKET + '/sources.json']),
      node(COMPARE, 'Construct an explicit same-source comparison coupling the actual finite polynomial pair, absence of retained ramification, marked finite ramification and all infinity corrections.',
           'No comparison is supplied by this synthesis. It must add a source-derived implication beyond the old full-cusp primitive identity and generic normalizer identities; its construction alone is not a sign theorem.',
           next_test='Follow the construct-source-comparison capsule only after the independent scope and required dictionary gates pass; return an explicit map or the first unsupported bridge.'),
      node(COMPARE_REVIEW, 'Independently reconstruct a supplied concrete map-coupled comparison, with frozen domain, codomain, original-source adapter and all finite/infinity terms.',
           'No candidate exists yet. A completed author job cannot accept this gate. A scoped comparison pass cannot promote the separate upper-law or terminal nodes.',
           kind='review-gate', gate_accepted=False, review='pending'),
    ]
    rendered = yaml.safe_dump(additions, sort_keys=False, allow_unicode=True, width=108)
    if text.count('\nresearch_links:') != 1:
        raise ValueError('Unexpected graph section boundary')
    text = text.replace('\nresearch_links:', '\n' + rendered + 'research_links:', 1)
    root = dict(nodes['B0_NEW_GLOBAL_INPUT'])
    root['next_test'] = ('Consume research/jobs/B0/failure-synthesis-20261003/result.md. '
        'Use the full finite-map/source-open pair: whole-plane exact volume alone and generic flatness already have controls. '
        'One map-coupled comparison direction is selected for gated construction; no comparison or sign is assumed. '
        'Keep the global upper, ramification-vanishing and structural-cover alternatives open.')
    root['evidence_refs'] = list(dict.fromkeys(root.get('evidence_refs', []) + [AUDIT]))
    text = replace_block(text, root['id'], root)
    affine = dict(nodes['B0_AFFINE_NORMALIZER_PRODUCER'])
    affine['lifecycle'] = 'parked'
    affine['next_test'] = ('Reopen only with a new explicit whole-source symmetry mechanism; '
                         'the finite selector and its conditional inverse suffix do not produce that mechanism.')
    text = replace_block(text, affine['id'], affine)
    upper = dict(nodes['B0_MINIMUM_SOURCE_UPPER'])
    upper['next_test'] = ('The selected design direction first needs B0_MAP_COUPLED_COMPARISON and its scoped review; '
                         'the universal sign remains separately unproved and alternative valid proofs remain allowed.')
    text = replace_block(text, upper['id'], upper)
    graph_path.write_text(text)

    qt = queue_path.read_text()
    q = yaml.safe_load(qt)
    pack = next(p for p in q['packages'] if p['id'] == 'structural-global-20261003')
    for name in HELD:
        j = pack['jobs'][name]
        j['state'] = 'blocked'
        j['note'] = ('Fresh continuation held by failure-synthesis-20261003 at the exhausted scope. '
                     'Preserve all frozen/running evidence and ownership. Reopen only with a concrete new source-dependent map; '
                     'neither a valid conditional suffix nor generic flatness/finite generation is that map.')
    follow = pack['jobs']['complete-infinity-functional']
    follow['requires'] = list(dict.fromkeys(follow.get('requires', []) + [COMPARE_REVIEW]))
    follow['task'] = ('After independent acceptance of the explicit map-coupled comparison, derive its uniform '
                     'same-centre marked upper inequality and equality case, retaining every infinity and cross-factor term. '
                     'The comparison and old full-cusp identity alone do not supply the sign.')
    follow['note'] = 'Gated sign consumer; no comparison candidate is supplied by the synthesis.'
    qt = replace_block(qt, pack['id'], pack)
    new_pack = dict(id='failure-synthesis-20261003', consumer='B0_NEW_GLOBAL_INPUT',
        target='Turn the verified control/source distinctions into one explicit map-coupled comparison before any sign extraction.',
        falsifier='A purported new comparison factors through already insufficient surface, generic-field, scalar-length or selector data.',
        inputs=[AUDIT, 'B0_COMPLETE_BOUNDARY_DEFECT'], jobs={
          'independent-scope-review': dict(state='open',
            task='Reconstruct each cited failure scope and the pairwise control/source differences; check that the selected direction does not recycle the excluded surface or generic-connection mechanisms.',
            structural_contract=contract('review', 'The synthesis accurately preserves every source hypothesis and the limits of each cited no-go.',
              'Certify the architecture audit, not a comparison or closing lemma.',
              'Different controls are fused into a fictitious source, or a conditional result is treated as an actual producer.'),
            candidate=PACKET + '/result.md', review_policy='fresh-independent-Sol', review_gate=REVIEW),
          'construct-source-comparison': dict(state='open',
            task='Construct the explicit finite/infinity comparison described in result.md section 5 on the same minimum source and clean centre; identify its genuinely new finite-map dependence beyond the old full-cusp identity, or stop at the first missing map.',
            structural_contract=contract('theorem', 'An explicitly constructed comparison supplies a new whole-source constraint on the complete marked ramification allocation, with every infinity correction defined.',
              'Produce the missing comparison interface; a separate sign theorem is still required.',
              'Only total lengths, exact volume, generic flatness, a symmetry assumption or the existing full-cusp identity is returned.'),
            requires=[REVIEW, 'B0_REVIEW_RAMIFICATION_DICTIONARY']),
          'independent-comparison-review': dict(state='blocked',
            task='After an actual comparison is supplied, freeze its exact inputs and independently reconstruct all source maps, finite terms, infinity corrections and the claimed new implication before enabling the sign consumer.',
            structural_contract=contract('review', 'The supplied comparison has a valid original-source adapter and genuinely adds the stated constraint.',
              'Accept only the comparison gate, never the upper law from job completion.',
              'The candidate has no defined map, assumes its own sign, or discards retained or infinity contributions.'),
            review_policy='fresh-independent-Sol', review_gate=COMPARE_REVIEW,
            note='No candidate yet. Attach its immutable path and freeze before changing state to open.'),
        })
    qt = qt.rstrip() + '\n' + yaml.safe_dump([new_pack], sort_keys=False, allow_unicode=True, width=108)
    queue_path.write_text(qt)

    path = ROOT / 'docs/research-programme.md'
    path.write_text(path.read_text().rstrip() + '\n\n## Applied architecture synthesis (2026-10-03)\n\n'
        'The completed controller synthesis is `research/jobs/B0/failure-synthesis-20261003/result.md`. '
        'It joins ten recurring failure families without claiming an exhaustive re-review of the repository. '
        'Controls have different missing hypotheses: some already contain the whole plane and its exact volume; '
        'others supply a finite map but retain source ramification. Do not infer a single sufficient missing axiom or combine controls into a synthetic source.\n\n'
        'Surface-only canonical/period retries and generic connection/flatness retries are not admitted as new architectures. '
        'The single retained design direction is an explicit comparison depending on the SAME finite-map/source-open pair, '
        'the lack of retained ramification, and all marked finite/infinity terms. No such comparison has been obtained in this synthesis. '
        'Its construction is gated behind independent scope and dictionary review; subsequent sign extraction additionally needs '
        'independent acceptance of the actual comparison. Neither gate proves the global upper law.\n\n'
        'Fresh trace-extension, whole-plane-extension-class and affine-symmetry-producer variants are held. '
        'Frozen running packets, historical evidence, independent reviews, uniform structural work and all leverage priors are preserved. '
        'This is execution of the architecture protocol, not another list of ideas, a mathematical promotion, or a worker launch.\n')
    path = ROOT / 'AGENTS.md'
    path.write_text(path.read_text().replace('# JC2 research instructions\n',
        '# JC2 research instructions\n\nCurrent synthesis: read `research/jobs/B0/failure-synthesis-20261003/result.md`\n'
        'before reopening boundary-sign, surface-only, generic-connection or affine-selector work.\n'
        'Its scope audit and comparison gates do not prove the missing global theorem.\n', 1))
    path = ROOT / 'docs/agent/rules.md'
    rules = path.read_text()
    old = ('Isolate the smallest\n   one to three source-global properties present in the genuine source and\n'
           '   absent from all relevant controls. A countermodel is valuable only if it\n   sharpens this difference.')
    new = ('Record each control\n   and its verified missing source hypotheses separately. Different controls\n'
           '   need not omit the same property; do not combine them into a synthetic\n'
           '   source or infer that a missing hypothesis is sufficient. A countermodel\n'
           '   can refute a claim without identifying a replacement theorem.')
    if old not in rules:
        raise ValueError('Expected hypothesis-difference rule changed')
    path.write_text(rules.replace(old, new, 1))

    manifest = dict(read_base=BASE, scope='Named-source architecture synthesis; not exhaustive proof re-review.',
                    independent_mathematical_review='NOT RUN', inputs={})
    for rel in SOURCES:
        data = git('show', BASE + ':' + rel)
        manifest['inputs'][rel] = dict(git_blob=git('rev-parse', BASE + ':' + rel).decode().strip(),
                                     sha256=hashlib.sha256(data).hexdigest())
    (ROOT / PACKET / 'sources.json').write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    after = yaml.safe_load(graph_path.read_text())
    after_nodes = {n['id']: n for n in after['nodes']}
    assert all((after_nodes[k]['status'], after_nodes[k].get('gate_accepted')) == v for k, v in before_status.items())
    assert baseline['routes'] == after['routes']
    assert nodes['GLOBAL_CLOSING_LEMMA']['requires'] == after_nodes['GLOBAL_CLOSING_LEMMA']['requires']
    for rel in ('docs/target.md', 'docs/lane-queue.yaml', 'PLAN.md'):
        assert (ROOT / rel).read_bytes() == git('show', BASE + ':' + rel), rel
    record = dict(base=BASE, independent_mathematical_review='NOT RUN', jc2_completed=False,
                  old_theorem_statuses_preserved=len(before_status), old_routes_preserved=True,
                  target_plan_priors_unchanged=True, agents_launched=0, runtime_observed=False,
                  baseline_yaml_error=baseline_error, scalar_format_repairs=repairs,
                  held_fresh_variants=list(HELD), new_nodes=[n['id'] for n in additions])
    (Path(__file__).parent / 'integration.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps(record, indent=2))


def validate() -> None:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from proof_context import State
    state = State(ROOT, ROOT / 'docs/proof-graph.yaml')
    result = state.validate()
    print(json.dumps(result, indent=2))
    if result['errors']:
        raise SystemExit(1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--validate', action='store_true')
    args = ap.parse_args()
    if args.validate:
        validate()
    else:
        apply()
