#!/usr/bin/env bash
source "$(dirname "$0")/_common.sh"
verify_source_original
require_file results/pit-B1.txt
if [[ -f src/test/java/mn/edu/must/sqat/ScholarshipCalculatorBoundaryTest.java ]]; then
  echo 'ERROR: B2 already applied' >&2; exit 1
fi
cp stages/B2/ScholarshipCalculatorBoundaryTest.java src/test/java/mn/edu/must/sqat/
mvnlog results/mvn-verify-B2.txt clean verify
cp target/site/jacoco/jacoco.csv results/jacoco-B2.csv
mvnlog results/pit-B2.txt test-compile org.pitest:pitest-maven:mutationCoverage
collect_pit_xml B2
python3 scripts/check_stage.py B2
bash scripts/capture_report.sh pit-final || true
printf '\nCapture screenshot of final PIT HTML report: screenshots/pit-final.png\n'
echo 'Review mutation coverage (target >=85%) and remaining survivors before commit.'
echo 'git add src/test/java results/ docs/survivors-B2.md screenshots/pit-final.png'
echo 'git commit -m "test(B2): add grade GPA scholarship and input boundary tests"'
