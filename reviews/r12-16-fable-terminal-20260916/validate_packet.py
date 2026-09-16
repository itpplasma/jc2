#!/usr/bin/env python3
"""Validate the R12-16 metadata, exact checker, and deliberate mutant.
Not the jc2 repository gate. Requires SymPy and PyYAML.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import yaml

D=Path(__file__).resolve().parent

def must(ok: bool,message: str) -> None:
    if not ok:
        raise AssertionError(message)

def main() -> None:
    manifest=json.loads((D/'source-manifest.json').read_text())
    ledger=yaml.safe_load((D/'review-ledger.yaml').read_text())
    must(manifest['file_count']==len(manifest['files'])==36,'source inventory count')
    paths=[r['path'] for r in manifest['files']]
    must(len(set(paths))==36,'duplicate source path')
    must(sum(p.endswith('.py') for p in paths)==13,'original checker count')
    must(sum(p.endswith('.md') for p in paths)==23,'original note count')
    for r in manifest['files']:
        must(re.fullmatch('[0-9a-f]{40}',r['git_blob_sha']) is not None,'source SHA syntax')
    ids={e['id']:e for e in ledger['entries']}
    must(len(ids)==len(ledger['entries'])==29,'review entry count')
    foundations=set(ledger['foundations'])
    colours={}
    def visit(key: str) -> None:
        if key in foundations:
            return
        must(key in ids,f'unknown dependency {key}')
        must(colours.get(key)!='grey',f'cyclic dependency {key}')
        if colours.get(key)=='black':
            return
        colours[key]='grey'
        e=ids[key]
        must(e['verdict'] in {'PASS','REPAIRED','FAIL','CONDITIONAL'},'verdict syntax')
        for dep in e['depends_on']:
            if e['freeze_eligible_at_exact_scope'] and dep in ids:
                must(ids[dep]['verdict']!='FAIL',f'failed positive dependency {key} -> {dep}')
            visit(dep)
        colours[key]='black'
    for key in ids:
        visit(key)
    must(not ledger['controller_promotion'] and not ledger['kernel_verified'],'promotion contamination')
    run=subprocess.run([sys.executable,str(D/'check_review.py')],text=True,capture_output=True,timeout=45)
    must(run.returncode==0,run.stderr or run.stdout)
    must('161 exact assertions' in run.stdout,'unexpected exact check count')
    mutant=subprocess.run([sys.executable,str(D/'check_review.py'),'--mutant'],
                          text=True,capture_output=True,timeout=45)
    must(mutant.returncode!=0,'mutant incorrectly passed')
    must('source index must be prescribed' in mutant.stderr,'mutant failed for wrong reason')
    expected=json.loads((D/'check-results.json').read_text())
    must(expected['passed']==161 and expected['failed']==0,'stored check count')
    result={'source_files':36,'ledger_entries':29,'dependency_dag':'PASS',
            'no_failed_positive_dependencies':'PASS','exact_assertions':161,
            'exact_checker_exit_code':run.returncode,
            'deliberate_mutant_exit_code':mutant.returncode,
            'mutant_failure':'source index must be prescribed',
            'source_checkers_rerun':False,'repository_gate_run':False,'lean_build_run':False}
    (D/'validation-results.json').write_text(json.dumps(result,indent=2)+'\n')
    if (D/'SHA256SUMS').exists():
        for line in (D/'SHA256SUMS').read_text().splitlines():
            digest,name=line.split('  ',1)
            p=D/name
            must(p.is_file(),f'missing artifact {name}')
            must(hashlib.sha256(p.read_bytes()).hexdigest()==digest,f'artifact hash mismatch {name}')
    print('PASS: packet metadata, dependency DAG, exact checker, deliberate mutant, and available hashes.')

if __name__=='__main__':
    main()
