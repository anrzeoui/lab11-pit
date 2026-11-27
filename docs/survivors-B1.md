# PIT-ийн pit-B1-mutations үр дүн — мутантын мөр бүрийн аудит

**PIT нийт:** 63; **PIT Killed:** 45; **SURVIVED (XML):** 18; **NO_COVERAGE:** 0; **PIT score:** 71.00%.

Доорх ангилал/арга хэмжээ нь **автоматаар гарсан урьдчилсан санал**. Equivalent гэж ангилахын өмнө өөр оролт дээр програмын зан төлөв ижил гэдгийг нотолно. Эцсийн тайлангийн тайлбарыг суралцагч бодит PIT тайлантай тулгаж засварлах ёстой.

| № | Кодын мөр | Мутацийн төрөл | PIT тайлбар | Төлөв | Ангиллын санал | Үндэслэл ба арга хэмжээ |
|---:|---:|---|---|---|---|---|
| 1 | 20 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 2 | 20 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 3 | 23 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 4 | 24 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 5 | 25 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 6 | 26 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 7 | 48 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 8 | 48 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 9 | 48 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 10 | 52 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 11 | 52 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 12 | 52 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 13 | 52 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 14 | 53 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 15 | 53 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |
| 16 | 53 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 17 | 53 | RemoveConditionalMutator_ORDER_IF | removed conditional - replaced comparison check with true | SURVIVED | Тест дутуу (урьдчилсан) | Нөхцөлийн True/False болон хил заагийн зан төлөв ялгаатай эсэхийг шалгана |
| 18 | 54 | ConditionalsBoundaryMutator | changed conditional boundary | SURVIVED | Тест дутуу (урьдчилсан) | Яг зааг утга болон түүний хоёр талын утгаар шалгаж, ялгааг нотолно |

### Төлөв тус бүрийн тоо

| PIT status | Тоо |
|---|---:|
| `KILLED` | 45 |
| `SURVIVED` | 18 |

### Үндэслэлийн анхааруулга

- `SURVIVED` нь тест өөрчлөлтийг илрүүлээгүйг л хэлнэ; equivalence-ийн баталгаа биш.
- `NO_COVERAGE` нь тухайн өөрчлөгдсөн байршил тестээр гүйцэтгэгдээгүйг илтгэнэ.
- Зөвхөн `KILLED` статусыг mutation score-ийн хүртвэрт тооцсон.
- Нэг мөрд нэгээс олон өөр оператор байвал тэдгээрийг тус тусад нь хүснэгтэлсэн.
