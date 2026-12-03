# B2 — Эцсийн PIT mutation шинжилгээ

`results/pit-B2.txt`, `results/pit-B2-mutations.xml`, `results/pit-B2-summary.json`-оор баталгаажсан үр дүн:

| PIT төлөв | Тоо |
|---|---:|
| `KILLED` | **63** |
| `SURVIVED` | **0** |
| `NO_COVERAGE` | **0** |
| Нийт | **63** |
| Mutation Coverage / Test Strength | **100% / 100%** |

Эцсийн PIT тайланд `Generated 63 mutations Killed 63 (100%)` гэж гарсан. B2 дээрх 15 заагийн тест анхны 46 амьд мутант, B1-ийн дараа үлдсэн 18 мутант бүгдийг устгасан. Иймд **B2 шатанд equivalent эсвэл тайлбаргүй амьд мутант үлдээгүй**. Эхний шатанд амьд байсан мутаци тус бүрийн бодит оролт, ялгаа, холбогдох тестийг [`part-A-classification.md`](part-A-classification.md)-д, зөвхөн B1-ийн дараа амьд байсан 18 мутантыг [`survivors-B1.md`](survivors-B1.md)-д тусгасан.

Тестийн баталгаа: `results/mvn-verify-final.txt` — **21 тест, 0 failure, BUILD SUCCESS**; `results/jacoco-final.csv` — **Line 25/25, Branch 41/41**.
