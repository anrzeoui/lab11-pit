#!/usr/bin/env bash
source "$(dirname "$0")/_common.sh"
verify_source_original
require_file results/pit-start.txt
if grep -q 'assertEquals("A", calc.letterGrade(95))' "$TEST_FILE"; then
  echo 'ERROR: B1 already applied' >&2; exit 1
fi
cp stages/B1/ScholarshipCalculatorTest.java "$TEST_FILE"
mvnlog results/mvn-verify-B1.txt clean verify
cp target/site/jacoco/jacoco.csv results/jacoco-B1.csv
mvnlog results/pit-B1.txt test-compile org.pitest:pitest-maven:mutationCoverage
collect_pit_xml B1
python3 scripts/check_stage.py B1
printf '\nB1 completed: exact assertions, NO boundary tests yet.\n'
printf 'git add src/test/java results/ docs/survivors-B1.md && git commit -m "test(B1): replace weak assertions with exact values"\n'
