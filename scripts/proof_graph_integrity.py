#!/usr/bin/env python3
"""Fail-closed structural/evidence audit. Never certifies mathematical truth."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
from typing import Any
import yaml


class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate mapping keys instead of silently overwriting them."""


def unique_mapping(loader: UniqueLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    out: dict = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in out:
            raise ValueError(f'duplicate YAML mapping key: {key!r}')
        out[key] = loader.construct_object(value_node, deep=deep)
    return out


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def load(text: str) -> dict[str, Any]:
    data = yaml.load(text, Loader=UniqueLoader)
    if not isinstance(data, dict):
        raise ValueError('proof graph must be a mapping')
    return data


def node_grade(item: Any) -> bool:
    return (isinstance(item, dict) and 'id' in item and 'statement' in item
            and any(key in item for key in ('files', 'file', 'lane'))
            and 'reason' not in item)


def all_deps(item: dict[str, Any]) -> list[str]:
    result: list[str] = []
    for field in ('depends_on', 'proof_depends_on', 'applicability_depends_on'):
        values = item.get(field, []) or []
        if not isinstance(values, list):
            raise ValueError(f'{item.get("id")}: {field} is not a list')
        for value in values:
            if not isinstance(value, str) or not value:
                raise ValueError(f'{item.get("id")}: invalid dependency in {field}: {value!r}')
            if value not in result:
                result.append(value)
    return result


def inspect(data: dict[str, Any], repo: Path | None = None,
            extra_roots: tuple[str, ...] = ()) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    records = data.get('nodes', [])
    if not isinstance(records, list):
        return {'errors':['nodes is not a list'], 'warnings':[],
                'mathematical_certification':False}
    nodes: dict[str, dict] = {}
    for item in records:
        if not isinstance(item, dict) or not isinstance(item.get('id'), str):
            errors.append('node without a string id')
            continue
        key=item['id']
        if key in nodes:
            errors.append(f'duplicate node id: {key}')
        nodes[key]=item
    blocked=data.get('blocked_inferences',[]) or []
    if not isinstance(blocked,list):
        errors.append('blocked_inferences is not a list')
        blocked=[]
    misplaced=[v.get('id') for v in blocked if node_grade(v)]
    errors.extend(f'node-grade record under blocked_inferences: {key}' for key in misplaced)
    blocked_ids=set()
    for value in blocked:
        if not isinstance(value,dict):
            continue
        key=value.get('id')
        if key in blocked_ids:
            errors.append(f'duplicate blocked-inference id: {key}')
        blocked_ids.add(key)
    errors.extend(f'id in both nodes and blocked_inferences: {key}'
                  for key in sorted(set(nodes)&blocked_ids))
    for key,item in nodes.items():
        try:
            deps=all_deps(item)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        for dep in deps:
            if dep not in nodes:
                errors.append(f'{key}: unresolved dependency {dep!r}')
            elif str(nodes[dep].get('status','')).startswith(
                    ('REFUTED','BLOCKED-INFERENCE')):
                errors.append(
                    f'{key}: depends_on points to refuted/blocked claim {dep}; '
                    'classify logic vs provenance')
        status=str(item.get('status',''))
        review=item.get('review')
        if item.get('review_required_for_modified_source'):
            warnings.append(f'{key}: source changed since recorded review; fresh review required')
        if status.startswith(('INDEPENDENT-PASS','PROVED','LITERATURE-PROVED')):
            if not review or review=='pending':
                warnings.append(f'{key}: established label with no pinned review')
        if repo is not None:
            sources=[]
            if isinstance(item.get('file'),str):
                sources.append(item['file'])
            if isinstance(item.get('files'),list):
                sources+=item['files']
            for path in sources:
                if isinstance(path,str) and not (repo/path).exists():
                    warnings.append(f'{key}: missing source file {path}')
            if (isinstance(review,str) and review.endswith('.md')
                    and not review.startswith(('http:','https:'))):
                rp=repo/review
                if not rp.exists():
                    warnings.append(f'{key}: missing review {review}')
                elif (status=='INDEPENDENT-PASS'
                      and re.search(r'PASS[ -]+WITH[ -]+SCOPE',
                                    rp.read_text(errors='replace'),re.I)):
                    warnings.append(
                        f'{key}: unqualified PASS label but review contains '
                        'PASS WITH SCOPE; inspect verdict')
    done:set[str]=set()
    for start in nodes:
        if start in done:
            continue
        stack=[(start,False)]
        active:set[str]=set()
        while stack:
            key,exit_node=stack.pop()
            if exit_node:
                active.discard(key)
                done.add(key)
                continue
            if key in active:
                errors.append(f'dependency cycle reaches {key}')
                continue
            if key in done:
                continue
            active.add(key)
            stack.append((key,True))
            try:
                deps=all_deps(nodes[key])
            except ValueError:
                continue
            for dep in reversed(deps):
                if dep in nodes:
                    stack.append((dep,False))
    metadata=data.get('metadata',{}) or {}
    if not isinstance(metadata,dict):
        errors.append('metadata is not a mapping')
        metadata={}
    roots=set(extra_roots)
    for key in ('primary_frontier','counterexample_frontier'):
        value=metadata.get(key)
        if isinstance(value,str):
            roots.add(value)
    def walk(value: Any) -> None:
        if isinstance(value,dict):
            for sub in value.values():
                walk(sub)
        elif isinstance(value,list):
            for sub in value:
                walk(sub)
        elif (isinstance(value,str)
              and (value in nodes or re.fullmatch(r'[A-Z][A-Z0-9]*_[A-Z0-9_]+',value))):
            roots.add(value)
    walk(data.get('critical_paths',[]))
    errors.extend(f'declared root is not a node: {key}'
                  for key in sorted(roots-set(nodes)))
    closure=set(roots&set(nodes))
    todo=list(closure)
    while todo:
        key=todo.pop()
        try:
            deps=all_deps(nodes[key])
        except ValueError:
            continue
        for dep in deps:
            if dep in nodes and dep not in closure:
                closure.add(dep)
                todo.append(dep)
    unestablished=[key for key in sorted(closure)
                   if not str(nodes[key].get('status','')).startswith(
                       ('INDEPENDENT-PASS','PROVED','LITERATURE-PROVED'))]
    return {'errors':sorted(set(errors)), 'warnings':sorted(set(warnings)),
            'nodes':len(nodes),'misplaced_nodes':misplaced,'roots':sorted(roots),
            'active_dependency_closure':sorted(closure),
            'unestablished_active_nodes':unestablished,
            'semantics':'Existing depends_on treated as necessary pending explicit logic/provenance review.',
            'mathematical_certification':False}


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,
                        default=Path(__file__).resolve().parents[1])
    parser.add_argument('--root',action='append',default=[])
    parser.add_argument('--strict-warnings',action='store_true')
    args=parser.parse_args()
    try:
        result=inspect(load((args.repo/'docs/proof-graph.yaml').read_text()),
                       args.repo,tuple(args.root))
    except (ValueError,yaml.YAMLError,OSError) as exc:
        print(json.dumps({'errors':[str(exc)],
                          'mathematical_certification':False},indent=2))
        return 2
    print(json.dumps(result,indent=2))
    return int(bool(result['errors'] or
                    (args.strict_warnings and result['warnings'])))


if __name__=='__main__':
    raise SystemExit(main())
