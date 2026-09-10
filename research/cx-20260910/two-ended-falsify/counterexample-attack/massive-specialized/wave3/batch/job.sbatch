#!/bin/bash
#SBATCH --job-name=jc2-batch
#SBATCH --cpus-per-task=32
#SBATCH --mem=64G
#SBATCH --time=08:00:00
set -eu
: "${JC2_PYTHON:?}"
: "${JC2_BATCH_SOURCE:?}"
: "${JC2_BATCH_MANIFEST:?}"
: "${JC2_BATCH_STATE:?}"
exec "$JC2_PYTHON" "$JC2_BATCH_SOURCE/batch.py" "$JC2_BATCH_MANIFEST" --state "$JC2_BATCH_STATE" --workers "${JC2_BATCH_WORKERS:-16}" --shard "${JC2_BATCH_SHARD:-0}" --shards "${JC2_BATCH_SHARDS:-1}"
