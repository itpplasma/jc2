#!/usr/bin/env python3
"""Read scoped proof records; report indexing defects, never certify a proof."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
from typing import Any
import yaml

REPO = Path(__file__).resolve().parent.parent
GRAPH_PATH = REPO / 'docs' / 'proof-graph.yaml'
DISPLAY_FIELDS = ('id','status','statement','result','missing','boundary',
                  'depends_on','proof_depends_on','applicability_depends_on',
                  'review','files','file')
DEPENDENCY_FIELDS = ('depends_on','proof_depends_on','applicability_depends_on')


def load_graph(path: Path = GRAPH_PATH) -> dict[str, Any]:
    data = yaml.load(path.read_text(encoding='utf-8'), Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))
    if not isinstance(data, dict):
        raise ValueError(f'{path} did not parse to a mapping')
    return data


def records(data: dict[str, Any]):
    """Also expose node-grade records misplaced in blocked_inferences.

    Indexing a record neither moves it nor changes its evidence status.
    Ordinary blocked-inference entries remain outside the node index.
    """
    for container in ('nodes', 'blocked_inferences'):
        values = data.get(container, []) or []
        if not isinstance(values, list):
            raise ValueError(f'{container} must be a list')
        for value in values:
            if not isinstance(value, dict):
                if container == 'nodes':
                    raise ValueError('nodes contains a non-mapping record')
                continue
            if container != 'nodes' and not all(k in value for k in ('id','status','statement')):
                continue
            node_id = value.get('id')
            if not isinstance(node_id, str) or not node_id.strip():
                raise ValueError(f'{container} contains a missing/non-string node id')
            yield container, node_id, value


def index_nodes(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    out = {}
    for container, node_id, node in records(data):
        if node_id in out:
            raise ValueError(f'duplicate proof-graph node id: {node_id} ({container})')
        out[node_id] = node
    return out


def dependencies(node: dict[str, Any]) -> list[str]:
    result = []
    for key in DEPENDENCY_FIELDS:
        values = node.get(key, []) or []
        if not isinstance(values, list) or any(not isinstance(x,str) or not x for x in values):
            raise ValueError(f'{node.get("id")}: {key} must be a list of nonempty ids')
        result.extend(values)
    return list(dict.fromkeys(result))


def diagnostics(data: dict[str, Any], nodes: dict[str, dict[str, Any]]) -> dict[str, Any]:
    misplaced = [node_id for container,node_id,_ in records(data) if container != 'nodes']
    dangling = [{'node':node_id,'dependency':dep}
                for node_id,node in nodes.items() for dep in dependencies(node) if dep not in nodes]
    metadata = data.get('metadata', {}) or {}
    if not isinstance(metadata,dict):
        raise ValueError('metadata must be a mapping')
    absent_roots = {key:metadata[key] for key in ('primary_frontier','counterexample_frontier')
                    if metadata.get(key) and metadata[key] not in nodes}
    return {'indexed_nodes':len(nodes),'misplaced_node_records':misplaced,
            'unknown_dependencies':dangling,'unknown_metadata_roots':absent_roots,
            'dependency_certificate':False,
            'warning':'Recorded statuses are not effective proof closure. Legacy depends_on may include provenance; review scope and applicability separately.'}


def dependency_closure(selected: set[str], nodes: dict[str, dict[str, Any]], depth: int) -> set[str]:
    """depth=-1 visits every ancestor. Unknown visited dependencies are fatal."""
    if depth < -1:
        raise ValueError('depth must be -1 or nonnegative')
    result, frontier = set(selected), set(selected)
    unknown = result - nodes.keys()
    if unknown:
        raise ValueError('unknown proof-graph node(s): '+', '.join(sorted(unknown)))
    level = 0
    while frontier and (depth == -1 or level < depth):
        nxt = set()
        for node_id in sorted(frontier):
            for dep in dependencies(nodes[node_id]):
                if dep not in nodes:
                    raise ValueError(f'{node_id}: unknown dependency {dep}; closure is incomplete')
                if dep not in result:
                    nxt.add(dep)
        result.update(nxt)
        frontier = nxt
        level += 1
    return result


def concise_diagnostics(report: dict[str, Any]) -> dict[str, Any]:
    """Keep graph-wide defects bounded without hiding their counts."""
    out = dict(report)
    for key in ('misplaced_node_records', 'unknown_dependencies', 'unknown_metadata_roots'):
        values = report[key]
        out[key] = {'count': len(values), 'sample': dict(list(values.items())[:3])
                    if isinstance(values, dict) else values[:3]}
    out['details'] = 'Use --validate --verbose for all graph diagnostics.'
    return out


def compact_node(node: dict[str, Any]) -> dict[str, Any]:
    return {key:node[key] for key in DISPLAY_FIELDS if key in node}


def one_line(value: Any) -> str:
    """Keep a graph statement readable without changing its recorded text."""
    return ' '.join(str(value).split())


def source_path(node: dict[str, Any]) -> str | None:
    """Return one recorded source path; the full list remains in normal output."""
    if node.get('file'):
        return str(node['file'])
    files = node.get('files', []) or []
    return str(files[0]) if files else None


def descendants(node_id: str, nodes: dict[str, dict[str, Any]]) -> set[str]:
    """All strict dependencies, used only to state a tree depth limit honestly."""
    return dependency_closure(set(dependencies(nodes[node_id])), nodes, -1) - {node_id}


def render_tree(roots: set[str], nodes: dict[str, dict[str, Any]], depth: int) -> str:
    """Render a compact dependency forest; -1 means no depth limit.

    Validate the complete selected closure first, so a shallow display cannot
    conceal an unknown dependency.  A repeated DAG node is a reference, while
    an edge to an ancestor is reported as a cycle rather than treated as proof
    closure.
    """
    if depth < -1:
        raise ValueError('tree depth must be -1 or nonnegative')
    dependency_closure(roots, nodes, -1)
    rendered: set[str] = set()
    lines = ['# Proof-context dependency tree',
             'Recorded statuses are scoped evidence, not proof closure.']

    def emit(node_id: str, level: int, ancestors: set[str]) -> None:
        indent = '  ' * level
        node = nodes[node_id]
        if node_id in rendered:
            lines.append(f'{indent}- ↩ see `{node_id}`')
            return
        rendered.add(node_id)
        statement = one_line(node.get('statement') or node.get('result') or '(no statement recorded)')
        lines.append(f'{indent}- `{node_id}` [{node.get("status", "(no status)")}] — {statement}')
        source = source_path(node)
        if source:
            lines.append(f'{indent}  - source: `{source}`')
        if node.get('review'):
            lines.append(f'{indent}  - review: `{node["review"]}`')
        deps = dependencies(node)
        if not deps:
            return
        if depth != -1 and level >= depth:
            omitted = descendants(node_id, nodes)
            lines.append(f'{indent}  - … {len(deps)} direct / {len(omitted)} total dependency node(s) omitted at depth limit')
            return
        for dep in deps:
            if dep in ancestors | {node_id}:
                lines.append(f'{indent}  - ↻ cycle to `{dep}`')
            else:
                emit(dep, level + 1, ancestors | {node_id})

    for root in sorted(roots):
        emit(root, 0, set())
    return '\n'.join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--graph',type=Path,default=GRAPH_PATH)
    parser.add_argument('--frontier',action='store_true')
    parser.add_argument('--counterexample-frontier',action='store_true')
    parser.add_argument('--node',action='append',default=[])
    parser.add_argument('--status')
    parser.add_argument('--deps',type=int,default=0)
    parser.add_argument('--all-deps',action='store_true',help='visit all ancestors; unknown ids fail')
    parser.add_argument('--tree',nargs='?',const=0,type=int,metavar='DEPTH',
                        help='render a compact Markdown dependency tree (default depth: 0; use --tree N for dependencies)')
    parser.add_argument('--validate',action='store_true',help='report layout/index defects; exit 2 while defects remain')
    parser.add_argument('--list-files',action='store_true')
    parser.add_argument('--verbose',action='store_true',help='include all graph-wide diagnostics')
    args = parser.parse_args()
    if args.deps < 0:
        parser.error('--deps must be nonnegative; use --all-deps')
    if args.tree is not None and args.tree < 0:
        parser.error('--tree depth must be nonnegative; use --all-deps for the complete tree')
    if args.tree is not None and args.deps:
        parser.error('--tree selects its own depth; do not combine it with --deps')
    try:
        data = load_graph(args.graph)
        nodes = index_nodes(data)
        report = diagnostics(data,nodes)
        displayed_report = report if args.verbose else concise_diagnostics(report)
        if args.validate:
            print(yaml.safe_dump(displayed_report,sort_keys=False,width=100).rstrip())
            return 2 if any(report[k] for k in ('misplaced_node_records','unknown_dependencies','unknown_metadata_roots')) else 0
        metadata = data.get('metadata',{}) or {}
        selected = set(args.node)
        for requested,key in ((args.frontier,'primary_frontier'),(args.counterexample_frontier,'counterexample_frontier')):
            if requested:
                if not metadata.get(key):
                    raise ValueError(f'missing metadata.{key}')
                selected.add(str(metadata[key]))
        if args.status:
            selected.update(k for k,v in nodes.items() if v.get('status')==args.status)
        if not selected:
            parser.error('select --frontier, --counterexample-frontier, --node, --status, or --validate')
        if args.tree is not None:
            print(render_tree(selected,nodes,-1 if args.all_deps else args.tree))
            return 0
        selected = dependency_closure(selected,nodes,-1 if args.all_deps else args.deps)
        origins = {node_id:container for container,node_id,_ in records(data)}
        if args.list_files:
            if report['misplaced_node_records'] or report['unknown_dependencies'] or report['unknown_metadata_roots']:
                print('WARNING: graph defects remain; run --validate. This file list is not a dependency certificate.',file=sys.stderr)
            paths = set()
            for node_id in selected:
                node = nodes[node_id]
                if node.get('file'): paths.add(str(node['file']))
                paths.update(str(p) for p in node.get('files',[]) or [])
            for path in sorted(paths): print(path)
            return 0
        summary = {'graph':str(args.graph),'repository_status':metadata.get('repository_status'),
                   'primary_frontier':metadata.get('primary_frontier'),'integrity':displayed_report,
                   'selected_nodes':[dict(compact_node(nodes[k]),record_container=origins[k]) for k in sorted(selected)]}
        print(yaml.safe_dump(summary,sort_keys=False,width=100).rstrip())
        return 0
    except (OSError,ValueError,yaml.YAMLError) as exc:
        print(f'proof_context: {exc}',file=sys.stderr)
        return 2

if __name__ == '__main__':
    raise SystemExit(main())
