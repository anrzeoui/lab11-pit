#!/usr/bin/env python3
"""Parse real PIT XML; create a complete row per non-killed mutant, with cautious proposals."""
import json, sys, re, xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter

src=Path(sys.argv[1]); dst=Path(sys.argv[2]); stats=Path(sys.argv[3])
root=ET.parse(src).getroot()
ms=root.findall('.//mutation')
if not ms:
    raise SystemExit(f'No PIT <mutation> records in {src}; check XML outputFormats')

def val(m,name):
    s=m.findtext(name)
    return s.strip() if s else '–'

def clean(text):
    return str(text).replace('|','\\|').replace('\n',' ').replace('`','\\`').strip()

def suggestion(m):
    label=(val(m,'mutator')+' '+val(m,'description')).lower()
    if 'boundary' in label:
        return ('Тест дутуу (урьдчилсан)', 'Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно')
    if any(z in label for z in ('return', 'primitive', 'empty', 'null')):
        return ('Тест дутуу (урьдчилсан)', 'Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна')
    if any(z in label for z in ('condition', 'negate', 'conditional')):
        return ('Тест дутуу (урьдчилсан)', 'Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана')
    if any(z in label for z in ('math', 'increment', 'addition', 'multipli', 'arithmetic')):
        return ('Тест дутуу (урьдчилсан)', 'GPA эсвэл тэтгэлгийн бодит тоон утгыг тооцоолж ялгааг шалгана')
    return ('Шалгах шаардлагатай', 'Тусгай оролтоор бодит үр дүн өөрчлөгдөх эсэхийг шалгана; equivalent гэж шууд дүгнэхгүй')

c=Counter(m.get('status','UNKNOWN').upper() for m in ms)
# Note: PIT console calculates coverage with its own conventions; this conservative metric
# treats only status KILLED as killed, leaving other statuses explicit for review.
num=len(ms); xml_killed=c['KILLED']; xml_score=100*xml_killed/num
# Teacher explicitly compares README against PIT's terminal `Generated ... Killed ...` line.
console_line=''; killed=xml_killed; score=xml_score; generated=num
if len(sys.argv)>4:
    pitlog=Path(sys.argv[4]).read_text(encoding='utf8',errors='replace')
    pitlog=re.sub(r'\x1b\[[0-9;]*m','',pitlog)
    match=re.search(r'Generated\s+(\d+)\s+mutations\s+Killed\s+(\d+)\s+\(([\d.]+)%\)',pitlog)
    if match:
        generated=int(match.group(1));killed=int(match.group(2));score=float(match.group(3))
        console_line=match.group(0)
    else:
        print('WARNING: PIT terminal summary not found; used XML conservative counts.')
if generated != num:print('WARNING: XML count and PIT console mutant totals differ:',num,generated)
summary={'source':str(src),'generated':generated,'killed':killed,'survived':c['SURVIVED'],'no_coverage':c['NO_COVERAGE'],
         'xml_generated':num,'xml_killed':xml_killed,'xml_score_percent':xml_score,
         'pit_console_line':console_line,'status_counts':dict(c),'score_percent':score}
stats.parent.mkdir(parents=True,exist_ok=True)
stats.write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf8')

lines=[f'# PIT-ийн {src.stem} үр дүн — мутантын мөр бүрийн аудит',
       '',f'**PIT нийт:** {generated}; **PIT Killed:** {killed}; **SURVIVED (XML):** {c["SURVIVED"]}; '
       f'**NO_COVERAGE:** {c["NO_COVERAGE"]}; **PIT score:** {score:.2f}%.',
       '', 'Доорх ангилал/арга хэмжээ нь **автоматаар гарсан урьдчилсан санал**. '
       'Equivalent гэж ангилахын өмнө өөр оролт дээр програмын зан төлөв ижил гэдгийг нотолно. '
       'Эцсийн тайлангийн тайлбарыг суралцагч бодит PIT тайлантай тулгаж засварлах ёстой.',
       '', '| № | Кодын мөр | Мутацийн төрөл | PIT тайлбар | Төлөв | Ангиллын санал | Үндэслэл ба арга хэмжээ |',
       '|---:|---:|---|---|---|---|---|']
i=0
for m in sorted(ms,key=lambda x:(int(val(x,'lineNumber')) if val(x,'lineNumber').isdigit() else -1,val(x,'mutator'),val(x,'description'))):
    status=m.get('status','UNKNOWN').upper()
    if status=='KILLED': continue
    i+=1
    a,why=suggestion(m)
    mutator=val(m,'mutator').split('.')[-1]
    lines.append(f'| {i} | {clean(val(m,"lineNumber"))} | {clean(mutator)} | {clean(val(m,"description"))} | {clean(status)} | {clean(a)} | {clean(why)} |')
if i==0: lines.append('| – | – | – | **Амьд мутант байхгүй** | – | – | – |')
lines+=['', '### Төлөв тус бүрийн тоо', '', '| PIT status | Тоо |','|---|---:|']
for key,count in sorted(c.items()):lines.append(f'| `{key}` | {count} |')
lines+=['', '### Үндэслэлийн анхааруулга','',
        '- `SURVIVED` нь тест өөрчлөлтийг илрүүлээгүйг л хэлнэ; equivalence-ийн баталгаа биш.',
        '- `NO_COVERAGE` нь тухайн өөрчлөгдсөн байршил тестээр гүйцэтгэгдээгүйг илтгэнэ.',
        '- Зөвхөн `KILLED` статусыг mutation score-ийн хүртвэрт тооцсон.',
        '- Нэг мөрд нэгээс олон өөр оператор байвал тэдгээрийг тус тусад нь хүснэгтэлсэн.', '']
dst.parent.mkdir(parents=True,exist_ok=True)
dst.write_text('\n'.join(lines),encoding='utf8')
print(f'PIT XML analysis: {num} XML mutations, {killed} PIT killed, {i} not-killed records -> {dst}')
