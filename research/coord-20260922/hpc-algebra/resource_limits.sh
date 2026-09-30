# Sourced once by each Slurm batch shell, before launching any solver.
# CR_CORE does not schedule memory; reserve <=8 GiB per allocated CPU as well.
if [[ -n ${SLURM_JOB_ID:-} && ${JC2_MEMORY_ROOT:-} != "$BASHPID" ]]; then
  jc2_mem_mib=${SLURM_MEM_PER_NODE:-0}
  jc2_cpus=${SLURM_CPUS_PER_TASK:-1}
  if [[ ! $jc2_mem_mib =~ ^[1-9][0-9]*$ || ! $jc2_cpus =~ ^[1-9][0-9]*$ ]]; then
    echo 'JC2_RESOURCE_ERROR: explicit positive --mem and --cpus-per-task required' >&2
    return 64
  fi
  if (( jc2_mem_mib > jc2_cpus * 8192 )); then
    echo 'JC2_RESOURCE_ERROR: reserve at least one CPU per 8 GiB on CR_CORE clusters' >&2
    return 64
  fi
  # Kernel-enforced per-process address-space cap plus aggregate RSS watchdog.
  # Leave 10% for startup, monitoring and transient allocation between samples.
  jc2_budget_mib=$(( jc2_mem_mib * 9 / 10 ))
  jc2_guard_root=$BASHPID
  python3 "$(dirname "${BASH_SOURCE[0]}")/lib/memory_guard.py" \
    --pid "$jc2_guard_root" --mib "$jc2_budget_mib" >&2 &
  export JC2_MEMORY_ROOT=$jc2_guard_root
  ulimit -Sv "$(( jc2_budget_mib * 1024 ))" || return 64
  ulimit -Hv "$(( jc2_budget_mib * 1024 ))" || return 64
  echo "JC2_RESOURCE_LIMIT cpus=$jc2_cpus requested_mib=$jc2_mem_mib budget_mib=$jc2_budget_mib" >&2
fi
