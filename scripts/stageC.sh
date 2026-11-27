#!/usr/bin/env bash
source "$(dirname "$0")/_common.sh"
verify_source_original
require_file results/pit-B2.txt
for n in manual equivalent; do
  if [[ -s "results/mvn-test-${n}-mutant.txt" ]]; then
    echo "ERROR: C already has results/mvn-test-${n}-mutant.txt" >&2; exit 1
  fi
done
restore_main() { git restore -- "$SOURCE_FILE"; }
trap restore_main EXIT
python3 - <<'PY'
from pathlib import Path
p=Path('src/main/java/mn/edu/must/sqat/ScholarshipCalculator.java')
s=p.read_text(encoding='utf8'); a='if (gpa >= 3.8 && credits >= 15) return 100;'; b='if (gpa > 3.8 && credits >= 15) return 100;'
assert s.count(a)==1, 'manual mutant target missing or duplicated'
p.write_text(s.replace(a,b,1),encoding='utf8')
PY
set +e
mvnlog results/mvn-test-manual-mutant.txt test
status=$?
set -e
printf 'Manual boundary mutant Maven exit=%s (expected nonzero)\n' "$status"
[[ "$status" -ne 0 ]] || { echo 'ERROR: boundary mutant survived! Fix B2 tests.' >&2; exit 1; }
restore_main
python3 - <<'PY'
from pathlib import Path
p=Path('src/main/java/mn/edu/must/sqat/ScholarshipCalculator.java')
s=p.read_text(encoding='utf8'); a='if (gpa < 0 || gpa > 4 || credits < 0) {'; b='if (credits < 0 || gpa > 4 || gpa < 0) {'
assert s.count(a)==1,'equivalent mutant target missing or duplicated'
p.write_text(s.replace(a,b,1),encoding='utf8')
PY
mvnlog results/mvn-test-equivalent-mutant.txt test
restore_main
mvnlog results/mvn-verify-final.txt clean verify
cp target/site/jacoco/jacoco.csv results/jacoco-final.csv
verify_source_original
printf '\nC completed. Mutant changes restored. Manual mutation must FAIL; equivalent mutant must PASS.\n'
printf 'git add results/ && git commit -m "test(C): document manual and equivalent mutation experiments"\n'
