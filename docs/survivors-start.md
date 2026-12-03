# Starter PIT — 46 SURVIVED мутантын бодит оролттой аудит

**Шинжилгээний суурь:** `results/pit-start-mutations.xml` ба `results/pit-B2-mutations.xml`; `ScholarshipCalculator.java`-ийн бодит мөр, PIT mutator, bytecode index/block, JUnit тестийн нэр.

Анхны сул тестүүд 63 мутантаас 17-г илрүүлсэн, **46 нь SURVIVED** байв. B1 дээр 45/63, B2 дээр 63/63 `KILLED` болсон. Анхны 46 мутантын **бүгдийнх нь эцсийн ангилал — «Тест дутуу»**: B2-ийн тестүүд тэдгээрийг илрүүлсэн учраас equivalent биш. Хүснэгтэд ижил мөрөнд олон мутант байсныг `index` болон `block` утгаар ялгасан. «Мутантын үр дүн» нь тухайн мутацийг дангаар идэвхжүүлсэн үеийн үр дагавар юм.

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

## Шинжилгээний дүгнэлт

Анхны `letterGrade_returnsSomethingForAllRanges` тест String утга `null` биш байгааг л нягталж байсан. Жишээлбэл 95 онооны «A» хариуг хоосон String болгоход ч шалгалт давах боломжтой байсан; B1-ийн `assertEquals("A", ...)` үүнийг барьсан. Харин B1-д яг заагийн оролтууд байгаагүй тул `90`, `80`, `70`, `60`, `0`, `100`, `3.8/15`, `3.4/12`, `3.0` зэрэг заагийн мутантууд амьд үлдсэн. B2-ийн boundary тестүүдийг нэмж, анхны 46/46 мутантыг бүрэн илрүүлсэн.

`SwitchMutator` нь *equivalent биш*: F дүнтэй `[40]` массивын голч анхны кодод 0.0; default салаа A салбар болж хувирвал 4.0. `MathMutator`-ын `+=`→`-=` өөрчлөлтүүд мөн тооцооллын утгыг бодитоор өөрчилдөг. Тэтгэлгийн `&&` нөхцөлүүдийг хоёр тусдаа bytecode шалгалт гэж үзэж, GPA ба кредитийн заагийг хоёуланг нь туршсан.

**Тооцоолол:** анхны 63 мутант = 17 `KILLED` + 46 `SURVIVED`; B1 = 45 + 18; B2 = 63 + 0. Мутацийн эцсийн ангиллыг анхны `SURVIVED` статусыг нуун дарагдуулахгүйгээр, дараа үе шатанд устгагдсан эсэхээр нь үндэслэсэн.
