"""Finish isolated controller validation; no theorem promotion."""
from pathlib import Path
import subprocess
# Reuse the exact previously checked controller amendment, not a moving branch.
original=subprocess.check_output(['git','show','c9d5474cccd283dd6f008c3b6cb4cbd5f15602ca:.jc2-controller/amend.py'],text=True)
exec(compile(original,'frozen-controller-amendment','exec'))

# Conditional consumer proofs can be checked before their missing premise is
# true. Keep this as a one-time implication audit, not a claimed JC2 closure.
replace_once('research/controller-20261003/implement_strategy.py',
    "    globaljobs['terminal-composition'].update(state='blocked',note='Release only after an independently accepted closing law and its exact adapter from ANY of the three candidate routes; no compulsory upper-law or descent prerequisite for another closing route.')",
    "    globaljobs['terminal-composition']=job('Independently reconstruct the three conditional source-to-inverse implication schemas from the exact minimum RNS entrance, same-centre lower bound, purity adapter and four-identity terminal. Prove the implications without assuming any missing upper or vanishing law true.', 'Each of the three stated universal closing premises implies the immutable target at its exact source scope.', 'One-time conditional composition audit; no closure or independent review of the missing premises is inferred.', 'A narrower source scope, changed centre or unreviewed purity adapter is silently substituted; a transformation route omits its own well-foundedness.', note='Audit the conditional consumer now. B0_DIRECT_TERMINAL_AUDIT can be accepted only after fresh independent review; every closing-law node remains separately OPEN.')")
replace_once('research/controller-20261003/implement_strategy.py',
    'Reconstruct the complete source-to-inverse composition after one universal closing law, with no additional descent after a contradiction to minimality.',
    'Reconstruct each conditional source-to-inverse implication at the exact scope of its hypothetical universal closing law; no additional descent follows a contradiction to minimality.')

# Exercise the next phase without writing any synthetic acceptance to the graph.
replace_once('research/controller-20261003/check_strategy.py',
    " assert dispatch['runtime_observed'] is False",
    " assert dispatch['runtime_observed'] is False\n"
    " simulated=State(ROOT,ROOT/'docs/proof-graph.yaml')\n"
    " for key,n in simulated.live.items():\n"
    "  if key.startswith('B0_REVIEW_') and key not in oldidx:\n"
    "   n.update(status='INDEPENDENT-PASS-WITH-SCOPE',gate_accepted=True,review='synthetic-scheduler-test-only')\n"
    " for candidate in simulated.lane_queue.jobs.values():\n"
    "  if candidate.get('lane')=='B0' and candidate.get('package')=='structural-reviews-20261003': candidate['state']='done'\n"
    " post_review=simulated.lane_queue.dispatch()\n"
    " assert post_review['proposed_count']>=7, 'Reviewed-source phase would deadlock before a complete meaningful bundle'\n"
    " assert all(not s.accepted(key) for key in s.live if key.startswith('B0_REVIEW_') and key not in oldidx)\n")
replace_once('research/controller-20261003/check_strategy.py',
    "'agents_launched':0,'independent_mathematical_review':'NOT RUN',",
    "'agents_launched':0,'synthetic_post_review_dispatch_count':post_review['proposed_count'],\n         'synthetic_acceptance_written_to_repository':False,'independent_mathematical_review':'NOT RUN',")

# New files must also pass the cached whitespace check.
p=Path('tests/test_structural_admission.py')
p.write_text(p.read_text().rstrip()+'\n')
