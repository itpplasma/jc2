#!/usr/bin/env python3
"""One query interface for live proof state and immutable Git history.

Candidate routes are scheduling information, never proof certificates. Legacy
`depends_on` is a retrieval relation, not an inferred AND-proof obligation.
"""
from __future__ import annotations
import argparse
import itertools
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any
import yaml

REPO = Path(__file__).resolve().parent.parent
GRAPH_PATH = REPO / 'docs/proof-graph.yaml'
DEPENDENCY_FIELDS = ('depends_on', 'proof_depends_on', 'applicability_depends_on', 'evidence_refs')
DISPLAY_FIELDS = ('id', 'status', 'kind', 'sharpness', 'wall', 'lifecycle', 'merged_into', 'statement', 'result',
                  'missing', 'boundary', 'next_test', 'controls', 'requires',
                  'start_requires', 'evidence_refs', 'primary_sources', 'probe', 'review', 'files', 'output')


def git(repo: Path, *args: str) -> str:
    p = subprocess.run(['git', '-C', str(repo), *args], capture_output=True,
                       text=True, timeout=30)
    if p.returncode:
        raise ValueError(p.stderr.strip() or 'Git lookup failed')
    return p.stdout


def safe_path(path: str) -> str:
    p = Path(path)
    if p.is_absolute() or '..' in p.parts or '\\' in path or '\x00' in path:
        raise ValueError('Expected a repository-relative path')
    return p.as_posix()


def read_at(repo: Path, path: str, ref: str | None = None) -> str:
    path = safe_path(path)
    if ref:
        if not re.fullmatch(r'[0-9a-f]{40}', ref):
            raise ValueError('Historical reads require a full immutable commit SHA')
        return git(repo, 'show', f'{ref}:{path}')
    p = repo / path
    if not p.resolve().is_relative_to(repo.resolve()):
        raise ValueError('Path or symlink escapes repository')
    return p.read_text(encoding='utf-8')


class LiveGraphLoader(yaml.SafeLoader):
    """Reject silent loss of edges from duplicate keys in the live graph."""
    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if key in mapping:
                raise ValueError(f'Duplicate live YAML key {key!r} at line {key_node.start_mark.line+1}')
            mapping[key] = self.construct_object(value_node, deep=deep)
        return mapping


def load_graph(path: Path = GRAPH_PATH) -> dict[str, Any]:
    d = yaml.load(path.read_text(encoding='utf-8'), Loader=LiveGraphLoader)
    if not isinstance(d, dict):
        raise ValueError('Proof graph must be a mapping')
    return d


def records(data):
    for section in ('nodes', 'blocked_inferences'):
        rows = data.get(section, []) or []
        if not isinstance(rows, list):
            raise ValueError(f'{section} must be a list')
        for n in rows:
            if section != 'nodes' and (not isinstance(n, dict) or
                    not all(k in n for k in ('id', 'status', 'statement'))):
                continue
            if not isinstance(n, dict) or not isinstance(n.get('id'), str):
                raise ValueError(f'Invalid node in {section}')
            yield section, n['id'], n


def index_nodes(data):
    out = {}
    for section, key, n in records(data):
        if key in out:
            raise ValueError(f'Duplicate node: {key}')
        out[key] = n
    return out


def dependencies(node):
    out = []
    for field in DEPENDENCY_FIELDS:
        values = node.get(field, []) or []
        if not isinstance(values, list) or any(not isinstance(v, str) for v in values):
            raise ValueError(f'{node["id"]}: invalid {field}')
        out.extend(values)
    return list(dict.fromkeys(out))


def parse_queue(text):
    parts = text.split('---\n', 2)
    if not text.startswith('---\n') or len(parts) != 3:
        raise ValueError('PLAN has no complete YAML queue front matter; use Git diff for legacy plans')
    q = yaml.safe_load(parts[1]) or {}
    if not isinstance(q, dict):
        raise ValueError('PLAN queue must be a mapping')
    for k in ('active', 'reserve'):
        vals = q.get(k, [])
        if not isinstance(vals, list) or any(not isinstance(v, str) for v in vals):
            raise ValueError('PLAN '+k+' must be a list of node IDs')
    return q


class State:
    def __init__(self, repo=REPO, graph=GRAPH_PATH):
        self.repo, self.graph = Path(repo), Path(graph)
        self.data = load_graph(self.graph)
        self.live = index_nodes(self.data)
        self.nodes = dict(self.live)
        self.origins = {k: None for k in self.nodes}
        self.archived = False
        self.archive = self.data.get('metadata', {}).get('archive')
        metadata = self.data.get('metadata', {})
        self.recent_archives = metadata.get('recent_archives', [])
        self.file_archive = metadata.get('file_archive')
        self.archived_files = set()
        if self.file_archive:
            manifest = json.loads(read_at(self.repo, self.file_archive['manifest']))
            if manifest['archive_commit'] != self.file_archive['commit']:
                raise ValueError('File archive and manifest commits disagree')
            self.archived_files = {safe_path(row['path']) for row in manifest['records']}
        self.routes = self.data.get('routes', {})
        text = (self.repo / 'PLAN.md').read_text(encoding='utf-8')
        if not text.startswith('---\n'):
            raise ValueError('PLAN.md must have one YAML queue front matter')
        self.queue = parse_queue(text)
        self.warnings = []

    def history(self):
        if self.archived:
            return
        archives = list(self.recent_archives) + ([self.archive] if self.archive else [])
        if not archives:
            raise ValueError('No archive locator in graph metadata')
        for a in archives:
            raw = read_at(self.repo, a['path'], a['commit'])
            old = yaml.load(raw, Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))
            for key, n in index_nodes(old).items():
                if key not in self.nodes:
                    self.nodes[key] = n
                    self.origins[key] = a['commit']
        self.archived = True

    def get(self, key):
        if key not in self.nodes and not self.archived:
            self.history()
        if key not in self.nodes:
            raise ValueError(f'Unknown node: {key}; not proof-closed')
        return self.nodes[key]

    def file_ref(self, path):
        if safe_path(path) in self.archived_files:
            return self.file_archive['commit']
        return self.archive['commit'] if self.archive else None

    def read(self, path, ref=None):
        if ref:
            return read_at(self.repo, path, ref), ref
        try:
            return read_at(self.repo, path), 'working-tree'
        except FileNotFoundError:
            ref = self.file_ref(path)
            if not ref:
                raise
            return read_at(self.repo, path, ref), ref

    def closure(self, roots, depth=-1):
        best, todo = {}, [(r, 0) for r in sorted(roots)]
        while todo:
            key, d = todo.pop()
            if key in best and best[key] <= d:
                continue
            n = self.get(key)
            best[key] = d
            if depth < 0 or d < depth:
                todo.extend((v, d+1) for v in dependencies(n))
        return set(best)

    def compact(self, key):
        n = self.get(key)
        out = {k: n[k] for k in DISPLAY_FIELDS if k in n}
        out['source_ref'] = self.origins[key] or 'working-tree'
        if self.origins[key]:
            out['warning'] = 'Historical record; status and sharpness require current scope reconciliation.'
        return out

    def accepted(self, key):
        n = self.get(key)
        # Acceptance must explicitly refer to THIS scheduling gate and its review.
        return bool(n.get('gate_accepted') is True and n.get('review') not in (None, '', 'pending', 'none') and
                    n.get('status', '').startswith('INDEPENDENT-PASS'))

    def options(self, expr, trail=()):
        """Minimal missing obligation sets, not graph-theoretic cut/hitting sets.

        Exact enumeration is capped explicitly; exceeding the cap fails rather
        than silently ranking incomplete output. Ambiguous logic remains open.
        """
        if isinstance(expr, str):
            if expr in trail:
                raise ValueError('Logical cycle: ' + ' -> '.join((*trail, expr)))
            n = self.get(expr)
            if self.accepted(expr):
                return [frozenset()]
            if n.get('status') == 'REFUTED' or n.get('lifecycle') == 'retired':
                return []
            if 'requires' in n:
                if self.goal_routes(expr):
                    raise ValueError('Goal has both requires and registered routes: ' + expr)
                return self.options(n['requires'], (*trail, expr))
            routes = self.goal_routes(expr)
            if routes:
                return self.options({'any': [r['requires'] for _, r in routes]}, (*trail, expr))
            return [frozenset([expr])]
        if not isinstance(expr, dict) or len(expr) != 1:
            raise ValueError('Logic must be an ID or exactly one of all/any/unknown')
        if 'unknown' in expr:
            return [frozenset(['UNKNOWN:' + str(expr['unknown'])])]
        op = next(iter(expr))
        children = expr[op]
        if op not in ('all', 'any') or not isinstance(children, list) or not children:
            raise ValueError('all/any require nonempty lists')
        pieces = [self.options(c, trail) for c in children]
        if op == 'any':
            raw = [v for p in pieces for v in p]
        else:
            raw = [frozenset()]
            for p in pieces:
                if len(raw)*len(p) > 4096:
                    raise ValueError('Obligation-set expansion exceeds 4096; narrow the query')
                raw = [a | b for a in raw for b in p]
        unique = sorted(set(raw), key=lambda s: (len(s), sorted(s)))
        result = [s for s in unique if not any(t < s for t in unique)]
        if len(result) > 256:
            raise ValueError('More than 256 minimal alternatives; narrow the query')
        return result

    def route(self, key):
        r = self.routes[key]
        opts = self.options(r['requires'])
        return {'route': key, 'goal': r['goal'], 'scope': r['scope'],
                'logical_status': r.get('logical_status', 'unreviewed'),
                'minimal_open_sets': [sorted(s) for s in opts],
                'exhaustive_for_declared_expression': True,
                'terminal_proof': False,
                'warning': 'Sets describe declared candidate logic, not completeness of the mathematical route.'}

    def goal_routes(self, key):
        """Read candidate OR branches from the route registry, without copying it."""
        return [(name, r) for name, r in self.routes.items() if r['goal'] == key]

    def proof_map(self, root='JC2_RESOLUTION'):
        """Logical candidate view; unlike --tree, do not follow evidence edges."""
        out = ['# Candidate AND/OR map, NOT a proof certificate.',
               '# AND: all children. OR: alternatives. ?: missing statement/scope.',
               '# [scoped] is evidence, not an accepted parent. Reused nodes: see ID.',
               '# Work-start gates and research links are separate; use --impact ID.']
        seen = set()
        def emit(expr, prefix='', last=True, trail=()):
            stem, continuation = ('└─ ', '   ') if last else ('├─ ', '│  ')
            if isinstance(expr, str):
                if expr in trail:
                    raise ValueError('Logical cycle: ' + ' -> '.join((*trail, expr)))
                n = self.get(expr)
                accepted = self.accepted(expr)
                status = n.get('status', 'UNKNOWN')
                mark = '🟢' if accepted else ('🟡' if status == 'CONDITIONAL' else '🔴')
                label = 'accepted gate' if accepted else status
                if status.startswith('INDEPENDENT-PASS') and not accepted:
                    mark, label = '🟢', 'scoped evidence; gate NOT accepted'
                out.append(prefix + stem + mark + ' ' + expr + ' [' + label + ']'
                           + (' — see above' if expr in seen else ''))
                if expr in seen or accepted or status == 'REFUTED' or n.get('lifecycle') == 'retired':
                    return
                seen.add(expr)
                child_prefix = prefix + continuation
                if 'requires' in n:
                    if self.goal_routes(expr):
                        raise ValueError('Goal has both requires and registered routes: ' + expr)
                    emit(n['requires'], child_prefix, True, (*trail, expr))
                elif self.goal_routes(expr):
                    out.append(child_prefix + '└─ OR: registered candidate routes')
                    routes = self.goal_routes(expr)
                    for i, (name, r) in enumerate(routes):
                        final = i == len(routes)-1
                        out.append(child_prefix + '   ' + ('└─ ' if final else '├─ ')
                                   + name + ' [' + r['scope'] + '; '
                                   + r.get('logical_status', 'unreviewed') + ']')
                        emit(r['requires'], child_prefix + '   ' + ('   ' if final else '│  '),
                             True, (*trail, expr))
                return
            if not isinstance(expr, dict) or len(expr) != 1:
                raise ValueError('Invalid map expression')
            op, children = next(iter(expr.items()))
            if op == 'unknown':
                out.append(prefix + stem + '? ' + str(children)); return
            if op not in ('all', 'any') or not isinstance(children, list) or not children:
                raise ValueError('Invalid map AND/OR')
            out.append(prefix + stem + ('AND' if op == 'all' else 'OR'))
            for i, child in enumerate(children):
                emit(child, prefix + continuation, i == len(children)-1, trail)
        emit(root)
        return '\n'.join(out)

    def relation_edges(self):
        """Typed live links. Only requires/route links participate in options()."""
        def refs(expr):
            if isinstance(expr, str):
                return [expr]
            if not isinstance(expr, dict) or len(expr) != 1:
                raise ValueError('Invalid relation expression')
            op, children = next(iter(expr.items()))
            if op == 'unknown':
                return []
            if op not in ('all', 'any') or not isinstance(children, list) or not children:
                raise ValueError('Invalid relation AND/OR')
            return [k for child in children for k in refs(child)]
        edges = []
        for key, n in self.live.items():
            for dep in refs(n['requires']) if 'requires' in n else []:
                edges.append({'from': dep, 'to': key, 'kind': 'candidate-obligation'})
            for dep in dependencies(n):
                edges.append({'from': dep, 'to': key, 'kind': 'evidence/context'})
            for dep in n.get('start_requires', []):
                edges.append({'from': dep, 'to': key, 'kind': 'work-start-gate'})
            for target in n.get('merged_into', []):
                edges.append({'from': key, 'to': target, 'kind': 'merged-method (NOT implication)'})
        for name, r in self.routes.items():
            for dep in refs(r['requires']):
                edges.append({'from': dep, 'to': r['goal'], 'kind': 'candidate-route',
                              'route': name, 'scope': r['scope']})
        for link in self.data.get('research_links', []):
            if not isinstance(link, dict) or not all(link.get(k) for k in ('from', 'to', 'reason')):
                raise ValueError('Research links require from, to and reason')
            if link['from'] not in self.live or link['to'] not in self.live:
                raise ValueError('Research link has a non-live endpoint: ' + repr(link))
            edges.append({**link, 'kind': 'research-only (NOT implication)'})
        return edges

    def impact(self, key):
        """Show shortest relevance witnesses, not independently sufficient proofs."""
        self.get(key)
        edges = self.relation_edges()
        targets = [k for k in ('INVERSE_THEOREM', 'EXACT_COUNTEREXAMPLE') if k in self.live]
        seen, todo, paths = {key}, [(key, [])], {}
        for here, path in todo:
            if here in targets:
                paths[here] = path
                continue
            for edge in edges:
                if edge['from'] == here and edge['to'] not in seen:
                    seen.add(edge['to'])
                    todo.append((edge['to'], path + [edge]))
        return {'node': key, 'direct_consumers': [e for e in edges if e['from'] == key],
                'shortest_relevance_paths': paths,
                'unmapped_to_terminal': not paths, 'proof_certificate': False,
                'warning': 'Live registered links only. A path is relevance, NOT sufficiency: '
                           'AND siblings, source scope and consumers remain. Evidence, work-start '
                           'and research links never close proof obligations.'}

    def ready(self, include_reserve=False):
        rows = []
        keys = self.queue.get('active', []) + (self.queue.get('reserve', []) if include_reserve else [])
        for key in keys:
            n = self.get(key)
            unmet = [v for v in n.get('start_requires', []) if not self.accepted(v)]
            rows.append({'id': key, 'allocation': 'active' if key in self.queue.get('active', []) else 'reserve',
                         'runnable': not unmet, 'unmet_start_gates': unmet,
                         'sharpness': n.get('sharpness'), 'wall': n.get('wall', 'unknown'),
                         'next_test': n.get('next_test')})
        return rows

    def parallel(self):
        ready = [r['id'] for r in self.ready() if r['runnable']]
        pairs = []
        for a, b in itertools.combinations(ready, 2):
            na, nb = self.get(a), self.get(b)
            pa, pb = na.get('output', ''), nb.get('output', '')
            conflict = bool(pa and pb and (pa == pb or pa.startswith(pb+'/') or pb.startswith(pa+'/')))
            serial = a in nb.get('start_requires', []) or b in na.get('start_requires', [])
            pairs.append({'a': a, 'b': b, 'parallel_by_declared_contract': not (conflict or serial)})
        return {'pairs': pairs, 'warning': 'Not a claim of mathematical independence; capacity/ownership still apply.'}

    def working_set(self):
        roots = self.queue.get('active', []) + self.queue.get('reserve', [])
        keys = self.closure(roots)
        paths = set()
        historical = set()
        for key in keys:
            n = self.get(key)
            refs = list(n.get('files', [])) + ([n['review']] if n.get('review') and n['review'] != 'pending' else [])
            if n.get('file'):
                refs.append(n['file'])
            for p in refs:
                if self.origins[key]:
                    historical.add(self.origins[key] + ':' + p)
                elif (self.repo / p).exists():
                    paths.add(p)
                elif ref := self.file_ref(p):
                    historical.add(ref + ':' + p)
        return {'current_evidence': sorted(paths), 'git_evidence': sorted(historical),
                'keep_prefixes': self.data.get('metadata', {}).get('keep_prefixes', []),
                'warning': 'Declared evidence closure only; imports and untracked/concurrent work require separate checks.'}

    def validate(self):
        errors = []
        def refs(expr):
            if isinstance(expr, str):
                return [expr]
            if not isinstance(expr, dict) or len(expr) != 1:
                raise ValueError('Bad logical expression')
            op, value = next(iter(expr.items()))
            if op == 'unknown':
                return []
            if op not in ('all', 'any') or not isinstance(value, list) or not value:
                raise ValueError('Bad all/any expression')
            return [k for e in value for k in refs(e)]
        for key in self.queue.get('active', []) + self.queue.get('reserve', []):
            try:
                self.get(key)
            except (ValueError, OSError) as e:
                errors.append(str(e))
        active, reserve = self.queue.get('active', []), self.queue.get('reserve', [])
        if len(set(active + reserve)) != len(active + reserve):
            errors.append('Duplicate active/reserve queue entry')
        for key, n in list(self.live.items()):
            for src in n.get('primary_sources', []):
                if src not in self.data.get('sources', {}):
                    errors.append(f'{key}: unknown primary-source ID {src}')
            if n.get('sharpness') and n['sharpness'] not in [f'L{i}' for i in range(6)]:
                errors.append(f'{key}: invalid sharpness')
            try:
                for dep in dependencies(n) + n.get('start_requires', []):
                    self.get(dep)
                if 'requires' in n:
                    self.options(key)
            except (ValueError, OSError) as e:
                errors.append(f'{key}: {e}')
        for key in self.routes:
            try:
                goal = self.get(self.routes[key]['goal'])
                if 'requires' in goal:
                    raise ValueError('Goal has both requires and registered routes: ' + goal['id'])
                refs(self.routes[key]['requires'])
                self.route(key)
            except (ValueError, OSError, KeyError) as e:
                errors.append(f'{key}: {e}')
        try:
            self.relation_edges()
        except (ValueError, KeyError, TypeError) as e:
            errors.append('relations: ' + str(e))
        return {'errors': errors, 'live_nodes': len(self.live),
                'historical_nodes_loaded': len(self.nodes)-len(self.live),
                'proof_certificate': False}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', type=Path, default=REPO)
    p.add_argument('--graph', type=Path)
    p.add_argument('--node', action='append', default=[])
    p.add_argument('--status')
    p.add_argument('--search')
    p.add_argument('--source', help='resolve one primary-source record from the same graph')
    p.add_argument('--history', action='store_true')
    p.add_argument('--read')
    p.add_argument('--ref')
    p.add_argument('--start-line', type=int, default=1)
    p.add_argument('--end-line', type=int)
    p.add_argument('--deps', type=int, default=0)
    p.add_argument('--all-deps', action='store_true')
    p.add_argument('--tree', nargs='?', const=0, type=int)
    p.add_argument('--list-files', action='store_true')
    for name in ('summary', 'frontier', 'counterexample-frontier', 'validate', 'ready',
                 'critical-paths', 'first-cuts', 'shortcuts', 'walls', 'dead-ends',
                 'parallel', 'replenish', 'working-set', 'prune-candidates'):
        p.add_argument('--'+name, action='store_true')
    p.add_argument('--route')
    p.add_argument('--map', nargs='?', const='JC2_RESOLUTION', metavar='ID',
                   help='generated candidate AND/OR graph; defaults to both JC2 outcomes')
    p.add_argument('--impact', metavar='ID', help='typed relevance paths to proof/counterexample')
    p.add_argument('--history-log', metavar='REGEX')
    p.add_argument('--delta', metavar='COMMIT')
    p.add_argument('--limit', type=int, default=12)
    p.add_argument('--verbose', action='store_true')
    a = p.parse_args(argv)
    try:
        if a.limit < 1 or a.deps < 0 or (a.tree is not None and a.tree < 0):
            raise ValueError('Limits/depths must be nonnegative and limit positive')
        st = State(a.repo, a.graph or a.repo/'docs/proof-graph.yaml')
        if a.source:
            if a.source not in st.data.get('sources', {}):
                raise ValueError('Unknown primary-source ID: '+a.source)
            print(yaml.safe_dump(st.data['sources'][a.source], sort_keys=False, allow_unicode=True))
            return 0
        if a.history_log:
            print(git(st.repo, 'log', '--all', '-n', str(a.limit), '--format=%h %cs %s', '-G', a.history_log, '--', 'docs', 'research', 'PLAN.md'))
            return 0
        if a.delta:
            before = parse_queue(read_at(st.repo, 'PLAN.md', a.delta))
            result = {k: {'added': sorted(set(st.queue.get(k, []))-set(before.get(k, []))), 'removed': sorted(set(before.get(k, []))-set(st.queue.get(k, [])))} for k in ('active','reserve')}
            result['warning'] = 'Queue membership changes are not mathematical progress; no SPI or time forecast.'
            print(yaml.safe_dump(result, sort_keys=False))
            return 0
        if a.read:
            text, ref = st.read(a.read, a.ref)
            rows = text.splitlines()
            if a.start_line < 1 or (a.end_line and a.end_line < a.start_line):
                raise ValueError('Invalid line range')
            end = a.end_line or min(len(rows), a.start_line+159)
            print(f'# source: {ref}:{a.read}; lines {a.start_line}-{min(end,len(rows))}/{len(rows)}')
            for i in range(a.start_line-1, min(end, len(rows))):
                print(f'{i+1}: {rows[i]}')
            return 0
        if a.history:
            st.history()
        if a.validate:
            result = st.validate()
            print(yaml.safe_dump(result, sort_keys=False))
            return 2 if result['errors'] else 0
        if a.map:
            print(st.proof_map(a.map))
            return 0
        if a.impact:
            print(yaml.safe_dump(st.impact(a.impact), sort_keys=False, allow_unicode=True))
            return 0
        roots = list(a.node)
        if a.frontier:
            roots += st.queue.get('active', [])
        if a.counterexample_frontier:
            roots += [k for k in st.queue.get('active', [])+st.queue.get('reserve', [])
                      if st.get(k).get('kind') == 'counterexample']
        if a.status:
            roots += [k for k,n in st.nodes.items() if n.get('status') == a.status]
        if a.search:
            words = a.search.casefold().split()
            roots += [k for k,n in st.nodes.items() if all(w in json.dumps(n, ensure_ascii=False).casefold() for w in words)]
        if roots or a.search or a.status or a.frontier or a.counterexample_frontier:
            depth = -1 if a.all_deps else (a.tree if a.tree is not None else a.deps)
            keys = sorted(st.closure(set(roots), depth))
            if a.tree is not None:
                displayed, out = set(), ['# Context tree (NOT a logical proof certificate)']
                def emit(k, d, trail):
                    n = st.get(k)
                    prefix = '  '*d + '- '
                    if k in trail:
                        out.append(prefix+'CYCLE: '+k); return
                    if k in displayed:
                        out.append(prefix+'see '+k); return
                    displayed.add(k)
                    out.append(prefix+k+' ['+n.get('status','UNKNOWN')+'] '+n.get('sharpness',''))
                    if depth < 0 or d < depth:
                        for dep in dependencies(n): emit(dep,d+1,trail|{k})
                    elif dependencies(n): out.append('  '*(d+1)+'... dependencies omitted by depth')
                for k in sorted(set(roots)): emit(k,0,set())
                print('\n'.join(out)); return 0
            if a.list_files:
                rows = []
                for k in keys:
                    n = st.get(k)
                    for f in n.get('files', []) + ([n['file']] if n.get('file') else []):
                        rows.append((st.origins[k] or 'working-tree') + ':' + f)
                result = {'files': sorted(set(rows)), 'proof_certificate': False}
            else:
                shown = keys if a.verbose else keys[:a.limit]
                result = {'matched': len(keys), 'omitted': len(keys)-len(shown),
                          'nodes': [st.compact(k) for k in shown],
                          'warning': 'Legacy dependencies are context/provenance, not inferred proof logic.'}
        elif a.route:
            if a.route not in st.routes:
                raise ValueError('Unknown route '+a.route)
            result = st.route(a.route)
        elif a.working_set or a.prune_candidates:
            result = st.working_set()
            if a.prune_candidates:
                tracked = git(st.repo, 'ls-files', '-z').split('\0')
                keep = result['keep_prefixes']
                protected = set(result['current_evidence'])
                candidates = [f for f in tracked if f and f not in protected and
                              not any(f == q.rstrip('/') or f.startswith(q.rstrip('/')+'/') for q in keep)]
                result = {'candidates': candidates if a.verbose else candidates[:a.limit],
                          'count': len(candidates), 'deletion_authorized_by_query': False,
                          'warning': 'Review imports, active ownership and Git recoverability before removal.'}
        elif a.shortcuts:
            route_sets = {k: st.options(r['requires']) for k,r in st.routes.items()}
            ids = sorted({v for sets in route_sets.values() for s in sets for v in s if not v.startswith('UNKNOWN:')})
            result = [{'node': k, 'routes_mentioning': [r for r,sets in route_sets.items() if any(k in s for s in sets)], 'declared_routes_completed_if_proved_alone': [r for r,sets in route_sets.items() if frozenset([k]) in sets]} for k in ids]
            result = {'candidates': result, 'warning': 'No terminal leverage asserted until source coverage and route composition are reviewed. L2 is not easier than L4.'}
        elif a.parallel:
            result = st.parallel()
        elif a.ready:
            result = st.ready(include_reserve=True)
        elif a.walls:
            result = [st.compact(k) for k,n in st.nodes.items()
                      if n.get('wall') in ('approaching','proved','reached')]
        elif a.dead_ends:
            result = [st.compact(k) for k,n in st.nodes.items()
                      if n.get('lifecycle') in ('retired','parked')]
        else:
            routes = [st.route(k) for k in sorted(st.routes)]
            result = {'live_nodes': len(st.live), 'active': st.queue.get('active', []),
                      'reserve': st.queue.get('reserve', []), 'routes': routes,
                      'warning': 'Sharpness is not difficulty or progress. No L-based ranking. Route absence is not a dead-end proof.'}
            if a.replenish:
                result['ready'] = st.ready(include_reserve=True)
                result['parallel'] = st.parallel()
        print(yaml.safe_dump(result, sort_keys=False, allow_unicode=True, width=100).rstrip())
        return 0
    except (OSError, ValueError, KeyError, yaml.YAMLError, subprocess.SubprocessError) as e:
        print('proof_context: '+str(e), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
