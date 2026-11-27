#!/usr/bin/env bash
source "$(dirname "$0")/_common.sh"
verify_source_original
require_file README.md
for f in results/pit-start.txt results/pit-B1.txt results/pit-B2.txt \
  results/mvn-test-manual-mutant.txt results/mvn-verify-final.txt \
  screenshots/jacoco-start.png screenshots/pit-final.png; do
  require_file "$f"
done
python3 scripts/check_stage.py B2
printf '\nFinal verification, commit/restore status:\n'
git log --oneline -12
git status --short
printf '\nIMPORTANT: Review docs/part-A-classification.md manually for equivalent mutants.\n'
printf 'Use a fresh GitHub clone for final PIT rerun before Teams Turn in.\n'
