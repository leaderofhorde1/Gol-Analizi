# Canlı model eğitimi – 2026-12-04T05:13+03:00

Toplam örnek: 72423

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 41555 / 12467 |
| Olay oranı | 0.263 |
| Log kayıp: piyasa | 0.57262 |
| Log kayıp: eski model | 0.60683 |
| Log kayıp: piyasa + maç durumu (B) | 0.57121 |
| Log kayıp: tam model (C) | 0.56906 |
| Brier (piyasa / B / C) | 0.19187 / 0.19152 / 0.19097 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 236 adet, isabet 0.339, piyasa ort. 0.235 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.903, logit(piyasa) 1.2635, model-piyasa farkı 0.8474, log toplam baskı -0.3582, log en yüksek baskı 0.0977, dakika -0.2714, skor eşit 0.2317, 1 gol fark 0.0393, kırmızı kart farkı -0.0237

## korner

| | Değer |
|---|---|
| Örneklem / test | 12234 / 3671 |
| Olay oranı | 0.19 |
| Log kayıp: piyasa | 0.80475 |
| Log kayıp: eski model | 0.44886 |
| Log kayıp: piyasa + maç durumu (B) | 0.47115 |
| Log kayıp: tam model (C) | 0.43572 |
| Brier (piyasa / B / C) | 0.25438 / 0.15055 / 0.14198 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 451 adet, isabet 0.235, piyasa ort. 0.277 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.1857, logit(piyasa) 0.5107, model-piyasa farkı 0.6079, log toplam baskı 0.9887, log en yüksek baskı -0.2234, dakika 0.2986, skor eşit 0.0932, 1 gol fark -0.0663, kırmızı kart farkı 0.2275, log faul temposu -0.3713

## kart

| | Değer |
|---|---|
| Örneklem / test | 4312 / 1294 |
| Olay oranı | 0.356 |
| Log kayıp: piyasa | 0.67828 |
| Log kayıp: eski model | 0.66148 |
| Log kayıp: piyasa + maç durumu (B) | 0.63548 |
| Log kayıp: tam model (C) | 0.635 |
| Brier (piyasa / B / C) | 0.24096 / 0.22256 / 0.22232 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 7 adet, isabet 0.286, piyasa ort. 0.228 |
| Kullanımda | evet |

Ağırlıklar: sabit -1.145, logit(piyasa) 0.5169, model-piyasa farkı -0.1331, log toplam baskı 0.1223, log en yüksek baskı -0.1224, dakika 0.8002, skor eşit -0.1936, 1 gol fark -0.1483, kırmızı kart farkı -0.7773, log faul temposu 0.1918

