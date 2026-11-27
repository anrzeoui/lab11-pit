#!/usr/bin/env bash
source "$(dirname "$0")/_common.sh"
verify_source_original
[[ -d .git ]] || { echo 'Run stage0 first' >&2; exit 1; }
# XML is needed for transparent, per-mutation classification; do NOT modify src/main or tests.
python3 - <<'PY'
from pathlib import Path
p=Path('pom.xml'); s=p.read_text(encoding='utf-8')
if '<outputFormats>' not in s:
    target='''        <configuration>
          <targetClasses>'''
    replacement='''        <configuration>
          <outputFormats><param>HTML</param><param>XML</param></outputFormats>
          <targetClasses>'''
    assert target in s, 'Unexpected pom.xml: PIT configuration not found'
    p.write_text(s.replace(target,replacement,1),encoding='utf-8')
PY
for entry in 'stages/' '__pycache__/' '*.pyc'; do
  grep -qxF "$entry" .gitignore || printf '%s\n' "$entry" >> .gitignore
done
{ java -version 2>&1; mvn -version 2>&1; } | tee results/environment.txt
mvnlog results/mvn-verify-start.txt clean verify
require_file target/site/jacoco/jacoco.csv
cp target/site/jacoco/jacoco.csv results/jacoco-start.csv
mvnlog results/pit-start.txt test-compile org.pitest:pitest-maven:mutationCoverage
collect_pit_xml start
python3 scripts/check_stage.py start
bash scripts/capture_report.sh jacoco-start || true
printf '\nPlease capture screenshot of JaCoCo START report: screenshots/jacoco-start.png\n'
echo 'BEFORE COMMIT: inspect PIT results, survivors-start.md, and screenshot.'
echo 'git add .gitignore pom.xml scripts/ docs/survivors-start.md results/ screenshots/jacoco-start.png'
echo 'git commit -m "test: record baseline JaCoCo and PIT measurements"'
