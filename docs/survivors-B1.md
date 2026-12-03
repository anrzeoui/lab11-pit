# B1 — Assertion-уудыг хүчтэй болгосны дараах амьд мутантууд

`results/pit-B1.txt` ба `results/pit-B1-mutations.xml`-д 63 мутантаас **45 KILLED**, **18 SURVIVED** үлдсэн (PIT-ийн тайлагнасан score **71%**). B1 нь зөвхөн `assertEquals`-ээр анхны 6 тестийг хүчтэй болгосон; **шинэ boundary тест оруулаагүй**. Доорх 18 мутант B2 дээр `KILLED` болсон тул эцсийн ангилал нь **тест дутуу**.

| A хүснэгтийн № | Мөр / мутаци | Хил зааг эсвэл салбараар ялгах оролт | Зөв ба мутантын ялгаа | B2 дээр устгасан тест |
|---:|---|---|---|---|
| 1 | `20`; Boundary (`6/0`) | `letterGrade(0)` | `"F"` → `IllegalArgumentException`; `score < 0`-ийг `score <= 0` болговол зөвшөөрөгдөх 0 оноог буруу хасна. | `grade_exactThresholds` |
| 2 | `20`; Boundary (`10/1`) | `letterGrade(100)` | `"A"` → `IllegalArgumentException`; `score > 100`-г `score >= 100` болгосноор зөвшөөрөгдөх 100 оноог буруу хасна. | `grade_exactThresholds` |
| 3 | `23`; Boundary (`26/4`) | `letterGrade(90)` | `"A"` → `"B"`; `>= 90`-ийг `> 90` болгосноор A ангиллын яг доод зааг B болно. | `grade_exactThresholds` |
| 7 | `24`; Boundary (`35/6`) | `letterGrade(80)` | `"B"` → `"C"`; B ангиллын `>= 80`-ийг `> 80` болговол яг 80 оноо C болно. | `grade_exactThresholds` |
| 11 | `25`; Boundary (`44/8`) | `letterGrade(70)` | `"C"` → `"D"`; C ангиллын 70-ын зааг `>=`-ээс `>` болж өөрчлөгдөхөд D болно. | `grade_exactThresholds` |
| 15 | `26`; Boundary (`53/10`) | `letterGrade(60)` | `"D"` → `"F"`; D ангиллын 60-ын заагийг хатуу `>` болгосноор 60 оноо F болно. | `grade_exactThresholds` |
| 24 | `48`; Boundary (`6/0`) | `scholarship(0,0,false)` | `0` → `IllegalArgumentException`; `gpa < 0` → `gpa <= 0` болвол хүчинтэй 0.0 GPA-г хүчингүй болгоно. | `scholarship_inputMinMaxAreValid` |
| 25 | `48`; Boundary (`12/2`) | `scholarship(4.0,100,false)` | `100` → `IllegalArgumentException`; `gpa > 4` → `gpa >= 4` болвол хүчинтэй 4.0 GPA-г хасна. | `scholarship_inputMinMaxAreValid` |
| 29 | `52`; Boundary (`34/7`) | `scholarship(3.8,15,false)` | `100` → `70`; Дээд шатны `gpa >= 3.8` нь `> 3.8` болсноор яг 3.8 GPA-г 100%-аас хасна. | `scholarship_topBoundaryExact38And15` |
| 30 | `52`; Boundary (`37/8`) | `scholarship(4.0,15,false)` | `100` → `70`; Дээд шатны `credits >= 15` нь `> 15` болсноор яг 15 кредитийг хасна. | `scholarship_topBoundaryExact38And15` |
| 36 | `53`; Boundary (`46/10`) | `scholarship(3.4,12,false)` | `70` → `50`; Дунд шатны GPA-ийн `>= 3.4` нь `> 3.4` болж яг зааг утгыг хасна. | `scholarship_middleBoundaryExact34And12` |
| 37 | `53`; Boundary (`49/11`) | `scholarship(3.8,12,false)` | `70` → `50`; Дунд шатны `credits >= 12` нь `> 12` болж яг 12 кредиттэй хүн 50 авна. | `scholarship_middleBoundaryExact34And12` |
| 43 | `54`; Boundary (`58/13`) | `scholarship(3.0,0,false)` | `50` → `0`; Доод шатны `gpa >= 3.0` нь `> 3.0` болсноор яг 3.0 GPA-г тэтгэлэггүй болгоно. | `scholarship_lowBoundaryExact3AndJustBelow` |
| 26 | `48`; Condition=true (`6/0`) | `scholarship(-1.0,20,true)` | `IllegalArgumentException` → `0` буюу exception алга; Сөрөг GPA-г хасах хамгаалалтын нөхцөл алдагдвал `hasViolation=true` салбар 0 буцааж буруу оролтыг зөвшөөрнө. | `scholarship_invalidStillThrowsBeforeViolationCheck` |
| 33 | `52`; Condition=true (`34/7`) | `scholarship(3.7999,15,false)` | `70` → `100`; Дээд шатны GPA нөхцөлийг хүчингүй үнэн болгосноор 3.8-аас доош GPA 100 авч болно. | `scholarship_topBoundaryJustBelowGpaOrCredits` |
| 34 | `52`; Condition=true (`37/8`) | `scholarship(3.8,12,false)` | `70` → `100`; 15-аас цөөн кредиттэй хүнийг дээд шатанд буруу оруулна. | `scholarship_middleBoundaryExact34And12` |
| 40 | `53`; Condition=true (`46/10`) | `scholarship(3.3999,12,false)` | `50` → `70`; 3.4-өөс бага GPA-тай хүн GPA нөхцөлийг буруу давж 70 авна. | `scholarship_middleBoundaryJustBelowGpaOrCredits` |
| 41 | `53`; Condition=true (`49/11`) | `scholarship(4.0,0,false)` | `50` → `70`; 0 кредиттэй хүнийг 12 кредитийн шаардлага хангасан мэт үзнэ. | `scholarship_inputMinMaxAreValid` |

## Яагаад B1 дээр үлдсэн бэ?

B1-д `letterGrade(95,85,75,65,30)` гэх мэт завсрын оролтуудын буцах утгыг зөв шалгасан боловч яг 90/80/70/60 болон хүчинтэй 0/100 заагийг оруулаагүй. Тэтгэлгийн GPA/кредитийн 3.8/15, 3.4/12, 3.0, 0/4 зэрэг зааг мөн тусдаа шалгагдаагүй. Үүнээс гадна зарим `&&`-ийн нэг талын нөхцөлийг хуурамчаар үнэн болгож буй мутант зөвхөн нөгөө талаа хангаад өөрөө хангуулахгүй оролт дээр илэрдэг. B2-ийн 15 JUnit тест эдгээр зааг ба нийлмэл нөхцөлийн оролтыг нэмж шалгаснаар үлдсэн 18 мутантыг устгасан.
