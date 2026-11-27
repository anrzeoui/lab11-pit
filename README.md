# Лаборатори №11 — Mutation testing (PIT)

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)
**Оюутан:** Ө. Анар
**Оюутны код:** B242270129
**Тестийн бай:** багшийн `ScholarshipCalculator.java` (starter хувилбарыг өөрчлөөгүй)

## Орчин — бодит терминалын гаралт

```text
openjdk version "21.0.12.1" 2026-08-18
OpenJDK Runtime Environment (build 21.0.12.1+1-1-deb13u1-Debian)
OpenJDK 64-Bit Server VM (build 21.0.12.1+1-1-deb13u1-Debian, mixed mode, sharing)
[1mApache Maven 3.9.9[m
Maven home: /usr/share/maven
Java version: 21.0.12.1, vendor: Debian, runtime: /usr/lib/jvm/java-21-openjdk-amd64
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "6.12.113+deb13-amd64", arch: "amd64", family: "unix"
```

## Алхам 1 — Анхны JaCoCo ба PIT хэмжилт

Тестийн assertion-ууд сул байсан тул код ажилласан эсэхийг хамралт илтгэж байв; харин PIT-д буцах утга/нөхцөлийг өөрчилсөн олон мутант амьд үлдсэн. Хамралт 100% байсан ч буруу үр дүнг тест шалгаж чадахгүй байж болно.

| Үзүүлэлт | Бодит хэмжилт |
|---|---|
| Анхны JUnit | 6 тест, 0 failures, BUILD SUCCESS |
| Анхны JaCoCo Line | 25/25 (100.00%) |
| Анхны JaCoCo Branch | 38/41 (92.68%) |
| Анхны PIT | 17/63 killed = 27.00% |
| Анхны SURVIVED | 46 |

![Анхны JaCoCo тайлангийн screenshot](screenshots/jacoco-start.png)

Нотолгоо: [`mvn-verify-start.txt`](results/mvn-verify-start.txt), [`jacoco-start.csv`](results/jacoco-start.csv), [`pit-start.txt`](results/pit-start.txt).

## Хэсэг A — PIT дээр амьд үлдсэн мутантуудын ангилал

# PIT-ийн pit-start-mutations үр дүн — мутантын мөр бүрийн аудит

**PIT нийт:** 63; **PIT Killed:** 17; **SURVIVED (XML):** 46; **NO_COVERAGE:** 0; **PIT score:** 27.00%.

Доорх ангилал/арга хэмжээ нь **автоматаар гарсан урьдчилсан санал**. Equivalent гэж ангилахын өмнө өөр оролт дээр програмын зан төлөв ижил гэдгийг нотолно. Эцсийн тайлангийн тайлбарыг суралцагч бодит PIT тайлантай тулгаж засварлах ёстой.

| № | Кодын мөр | Мутацийн төрөл | PIT тайлбар | Төлөв | Ангиллын санал | Үндэслэл ба арга хэмжээ |
|---:|---:|---|---|---|---|---|
| 1 | 20 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 2 | 20 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 3 | 23 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 4 | 23 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 5 | 23 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 6 | 23 | EmptyObjectReturnValsMutator | replaced return value with "" for mn/edu/must/sqat/ScholarshipCalculator::letterGrade | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |
| 7 | 24 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 8 | 24 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 9 | 24 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 10 | 24 | EmptyObjectReturnValsMutator | replaced return value with "" for mn/edu/must/sqat/ScholarshipCalculator::letterGrade | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |
| 11 | 25 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 12 | 25 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 13 | 25 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 14 | 25 | EmptyObjectReturnValsMutator | replaced return value with "" for mn/edu/must/sqat/ScholarshipCalculator::letterGrade | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |
| 15 | 26 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 16 | 26 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 17 | 26 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 18 | 26 | EmptyObjectReturnValsMutator | replaced return value with "" for mn/edu/must/sqat/ScholarshipCalculator::letterGrade | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |
| 19 | 27 | EmptyObjectReturnValsMutator | replaced return value with "" for mn/edu/must/sqat/ScholarshipCalculator::letterGrade | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |
| 20 | 36 | SwitchMutator | Changed switch default to be first case | SURVIVED | Шалгах шаардлагатай | Тусгай оролтоор бодит үр дүн өөрчлөгдөх эсэхийг шалгана; equivalent гэж шууд дүгнэхгүй |
| 21 | 38 | MathMutator | Replaced double addition with subtraction | SURVIVED | Тест дутуу (урьдчилсан) | GPA эсвэл тэтгэлгийн бодит тоон утгыг тооцоолж ялгааг шалгана |
| 22 | 40 | MathMutator | Replaced double addition with subtraction | SURVIVED | Тест дутуу (урьдчилсан) | GPA эсвэл тэтгэлгийн бодит тоон утгыг тооцоолж ялгааг шалгана |
| 23 | 44 | PrimitiveReturnsMutator | replaced double return with 0.0d for mn/edu/must/sqat/ScholarshipCalculator::gpa | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |
| 24 | 48 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 25 | 48 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 26 | 48 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 27 | 51 | RemoveConditionalMutator_EQUAL_ELSE | removed conditional - replaced equality check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 28 | 51 | RemoveConditionalMutator_EQUAL_IF | removed conditional - replaced equality check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 29 | 52 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 30 | 52 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 31 | 52 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 32 | 52 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 33 | 52 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 34 | 52 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 35 | 52 | PrimitiveReturnsMutator | replaced int return with 0 for mn/edu/must/sqat/ScholarshipCalculator::scholarship | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |
| 36 | 53 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 37 | 53 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 38 | 53 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 39 | 53 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 40 | 53 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 41 | 53 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 42 | 53 | PrimitiveReturnsMutator | replaced int return with 0 for mn/edu/must/sqat/ScholarshipCalculator::scholarship | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |
| 43 | 54 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 44 | 54 | RemoveConditionalMutator_ORDER_ELSE | removed conditional - replaced comparison check with false | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 45 | 54 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 46 | 54 | PrimitiveReturnsMutator | replaced int return with 0 for mn/edu/must/sqat/ScholarshipCalculator::scholarship | SURVIVED | Тест дутуу (урьдчилсан) | Зөвхөн null/муж биш, буцах утгыг assertEquals-ээр баталгаажуулна |

### Төлөв тус бүрийн тоо

| PIT status | Тоо |
|---|---:|
| `KILLED` | 17 |
| `SURVIVED` | 46 |

### Үндэслэлийн анхааруулга

- `SURVIVED` нь тест өөрчлөлтийг илрүүлээгүйг л хэлнэ; equivalence-ийн баталгаа биш.
- `NO_COVERAGE` нь тухайн өөрчлөгдсөн байршил тестээр гүйцэтгэгдээгүйг илтгэнэ.
- Зөвхөн `KILLED` статусыг mutation score-ийн хүртвэрт тооцсон.
- Нэг мөрд нэгээс олон өөр оператор байвал тэдгээрийг тус тусад нь хүснэгтэлсэн.

### Ангиллын арга

`SURVIVED` гэдэг нь тухайн тестийн багц мутантын өөрчлөлтийг илрүүлээгүйг
илэрхийлнэ. Эхлээд буцах утгыг яг таг шалгадаг тест байгаа эсэх,
дараа нь зааг утгын тест байгаа эсэхийг шалгана. **Equivalent** гэдэг
дүгнэлтийг зөвхөн ямар ч оролтод ажиглагдах зан төлөв өөрчлөгдөхгүйг
үндэслэж нотолсон үед хэрэглэнэ. Дээрх хүснэгтийн ангилал нь автоматаар
гаргасан **урьдчилсан санал**, эцсийн дүгнэлтийг суралцагч өөрөө
нягтлах ёстой.

## Хэсэг B — Тестийн чанарыг сайжруулсан хоёр үе шат

### B1 — Assertion-уудыг яг утгаар шалгасан

Анхны 6 тестийн `assertNotNull` ба мужаар шалгасан `assertTrue` assertion-уудыг `letterGrade`, `gpa`, `scholarship`-ийн **яг хүлээгдэх утгын** `assertEquals` болгосон. Шинэ зааг тест хараахан нэмээгүй тул B1 нь зөвхөн oracle-г хүчтэй болгосон үе шат юм.

### B2 — Зааг утгын болон олон нөхцөлийн тестүүд

`ScholarshipCalculatorBoundaryTest`-ээр үсгэн дүнгийн 90/89.99, 80/79.99, 70/69.99, 60/59.99, 0/100 болон зөвшөөрөгдөх мужийн заагийг нэмж шалгасан. GPA switch-ийн A/B/C/D/F бүх салаа, дундаж, алдаатай оролт, тэтгэлгийн 3.8/15, 3.4/12, 3.0, GPA 0/4 болон credit 0 зааг, зөрчилтэй үеийн утгуудыг assertEquals/assertThrows-оор шалгасан.

| PIT үе шат | Killed / Generated | Mutation score | SURVIVED |
|---|---:|---:|---:|
| Starter | 17/63 | 27.00% | 46 |
| B1 exact assertions | 45/63 | 71.00% | 18 |
| B2 boundary tests | 63/63 | 100.00% | 0 |

Мутацийн нийт тоо тест өөрчлөгдөхөд ялгаатай гарвал бодит тайлан дахь тоог баримталсан. PIT-ийн нэрлэсэн mutation coverage болон XML-ийн status тоог хамтад нь шалгасан.

![Эцсийн PIT тайлангийн screenshot](screenshots/pit-final.png)

Нотолгоо: [`pit-start.txt`](results/pit-start.txt), [`pit-B1.txt`](results/pit-B1.txt), [`pit-B2.txt`](results/pit-B2.txt).

### B2-ийн дараах амьд мутантуудын үр дүн

# PIT-ийн pit-B2-mutations үр дүн — мутантын мөр бүрийн аудит

**PIT нийт:** 63; **PIT Killed:** 63; **SURVIVED (XML):** 0; **NO_COVERAGE:** 0; **PIT score:** 100.00%.

Доорх ангилал/арга хэмжээ нь **автоматаар гарсан урьдчилсан санал**. Equivalent гэж ангилахын өмнө өөр оролт дээр програмын зан төлөв ижил гэдгийг нотолно. Эцсийн тайлангийн тайлбарыг суралцагч бодит PIT тайлантай тулгаж засварлах ёстой.

| № | Кодын мөр | Мутацийн төрөл | PIT тайлбар | Төлөв | Ангиллын санал | Үндэслэл ба арга хэмжээ |
|---:|---:|---|---|---|---|---|
| – | – | – | **Амьд мутант байхгүй** | – | – | – |

### Төлөв тус бүрийн тоо

| PIT status | Тоо |
|---|---:|
| `KILLED` | 63 |

### Үндэслэлийн анхааруулга

- `SURVIVED` нь тест өөрчлөлтийг илрүүлээгүйг л хэлнэ; equivalence-ийн баталгаа биш.
- `NO_COVERAGE` нь тухайн өөрчлөгдсөн байршил тестээр гүйцэтгэгдээгүйг илтгэнэ.
- Зөвхөн `KILLED` статусыг mutation score-ийн хүртвэрт тооцсон.
- Нэг мөрд нэгээс олон өөр оператор байвал тэдгээрийг тус тусад нь хүснэгтэлсэн.

## Хэсэг C — PIT-гүй гар мутант ба өөрийн equivalent мутант

### Гар мутант: `gpa >= 3.8` → `gpa > 3.8`

Тэтгэлгийн дээд нөхцөл дээр яг `gpa=3.8`, `credits=15` оролт өгсөн. Анхны код 100 буцаах ёстой боловч мутант 70 буцаана. Иймээс B2-ийн boundary тест мутантыг илрүүлсэн.

- Maven: **BUILD FAILURE**, 1 failures.
- Унасан тест: `mn.edu.must.sqat.ScholarshipCalculatorBoundaryTest.scholarship_topBoundaryExact38And15`.
- Алдааны мөр: `expected: <100> but was: <70>`.
- Нотолгоо: [`mvn-test-manual-mutant.txt`](results/mvn-test-manual-mutant.txt).

### Өөрийн equivalent мутант (логикийн хувьд адил)

Оролтын шалгалтын `gpa < 0 || gpa > 4 || credits < 0` илэрхийллийн дэд нөхцөлүүдийн дарааллыг `credits < 0 || gpa > 4 || gpa < 0` болгон сольсон. Эдгээр харьцуулалт нь хажуу нөлөөгүй, OR үйлдэл солбицох чанартай тул ямар ч оролтод true/false үр дүн, exception ба буцах утга хэвээр үлдэх учир энэ нь **equivalent** өөрчлөлт болно.

- Maven: **BUILD SUCCESS**, 21 тест.
- Нотолгоо: [`mvn-test-equivalent-mutant.txt`](results/mvn-test-equivalent-mutant.txt).

Мутацийн хоёр хувилбарыг шалгасны дараа `src/main`-ийг Git-ээс сэргээсэн.

## Эцсийн тест ба хамралт

- **21 тест, 0 failures, 0 errors — BUILD SUCCESS**
- **JaCoCo Line:** 25/25 (100.00%)
- **JaCoCo Branch:** 41/41 (100.00%)
- **PIT B2 score:** 100.00% (зорилт ≥85%).
- Багшийн эх кодыг commit дээр өөрчлөөгүй.

## Дүгнэлт

JaCoCo-ийн line coverage нь кодын мөрүүд ажилласан эсэхийг, харин mutation score нь тестүүд зориудаар өөрчилсөн зан төлөвийг таньсан эсэхийг харуулдаг. Эхний сул assertion-уудтай багц мөрийг гүйцэтгэж байсан ч буруу буцах утгуудыг барих боломжгүй байв. B1 үе шатанд assertEquals-ээр тодорхой үр дүн шалгаснаар тестийн oracle хүчтэй болсон. B2 үе шатанд яг зааг болон заагийн өмнөх утга нэмснээр харьцуулалтын boundary мутантуудыг илрүүлэх боломж сайжирсан. Гар мутантын туршилт `3.8` гэсэн ганцхан заагт асар чухал ялгаа гарч болохыг баталсан. Equivalent мутантыг зөвхөн бүх тест PASS болсон гэх үндэслэлээр бус нөхцөлийн логик адил гэдгээр тайлбарлах шаардлагатай. AI туслах хэрэгслээр тест үүсгэх үед зөвхөн test PASS эсвэл coverage өндөр гэдэгт найдахгүй, PIT-ийн mutation score болон үлдсэн мутантуудыг гараар нягтлах хэрэгтэй.

## AI ашиглалт

ChatGPT ашиглан тестийн хувилбарууд, Maven/PIT үе шатны скриптүүд, мутантын тайлангийн бүтцийг боловсруулахад тусламж авсан. Тоон дүн, survived мутантуудын мөр, Maven PASS/FAIL, screenshot-уудыг энэ төслийг локал Debian дээр ажиллуулж авсан бодит гаралтаас бүрдүүлсэн.

## Нотолгооны товч жагсаалт

`results/`: `environment.txt`, `mvn-verify-start.txt`, `jacoco-start.csv`, `pit-start.txt`, `pit-B1.txt`, `pit-B2.txt`, `mvn-test-manual-mutant.txt`, `mvn-test-equivalent-mutant.txt`, `mvn-verify-final.txt`, `jacoco-final.csv`, мөн PIT mutation XML болон summary JSON файлууд.
