# Лаборатори №11 — Mutation testing (PIT)

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)  
**Оюутан:** Ө. Анар  
**Оюутны код:** B242270129  
**Тестийн бай:** багшийн `src/main/java/mn/edu/must/sqat/ScholarshipCalculator.java`; starter кодыг өөрчлөөгүй.

## Ажлын орчин — терминалын гаралт

`java -version`:

```text
openjdk version "21.0.12.1" 2026-08-18
OpenJDK Runtime Environment (build 21.0.12.1+1-1-deb13u1-Debian)
OpenJDK 64-Bit Server VM (build 21.0.12.1+1-1-deb13u1-Debian, mixed mode, sharing)
```

`mvn -version`:

```text
Apache Maven 3.9.9
Maven home: /usr/share/maven
Java version: 21.0.12.1, vendor: Debian, runtime: /usr/lib/jvm/java-21-openjdk-amd64
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "6.12.113+deb13-amd64", arch: "amd64", family: "unix"
```

## Алхам 1 — Анхны JaCoCo ба PIT хэмжилт

Starter-ийн 6 JUnit тест бүгд амжилттай ажилласан боловч анхны assertion-ууд буцах утгыг нарийн шалгаагүй. JaCoCo мөр гүйцэтгэсэн эсэхийг хэмжсэн учраас **25/25 Line = 100%** гарсан; харин PIT-ээр `STRONGER` мутацуудыг оруулахад **63-аас зөвхөн 17-г** тестүүд илрүүлсэн. Код гүйцэтгэсэн ч буруу логик/гаралтыг зөвшөөрч болохыг энэ ялгаа харуулж байна.

| Үзүүлэлт | Бодит үр дүн |
|---|---:|
| Starter JUnit | 6 тест; 0 failure; BUILD SUCCESS |
| JaCoCo Line | 25/25 = 100.00% |
| JaCoCo Branch | 38/41 = 92.68% |
| PIT Mutation Coverage | 17/63 = 27% (PIT тайлангийн тоймлол) |
| SURVIVED | 46 |

![Анхны JaCoCo тайлан](screenshots/jacoco-start.png)

Нотолгоо: [`mvn-verify-start.txt`](results/mvn-verify-start.txt), [`jacoco-start.csv`](results/jacoco-start.csv), [`pit-start.txt`](results/pit-start.txt), [`pit-start-mutations.xml`](results/pit-start-mutations.xml).

## Хэсэг A — 46 SURVIVED мутантын эцсийн шинжилгээ

Эдгээр 46 мутант тус бүр **ажиглагдах үр дүнг өөрчилдөг** ба B2 шатанд бүгд `KILLED` болсон учир ангилал нь **«Тест дутуу»**, equivalent биш. Доорх хүснэгтэд ижил мөрөнд олон мутаци үүссэн бол `index/block`-оор ялгасан. «Мутантын үр дүн» нь тухайн нэг мутацийг дангаар хэрэгжүүлэх үеийн ялгааг илэрхийлнэ.

| № | Java мөр; mutator (`index/block`) | Бодит оролт | Зөв гаралт | Мутацийн дараах ялгаа, шалтгаан | Устгасан JUnit тест |
|---:|---|---|---|---|---|
| 1 | `20`; Boundary (`6/0`) | `letterGrade(0)` | `"F"` | **`IllegalArgumentException`** — `score < 0`-ийг `score <= 0` болговол зөвшөөрөгдөх 0 оноог буруу хасна. | `grade_exactThresholds` |
| 2 | `20`; Boundary (`10/1`) | `letterGrade(100)` | `"A"` | **`IllegalArgumentException`** — `score > 100`-г `score >= 100` болгосноор зөвшөөрөгдөх 100 оноог буруу хасна. | `grade_exactThresholds` |
| 3 | `23`; Boundary (`26/4`) | `letterGrade(90)` | `"A"` | **`"B"`** — `>= 90`-ийг `> 90` болгосноор A ангиллын яг доод зааг B болно. | `grade_exactThresholds` |
| 4 | `23`; Condition=false (`26/4`) | `letterGrade(95)` | `"A"` | **`"B"`** — 90-ээс дээших онооны шалгалтыг үргэлж худал болговол A салбар алгасагдана. | `letterGrade_returnsSomethingForAllRanges` |
| 5 | `23`; Condition=true (`26/4`) | `letterGrade(85)` | `"B"` | **`"A"`** — 90-ийн шалгалтыг үргэлж үнэн болгосноор 85 оноог A гэж буруу ангилна. | `letterGrade_returnsSomethingForAllRanges` |
| 6 | `23`; Return-empty (`28/5`) | `letterGrade(95)` | `"A"` | **`""`** — A буцаах салбарыг хоосон String болгосныг `assertNotNull` илрүүлэхгүй, `assertEquals` илрүүлнэ. | `letterGrade_returnsSomethingForAllRanges` |
| 7 | `24`; Boundary (`35/6`) | `letterGrade(80)` | `"B"` | **`"C"`** — B ангиллын `>= 80`-ийг `> 80` болговол яг 80 оноо C болно. | `grade_exactThresholds` |
| 8 | `24`; Condition=false (`35/6`) | `letterGrade(85)` | `"B"` | **`"C"`** — B ангиллын шалгалт худал болсон тул 85 оноо C салбарт хүрнэ. | `letterGrade_returnsSomethingForAllRanges` |
| 9 | `24`; Condition=true (`35/6`) | `letterGrade(75)` | `"C"` | **`"B"`** — B ангиллын шалгалт үргэлж үнэн болсон тул 75 оноо B болно. | `letterGrade_returnsSomethingForAllRanges` |
| 10 | `24`; Return-empty (`37/7`) | `letterGrade(85)` | `"B"` | **`""`** — B үсгийн оронд хоосон String буцна; яг утгын assertion үүнийг барьдаг. | `letterGrade_returnsSomethingForAllRanges` |
| 11 | `25`; Boundary (`44/8`) | `letterGrade(70)` | `"C"` | **`"D"`** — C ангиллын 70-ын зааг `>=`-ээс `>` болж өөрчлөгдөхөд D болно. | `grade_exactThresholds` |
| 12 | `25`; Condition=false (`44/8`) | `letterGrade(75)` | `"C"` | **`"D"`** — C ангиллын нөхцөл худал болсноор 75 оноо D салбар руу шилжинэ. | `letterGrade_returnsSomethingForAllRanges` |
| 13 | `25`; Condition=true (`44/8`) | `letterGrade(65)` | `"D"` | **`"C"`** — C ангиллын нөхцөл үнэн болгогдвол 65 оноо C гэж буруу тооцогдоно. | `letterGrade_returnsSomethingForAllRanges` |
| 14 | `25`; Return-empty (`46/9`) | `letterGrade(75)` | `"C"` | **`""`** — C буцаах салбарыг хоосон тэмдэгт мөрөөр сольсон нь `assertEquals` дээр илэрнэ. | `letterGrade_returnsSomethingForAllRanges` |
| 15 | `26`; Boundary (`53/10`) | `letterGrade(60)` | `"D"` | **`"F"`** — D ангиллын 60-ын заагийг хатуу `>` болгосноор 60 оноо F болно. | `grade_exactThresholds` |
| 16 | `26`; Condition=false (`53/10`) | `letterGrade(65)` | `"D"` | **`"F"`** — D нөхцөлийг худал болгосноор 65 оноо F салбарт орно. | `letterGrade_returnsSomethingForAllRanges` |
| 17 | `26`; Condition=true (`53/10`) | `letterGrade(30)` | `"F"` | **`"D"`** — D нөхцөлийг үнэн болгосноор 30 оноо D гэж буруу тооцогдоно. | `letterGrade_returnsSomethingForAllRanges` |
| 18 | `26`; Return-empty (`55/11`) | `letterGrade(65)` | `"D"` | **`""`** — D ангиллын буцах String хоосон болж өөрчлөгдсөнийг яг утгын тест ялгана. | `letterGrade_returnsSomethingForAllRanges` |
| 19 | `27`; Return-empty (`60/12`) | `letterGrade(30)` | `"F"` | **`""`** — Эцсийн F салбарын буцах String хоосон болж өөрчлөгдөнө. | `letterGrade_returnsSomethingForAllRanges` |
| 20 | `36`; Switch default (`88/21`) | `gpa(new double[]{40})` | `0.0` | **`4.0`** — F-д харгалзах `default` салбар A-ийн эхний салбар шиг ажилласнаар F оноог 4 гэж нэмнэ. | `gpa_isAlwaysInRange` |
| 21 | `38`; Arithmetic +→− (`102/23`) | `gpa(new double[]{85})` | `3.0` | **`-3.0`** — B ангиллын `total += 3` үйлдэл `total -= 3` болж голч сөрөг болно. | `gpa_isAlwaysInRange` |
| 22 | `40`; Arithmetic +→− (`118/25`) | `gpa(new double[]{65})` | `1.0` | **`-1.0`** — D ангиллын `total += 1` үйлдэл `total -= 1` болж буруу дундаж өгнө. | `gpa_isAlwaysInRange` |
| 23 | `44`; Return-zero (`134/27`) | `gpa(new double[]{95})` | `4.0` | **`0.0`** — Тооцоолсон GPA-г буцаахын оронд тогтмол `0.0` өгч байна. | `gpa_isAlwaysInRange` |
| 24 | `48`; Boundary (`6/0`) | `scholarship(0,0,false)` | `0` | **`IllegalArgumentException`** — `gpa < 0` → `gpa <= 0` болвол хүчинтэй 0.0 GPA-г хүчингүй болгоно. | `scholarship_inputMinMaxAreValid` |
| 25 | `48`; Boundary (`12/2`) | `scholarship(4.0,100,false)` | `100` | **`IllegalArgumentException`** — `gpa > 4` → `gpa >= 4` болвол хүчинтэй 4.0 GPA-г хасна. | `scholarship_inputMinMaxAreValid` |
| 26 | `48`; Condition=true (`6/0`) | `scholarship(-1.0,20,true)` | `IllegalArgumentException` | **`0` буюу exception алга** — Сөрөг GPA-г хасах хамгаалалтын нөхцөл алдагдвал `hasViolation=true` салбар 0 буцааж буруу оролтыг зөвшөөрнө. | `scholarship_invalidStillThrowsBeforeViolationCheck` |
| 27 | `51`; Equality=false (`25/5`) | `scholarship(4.0,20,true)` | `0` | **`100`** — Сахилгын зөрчлийн нөхцөлийг худал болгосноор зөрчилтэй хүнд дээд тэтгэлэг олгоно. | `scholarship_isAlwaysValidPercent` |
| 28 | `51`; Equality=true (`25/5`) | `scholarship(3.9,16,false)` | `100` | **`0`** — Сахилгын зөрчлийн нөхцөлийг үнэн болгосноор зөрчилгүй хүний тэтгэлгийг 0 болгоно. | `scholarship_isAlwaysValidPercent` |
| 29 | `52`; Boundary (`34/7`) | `scholarship(3.8,15,false)` | `100` | **`70`** — Дээд шатны `gpa >= 3.8` нь `> 3.8` болсноор яг 3.8 GPA-г 100%-аас хасна. | `scholarship_topBoundaryExact38And15` |
| 30 | `52`; Boundary (`37/8`) | `scholarship(4.0,15,false)` | `100` | **`70`** — Дээд шатны `credits >= 15` нь `> 15` болсноор яг 15 кредитийг хасна. | `scholarship_topBoundaryExact38And15` |
| 31 | `52`; Condition=false (`34/7`) | `scholarship(3.9,16,false)` | `100` | **`70`** — Дээд шатны GPA нөхцөлийг худал болговол хангалттай GPA, кредиттэй оролт дараагийн 70 шатанд орно. | `scholarship_isAlwaysValidPercent` |
| 32 | `52`; Condition=false (`37/8`) | `scholarship(3.9,16,false)` | `100` | **`70`** — Кредитийн нөхцөлийг худал болговол 16 кредиттэй байсан ч 100 шат алгасагдана. | `scholarship_isAlwaysValidPercent` |
| 33 | `52`; Condition=true (`34/7`) | `scholarship(3.7999,15,false)` | `70` | **`100`** — Дээд шатны GPA нөхцөлийг хүчингүй үнэн болгосноор 3.8-аас доош GPA 100 авч болно. | `scholarship_topBoundaryJustBelowGpaOrCredits` |
| 34 | `52`; Condition=true (`37/8`) | `scholarship(3.8,12,false)` | `70` | **`100`** — 15-аас цөөн кредиттэй хүнийг дээд шатанд буруу оруулна. | `scholarship_middleBoundaryExact34And12` |
| 35 | `52`; Return-zero (`39/9`) | `scholarship(3.9,16,false)` | `100` | **`0`** — Дээд шатны тэтгэлгийн буцах 100 оноог 0 болгоно. | `scholarship_isAlwaysValidPercent` |
| 36 | `53`; Boundary (`46/10`) | `scholarship(3.4,12,false)` | `70` | **`50`** — Дунд шатны GPA-ийн `>= 3.4` нь `> 3.4` болж яг зааг утгыг хасна. | `scholarship_middleBoundaryExact34And12` |
| 37 | `53`; Boundary (`49/11`) | `scholarship(3.8,12,false)` | `70` | **`50`** — Дунд шатны `credits >= 12` нь `> 12` болж яг 12 кредиттэй хүн 50 авна. | `scholarship_middleBoundaryExact34And12` |
| 38 | `53`; Condition=false (`46/10`) | `scholarship(3.5,13,false)` | `70` | **`50`** — Дунд шатны GPA шалгалтыг худал болговол 3.5 GPA-тай хүний 70 оноо 50 болно. | `scholarship_isAlwaysValidPercent` |
| 39 | `53`; Condition=false (`49/11`) | `scholarship(3.5,13,false)` | `70` | **`50`** — Кредитийн шалгалтыг худал болговол 13 кредит хангалттай байсан ч 70 шат алгасагдана. | `scholarship_isAlwaysValidPercent` |
| 40 | `53`; Condition=true (`46/10`) | `scholarship(3.3999,12,false)` | `50` | **`70`** — 3.4-өөс бага GPA-тай хүн GPA нөхцөлийг буруу давж 70 авна. | `scholarship_middleBoundaryJustBelowGpaOrCredits` |
| 41 | `53`; Condition=true (`49/11`) | `scholarship(4.0,0,false)` | `50` | **`70`** — 0 кредиттэй хүнийг 12 кредитийн шаардлага хангасан мэт үзнэ. | `scholarship_inputMinMaxAreValid` |
| 42 | `53`; Return-zero (`51/12`) | `scholarship(3.5,13,false)` | `70` | **`0`** — Дунд шатны 70 онооны буцах утгыг 0 болгосон. | `scholarship_isAlwaysValidPercent` |
| 43 | `54`; Boundary (`58/13`) | `scholarship(3.0,0,false)` | `50` | **`0`** — Доод шатны `gpa >= 3.0` нь `> 3.0` болсноор яг 3.0 GPA-г тэтгэлэггүй болгоно. | `scholarship_lowBoundaryExact3AndJustBelow` |
| 44 | `54`; Condition=false (`58/13`) | `scholarship(3.1,5,false)` | `50` | **`0`** — Доод шатны нөхцөлийг худал болговол 3.1 GPA-тай хүн тэтгэлэггүй болно. | `scholarship_isAlwaysValidPercent` |
| 45 | `54`; Condition=true (`58/13`) | `scholarship(2.0,1,false)` | `0` | **`50`** — Доод шатны нөхцөл үнэн болсноор 3.0-аас бага GPA-тай хүнд 50 олгоно. | `scholarship_isAlwaysValidPercent` |
| 46 | `54`; Return-zero (`60/14`) | `scholarship(3.1,5,false)` | `50` | **`0`** — Доод шатны 50 онооны буцах утгыг 0 болгосон. | `scholarship_isAlwaysValidPercent` |

**A хэсгийн дүгнэлт:** Анхны `assertNotNull` нь String хоосон болсон ч PASS байж болох байсан; `assertEquals` болгосноор буцах утга болон арифметикийн мутантууд илэрсэн. B1 дээр үлдсэн 18 мутантын дийлэнх нь яг заагийн нөхцөлүүдтэй холбоотой байв. `letterGrade`-ийн 90/80/70/60, тэтгэлгийн 3.8/15, 3.4/12, 3.0, хүчинтэй 0/4 заагийг B2-д шалгаснаар эхэнд амьд байсан 46 мутантыг бүгдийг илрүүлсэн. Тухайлбал `SwitchMutator` нь F ангиллын `gpa([40])`-д 0.0 биш 4.0 өгөх боломжтой тул equivalent биш; `gpa_isAlwaysInRange` тест үүнийг илрүүлсэн.

Дэлгэрэнгүй дүн: [`docs/part-A-classification.md`](docs/part-A-classification.md); анхны жагсаалт: [`docs/survivors-start.md`](docs/survivors-start.md).

## Хэсэг B — Тестийн чанарыг сайжруулсан хоёр үе шат

### B1 — Assertion-уудыг хүчтэй болгох

Анхны 6 тестийг хэвээр хадгалж, `assertNotNull` ба мужийн `assertTrue` шалгалтуудыг **яг буцах утгын** `assertEquals` болгосон. Жишээ нь `letterGrade(95)`-д заавал `"A"`, `gpa([95,85])`-д 3.5, `scholarship(3.9,16,false)`-д 100 буцахыг шалгасан. Энэ үед нэмэлт boundary тест хараахан ороогүй байсан тул 18 мутант амьд үлдсэн.

### B2 — Зааг утга ба нийлмэл нөхцөл шалгах

`ScholarshipCalculatorBoundaryTest.java`-д 15 тест нэмж, 90/89.99, 80/79.99, 70/69.99, 60/59.99, онооны 0/100 ба түүнээс гаднах оролт; тэтгэлгийн 3.8/15, 3.4/12, 3.0, GPA 0/4, кредит 0 заагийг шалгасан. GPA-ийн A/B/C/D/F бүх ангилал, дундаж, буруу оролт болон сахилгын зөрчлийн нөхцөлийг мөн хамруулсан.

| PIT үе шат | Killed / Generated | PIT-ийн Mutation Coverage | SURVIVED |
|---|---:|---:|---:|
| Starter | 17/63 | 27% | 46 |
| B1 | 45/63 | 71% | 18 |
| B2 | **63/63** | **100%** | **0** |

Эдгээр хувь нь PIT-ийн `Generated ... Killed ...` мөрийн бүхэл хувийн тайлагнал; 45/63-ыг аравтын бутархайгаар илэрхийлбэл 71.43% болно. Нотолгоо: [`pit-start.txt`](results/pit-start.txt), [`pit-B1.txt`](results/pit-B1.txt), [`pit-B2.txt`](results/pit-B2.txt) болон ижил нэртэй mutation XML/summary JSON файлууд.

![Эцсийн PIT тайлан](screenshots/pit-final.png)

B1-ийн дараах 18 амьд мутантын тусгай тайлбар: [`docs/survivors-B1.md`](docs/survivors-B1.md). B2-д амьд мутант үлдээгүй: [`docs/survivors-B2.md`](docs/survivors-B2.md).

## Хэсэг C — PIT-гүй гар мутаци болон equivalent өөрчлөлт

### Гар мутаци: `gpa >= 3.8` → `gpa > 3.8`

`scholarship(3.8,15,false)` нь үндсэн кодод 100 буцаана. Гар мутацид яг 3.8 заагийг оруулахгүй бол 70 болж буурсан. `ScholarshipCalculatorBoundaryTest.scholarship_topBoundaryExact38And15` тест унаж, `expected: <100> but was: <70>` гэж бүртгэгдсэн: **21 тест, 1 failure, BUILD FAILURE**.

Нотолгоо: [`results/mvn-test-manual-mutant.txt`](results/mvn-test-manual-mutant.txt).

### Өөрийн equivalent өөрчлөлт

Оролтын шалгалтын `gpa < 0 || gpa > 4 || credits < 0` дэд нөхцөлүүдийг `credits < 0 || gpa > 4 || gpa < 0` гэсэн дараалалд шилжүүлсэн. Эдгээр гурван харьцуулалт хажуу нөлөөгүй, OR нөхцөлийн логик утга өөрчлөгдөхгүй, ижил тохиолдолд нэг `IllegalArgumentException("Буруу оролт")` үүснэ. Иймд хүчинтэй/хүчингүй оролтын ялгаа болон тэтгэлгийн буцах утга хэвээр. **21 тест, 0 failure, BUILD SUCCESS**.

Нотолгоо: [`results/mvn-test-equivalent-mutant.txt`](results/mvn-test-equivalent-mutant.txt). Мутаци бүрийн дараа `src/main`-ийг Git-ээс сэргээсэн.

## Эцсийн тест ба JaCoCo

- **21 JUnit тест**, 0 failure, 0 error, `BUILD SUCCESS` — [`mvn-verify-final.txt`](results/mvn-verify-final.txt)
- **Line 25/25 = 100%**, **Branch 41/41 = 100%** — [`jacoco-final.csv`](results/jacoco-final.csv)
- **PIT 63/63 = 100%**, багшийн ≥85%-ийн зорилтыг хангасан — [`pit-B2.txt`](results/pit-B2.txt)
- `src/main` анхны `Starter` commit-тэй ижил үлдсэн.

## Дүгнэлт

JaCoCo-ийн line coverage нь кодын аль мөр гүйцэтгэгдсэнийг хэмждэг бол PIT нь зориудаар өөрчилсөн кодын буруу зан төлөвийг тест илрүүлж чадаж байгаа эсэхийг хэмждэг. Эхний сул тестүүд 25/25 мөрийг хамарсан атлаа 46 мутантыг алдсан нь хамралтын хувь дангаараа тестийн чанарыг батлахгүйг харуулсан. B1-д `assertEquals` ашиглахад буруу String, дундаж, тэтгэлгийн буцах утгууд илэрч mutation score 27%-аас 71% болсон. Харин B2-д 0, 100, 90/80/70/60, GPA ба кредитийн яг заагуудыг нэмэхэд оноо 100% хүрсэн. Нийлмэл нөхцөлийн нэг шалгалтыг буруу өөрчилсөн мутант зөвхөн тухайн шалгалт болон бусад шалгалтыг салгаж шалгах оролтоор илэрдэг. Гар мутаци 3.8-ийн заагийг орхивол 100%-ийн тэтгэлэг 70 болох бодит эрсдэлийг харуулсан. Equivalent мутантын тухайд тест PASS болсон гэхээс илүү логикийн эквивалент чанарыг тайлбарлах нь шаардлагатай. AI туслах тестийн санаа гаргахад хэрэгтэй ч бодит PIT XML, мутацийн зан төлөв, JUnit assertion-ыг нягтлахгүйгээр өндөр coverage-д итгэж болохгүй.

## AI хэрэгслийн хэрэглээ

ChatGPT-ийг JUnit тестийн хувилбар, PIT-ийн гаралтын анализ, мутантын мөр/төрөл болон оролтын ялгааг тайлбарлах, Markdown тайланг найруулахад ашигласан. Mutation coverage болон тестийн PASS/FAIL дүнг Debian дээр ажиллуулсан бодит PIT, Maven, JaCoCo файлуудаас авсан.

## Нотолгооны файлууд

`results/`: `environment.txt`, `mvn-verify-start.txt`, `jacoco-start.csv`, `pit-start.txt`, `pit-start-mutations.xml`, `pit-start-summary.json`, `mvn-verify-B1.txt`, `jacoco-B1.csv`, `pit-B1.txt`, `pit-B1-mutations.xml`, `pit-B1-summary.json`, `mvn-verify-B2.txt`, `jacoco-B2.csv`, `pit-B2.txt`, `pit-B2-mutations.xml`, `pit-B2-summary.json`, `mvn-test-manual-mutant.txt`, `mvn-test-equivalent-mutant.txt`, `mvn-verify-final.txt`, `jacoco-final.csv`. `screenshots/`: `jacoco-start.png`, `pit-final.png`. `target/` нь `.gitignore`-д байгаа.
