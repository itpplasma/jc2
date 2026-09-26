"""Pin this add-only packet and its later independent reviews."""
from pathlib import Path
import hashlib
import json

PACKET = Path(__file__).resolve().parent
ROOT = PACKET.parents[3]
PREFIX = PACKET.relative_to(ROOT).as_posix()


def pin(path):
    path = ROOT / path
    raw = path.read_bytes()
    return dict(path=path.relative_to(ROOT).as_posix(),
                sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw))


def local(path):
    return pin(PREFIX + '/' + path)


def main():
    children = [
        dict(
            agent='/root/astra_strategy_refresh/source_polynomial_jets',
            execution='completed',
            status='Fresh independent PASS for the triangular repair, finite-order scope only',
            result=local('children/source-polynomial-jets/repair-20260925/corrected-result.md'),
            repair=local('children/source-polynomial-jets/repair-20260925/repair.md'),
            freeze=local('children/source-polynomial-jets/repair-20260925/freeze.json'),
            patch=local('children/source-polynomial-jets/repair-20260925/candidate.patch'),
            review=local('children/source-polynomial-jets/repair-20260925/review-fresh-luna-low/review.md'),
            reviewer='/root/review_source_jets_repair',
            scope='For every finite N, embedded-source jets and finite Jacobian corrections; N-dependent pairs and degree bounds.',
            limit='No single exact global Keller pair, formal-limit source membership, or full normalizer inventory.',
            superseded='The original direct coefficient sum was invalid despite the initial scoped PASS. The original result, patch and review are preserved; only the independently reviewed triangular repair is consumed.'),
        dict(
            agent='/root/astra_strategy_refresh/canonical_incidence_adapter',
            execution='completed',
            status='Fresh independent PASS WITH SCOPE',
            result=local('children/canonical-incidence/result.md'),
            freeze=local('children/canonical-incidence/freeze.json'),
            patch=local('children/canonical-incidence/candidate.patch'),
            review=local('children/canonical-incidence/review-luna-low-20260925/review.md'),
            reviewer='/root/review_canonical_incidence',
            scope='Same-source retained-prime cofactor, residue and divisor identities; corrected m7 residue orientation.',
            limit='The degree identity is RH; no genus, degree, incidence or cross-factor bound. Missing boundary rationality is not retained rationality.'),
        dict(
            agent='/root/astra_strategy_refresh/critical_level_fibration',
            execution='completed',
            status='AUTHOR ANALYSIS; independent mathematical review pending',
            result=local('children/critical-level-fibration/result.md'),
            scope='Local primary-literature hypothesis checks and proposed full Euler/omitted-place/node-preimage ledger.',
            limit='No source exclusion or accepted new Euler adapter; all other active components and infinity data remain open.',
            editorial='Only the setup paragraph was subsequently repaired for malformed mathematical escape sequences; theorem content was not changed.'),
    ]
    conductor = ('research/lane-depth/ROW8C_GEOMETRY/joint-divisor-mechanisms/'
                 'conductor-saturation/continuation-20260925/repair-after-review/')
    external = dict(
        owner='controller; outside this strategy packet',
        status='Fresh independent PASS at exactly two selected m9 source adapter points',
        result=pin(conductor+'repair.md'),
        freeze=pin(conductor+'freeze.json'),
        review=pin(conductor+'review-fresh-luna-low/review.md'),
        scope='Separate target conductor from actual-prime conductor; actual conductor is the unit ideal at the two selected smooth points.',
        limit='Actual conductors elsewhere and m7 correction lengths remain open; no complete incidence bound.')
    files = [pin(p.relative_to(ROOT)) for p in sorted(PACKET.rglob('*'))
             if p.is_file() and p.name != 'handoff.json'
             and '__pycache__' not in p.parts]
    digest_input = ''.join(f"{f['sha256']}  {f['path']}\n" for f in files).encode()
    result = dict(
        packet=PREFIX,
        task_base='2bbc15bc041e8fed4a4b961c449d4336924e81e5',
        plot_source_base='99e6908c17286b38e0cc497e09fe5fe709efb00a',
        archive='c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7',
        disposition='Strategy refresh finished; unrestricted JC2, row-8c exclusions and source adapters remain open.',
        recommendation='Keep ROW8C_GEOMETRY primary. Couple the actual seven-root partition to each retained prime degree, genus and complete ramification divisor for one unchanged P,Q.',
        ready_first=['01 signed factor valuations', '04 complete cross-factor contact',
                     '07 global polynomial critical ideal', '15 H infinity-atypical values'],
        not_dispatched=['Active based monodromy', 'Active local m7 incidence'],
        controller_authority='No authority edits, staging, commits or pushes by this worker. Later controller integration is outside the frozen visual snapshot.',
        children=children,
        external_reviewed_conductor=external,
        visual_validation=dict(figures=5, rendered_files=20,
            color_and_grayscale_inspected=True,
            finite_checks=local('data/checks.json'),
            deterministic_second_render=local('reproducibility.json'),
            inference='No new contradiction. Known equation-level flexibility sharpens the need for a source coupling theorem.'),
        artifact_manifest=files,
        packet_digest_sha256=hashlib.sha256(digest_input).hexdigest(),
        packet_digest_recipe='SHA-256 of sorted manifest lines: lowercase SHA-256, two ASCII spaces, repo-relative POSIX path, newline. Excludes handoff.json itself and caches; includes all other owned files.')
    (PACKET/'handoff.json').write_text(json.dumps(result, indent=2)+'\n')
    print(f'Pinned {len(files)} packet files, three child dispositions and one external reviewed repair.')
    for name in ['strategy-memo.md', 'theorem-shortlist.md', 'handoff.json']:
        entry = local(name)
        print(f"{name}: {entry['sha256']}")


if __name__ == '__main__':
    main()
