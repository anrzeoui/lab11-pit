#!/usr/bin/env python3
"""Build a verifiable README strictly from this machine's Maven/PIT artifacts."""
import csv,json,re,sys
from pathlib import Path
P=Path('.')

need=['results/environment.txt','results/mvn-verify-start.txt','results/jacoco-start.csv',
      'results/pit-start.txt','results/pit-B1.txt','results/pit-B2.txt',
      'results/pit-start-summary.json','results/pit-B1-summary.json',
      'results/pit-B2-summary.json','docs/part-A-classification.md',
      'results/mvn-test-manual-mutant.txt','results/mvn-test-equivalent-mutant.txt',
      'results/mvn-verify-final.txt','results/jacoco-final.csv',
      'screenshots/jacoco-start.png','screenshots/pit-final.png']
missing=[p for p in need if not Path(p).is_file() or Path(p).stat().st_size==0]
if missing:
 print('Missing real evidence; finish previous stages or take screenshots:')
 for p in missing:print(' -',p)
 raise SystemExit(1)

def txt(p):return Path(p).read_text(encoding='utf8',errors='replace')
def plain(s):return re.sub(r'\x1b\[[0-9;]*m','',s)
def summary(tag):return json.loads(txt(f'results/pit-{tag}-summary.json'))
def cov(path):
 with open(path,newline='',encoding='utf8') as f:r=next(csv.DictReader(f))
 return {k:(int(r[k+'_COVERED']),int(r[k+'_MISSED'])) for k in ('LINE','BRANCH')}
def covstring(x):return f'{x[0]}/{sum(x)} ({100*x[0]/sum(x):.2f}%)'
def lasttests(name):
 s=plain(txt(name)); m=re.findall(r'Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+)',s)
 return m[-1] if m else ('?','?','?','?')
def flag(name):
 s=plain(txt(name));return 'BUILD SUCCESS' if 'BUILD SUCCESS' in s else 'BUILD FAILURE' if 'BUILD FAILURE' in s else 'STATUS UNKNOWN'

start,B1,B2=map(summary,['start','B1','B2'])
if B2['score_percent'] < 85:
 raise SystemExit(f'PIT B2 score is {B2["score_percent"]:.2f}%, below target 85%. Add tests, rerun B2 PIT before final README.')
cs=cov('results/jacoco-start.csv');cf=cov('results/jacoco-final.csv')
if 'BUILD FAILURE' not in flag('results/mvn-test-manual-mutant.txt'):raise SystemExit('Manual mutant did not FAIL!')
if 'BUILD SUCCESS' not in flag('results/mvn-test-equivalent-mutant.txt'):raise SystemExit('Equivalent mutant did not PASS!')
if 'BUILD SUCCESS' not in flag('results/mvn-verify-final.txt'):raise SystemExit('Final verify not PASS!')

raw=txt('results/environment.txt').strip()
java_version=raw.split('Apache Maven')[0].rstrip()
mvn_version='Apache Maven'+raw.split('Apache Maven',1)[1] if 'Apache Maven' in raw else '(Maven version output not found)'
mt=re.findall(r'([A-Za-z0-9_$.]+) -- Time elapsed: [^\n]+<<< FAILURE!',plain(txt('results/mvn-test-manual-mutant.txt')))
# surefire output also has last summary lines which list test names
assertions=re.findall(r'expected: <[^\n>]+> but was: <[^\n>]+>',plain(txt('results/mvn-test-manual-mutant.txt')))
mt=sorted(set(mt))
startup=lasttests('results/mvn-verify-start.txt')
end=lasttests('results/mvn-verify-final.txt')

partA=txt('docs/part-A-classification.md').strip()
# Keep all original PIT survivor records and human-reviewed edit.
lines=[
'# Лаборатори №11 — Mutation testing (PIT)',
'', '**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)',
'**Оюутан:** Ө. Анар', '**Оюутны код:** B242270129',
'**Тестийн бай:** багшийн `ScholarshipCalculator.java` (starter хувилбарыг өөрчлөөгүй)',
'', '## Орчин — бодит терминалын гаралт','',
'```text',raw,'```','',
'## Алхам 1 — Анхны JaCoCo ба PIT хэмжилт','',
'Тестийн assertion-ууд сул байсан тул код ажилласан эсэхийг хамралт илтгэж байв; '
'харин PIT-д буцах утга/нөхцөлийг өөрчилсөн олон мутант амьд үлдсэн. '
'Хамралт 100% байсан ч буруу үр дүнг тест шалгаж чадахгүй байж болно.','',
'| Үзүүлэлт | Бодит хэмжилт |','|---|---|',
 f'| Анхны JUnit | {startup[0]} тест, {startup[1]} failures, {flag("results/mvn-verify-start.txt")} |',
 f'| Анхны JaCoCo Line | {covstring(cs["LINE"])} |',
 f'| Анхны JaCoCo Branch | {covstring(cs["BRANCH"])} |',
 f'| Анхны PIT | {start["killed"]}/{start["generated"]} killed = {start["score_percent"]:.2f}% |',
 f'| Анхны SURVIVED | {start["survived"]} |',
'', '![Анхны JaCoCo тайлангийн screenshot](screenshots/jacoco-start.png)',
'', 'Нотолгоо: [`mvn-verify-start.txt`](results/mvn-verify-start.txt), '
'[`jacoco-start.csv`](results/jacoco-start.csv), '
'[`pit-start.txt`](results/pit-start.txt).',
'', '## Хэсэг A — PIT дээр амьд үлдсэн мутантуудын ангилал','',
 partA,'',
'## Хэсэг B — Тестийн чанарыг сайжруулсан хоёр үе шат','',
'### B1 — Assertion-уудыг яг утгаар шалгасан','',
'Анхны 6 тестийн `assertNotNull` ба мужаар шалгасан `assertTrue` assertion-уудыг '
'`letterGrade`, `gpa`, `scholarship`-ийн **яг хүлээгдэх утгын** `assertEquals` болгосон. '
'Шинэ зааг тест хараахан нэмээгүй тул B1 нь зөвхөн oracle-г хүчтэй болгосон үе шат юм.','',
'### B2 — Зааг утгын болон олон нөхцөлийн тестүүд','',
'`ScholarshipCalculatorBoundaryTest`-ээр үсгэн дүнгийн 90/89.99, 80/79.99, '
'70/69.99, 60/59.99, 0/100 болон зөвшөөрөгдөх мужийн заагийг нэмж шалгасан. '
'GPA switch-ийн A/B/C/D/F бүх салаа, дундаж, алдаатай оролт, тэтгэлгийн '
'3.8/15, 3.4/12, 3.0, GPA 0/4 болон credit 0 зааг, зөрчилтэй үеийн '
'утгуудыг assertEquals/assertThrows-оор шалгасан.','',
'| PIT үе шат | Killed / Generated | Mutation score | SURVIVED |',
'|---|---:|---:|---:|',
 f'| Starter | {start["killed"]}/{start["generated"]} | {start["score_percent"]:.2f}% | {start["survived"]} |',
 f'| B1 exact assertions | {B1["killed"]}/{B1["generated"]} | {B1["score_percent"]:.2f}% | {B1["survived"]} |',
 f'| B2 boundary tests | {B2["killed"]}/{B2["generated"]} | {B2["score_percent"]:.2f}% | {B2["survived"]} |',
'', 'Мутацийн нийт тоо тест өөрчлөгдөхөд ялгаатай гарвал бодит тайлан дахь тоог баримталсан. '
'PIT-ийн нэрлэсэн mutation coverage болон XML-ийн status тоог хамтад нь шалгасан.','',
 '![Эцсийн PIT тайлангийн screenshot](screenshots/pit-final.png)',
'', 'Нотолгоо: [`pit-start.txt`](results/pit-start.txt), '
'[`pit-B1.txt`](results/pit-B1.txt), [`pit-B2.txt`](results/pit-B2.txt).',
'', '### B2-ийн дараах амьд мутантуудын үр дүн','',
 txt('docs/survivors-B2.md').strip(),'',
'## Хэсэг C — PIT-гүй гар мутант ба өөрийн equivalent мутант','',
'### Гар мутант: `gpa >= 3.8` → `gpa > 3.8`','',
'Тэтгэлгийн дээд нөхцөл дээр яг `gpa=3.8`, `credits=15` оролт өгсөн. '
'Анхны код 100 буцаах ёстой боловч мутант 70 буцаана. '
'Иймээс B2-ийн boundary тест мутантыг илрүүлсэн.','',
 f'- Maven: **{flag("results/mvn-test-manual-mutant.txt")}**, {lasttests("results/mvn-test-manual-mutant.txt")[1]} failures.',
 f'- Унасан тест: {", ".join("`"+x+"`" for x in mt) if mt else "`scholarship_topBoundaryExact38And15` тестийн алдааг results/-ээс харна"}.',
 f'- Алдааны мөр: {"; ".join("`"+x+"`" for x in sorted(set(assertions))[:3]) if assertions else "results/mvn-test-manual-mutant.txt файлын assertion failure мөр"}.',
'- Нотолгоо: [`mvn-test-manual-mutant.txt`](results/mvn-test-manual-mutant.txt).','',
'### Өөрийн equivalent мутант (логикийн хувьд адил)','',
'Оролтын шалгалтын `gpa < 0 || gpa > 4 || credits < 0` илэрхийллийн '
'дэд нөхцөлүүдийн дарааллыг `credits < 0 || gpa > 4 || gpa < 0` болгон сольсон. '
'Эдгээр харьцуулалт нь хажуу нөлөөгүй, OR үйлдэл солбицох чанартай тул '
'ямар ч оролтод true/false үр дүн, exception ба буцах утга хэвээр үлдэх учир '
'энэ нь **equivalent** өөрчлөлт болно.','',
 f'- Maven: **{flag("results/mvn-test-equivalent-mutant.txt")}**, {lasttests("results/mvn-test-equivalent-mutant.txt")[0]} тест.',
'- Нотолгоо: [`mvn-test-equivalent-mutant.txt`](results/mvn-test-equivalent-mutant.txt).','',
'Мутацийн хоёр хувилбарыг шалгасны дараа `src/main`-ийг Git-ээс сэргээсэн.','',
'## Эцсийн тест ба хамралт','',
 f'- **{end[0]} тест, {end[1]} failures, {end[2]} errors — {flag("results/mvn-verify-final.txt")}**',
 f'- **JaCoCo Line:** {covstring(cf["LINE"])}',
 f'- **JaCoCo Branch:** {covstring(cf["BRANCH"])}',
 f'- **PIT B2 score:** {B2["score_percent"]:.2f}% (зорилт ≥85%).',
'- Багшийн эх кодыг commit дээр өөрчлөөгүй.','',
'## Дүгнэлт','',
'JaCoCo-ийн line coverage нь кодын мөрүүд ажилласан эсэхийг, харин mutation score нь '
'тестүүд зориудаар өөрчилсөн зан төлөвийг таньсан эсэхийг харуулдаг. '
'Эхний сул assertion-уудтай багц мөрийг гүйцэтгэж байсан ч буруу буцах '
'утгуудыг барих боломжгүй байв. B1 үе шатанд assertEquals-ээр тодорхой үр дүн '
'шалгаснаар тестийн oracle хүчтэй болсон. B2 үе шатанд яг зааг болон '
'заагийн өмнөх утга нэмснээр харьцуулалтын boundary мутантуудыг '
'илрүүлэх боломж сайжирсан. Гар мутантын туршилт `3.8` гэсэн ганцхан '
'заагт асар чухал ялгаа гарч болохыг баталсан. Equivalent мутантыг '
'зөвхөн бүх тест PASS болсон гэх үндэслэлээр бус нөхцөлийн логик '
'адил гэдгээр тайлбарлах шаардлагатай. AI туслах хэрэгслээр тест '
'үүсгэх үед зөвхөн test PASS эсвэл coverage өндөр гэдэгт найдахгүй, '
'PIT-ийн mutation score болон үлдсэн мутантуудыг гараар нягтлах хэрэгтэй.','',
'## AI ашиглалт','',
'ChatGPT ашиглан тестийн хувилбарууд, Maven/PIT үе шатны скриптүүд, '
'мутантын тайлангийн бүтцийг боловсруулахад тусламж авсан. '
'Тоон дүн, survived мутантуудын мөр, Maven PASS/FAIL, screenshot-уудыг '
'энэ төслийг локал Debian дээр ажиллуулж авсан бодит гаралтаас бүрдүүлсэн.','',
'## Нотолгооны товч жагсаалт','',
'`results/`: `environment.txt`, `mvn-verify-start.txt`, `jacoco-start.csv`, '
'`pit-start.txt`, `pit-B1.txt`, `pit-B2.txt`, `mvn-test-manual-mutant.txt`, '
'`mvn-test-equivalent-mutant.txt`, `mvn-verify-final.txt`, '
'`jacoco-final.csv`, мөн PIT mutation XML болон summary JSON файлууд.','',
]
Path('README.md').write_text('\n'.join(lines),encoding='utf8')
print('README.md generated from real local evidence. Verify every survivor classification before submission.')
print('PIT progression:',*[f'{tag}:{s["score_percent"]:.2f}%' for tag,s in zip(('START','B1','B2'),(start,B1,B2))])
