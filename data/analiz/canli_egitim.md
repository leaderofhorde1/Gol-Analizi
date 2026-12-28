# Canlı model eğitimi – 2026-12-28T08:55+03:00

Toplam örnek: 157536

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 96229 / 28869 |
| Olay oranı | 0.255 |
| Log kayıp: piyasa | 0.56338 |
| Log kayıp: eski model | 0.58837 |
| Log kayıp: piyasa + maç durumu (B) | 0.56107 |
| Log kayıp: tam model (C) | 0.55789 |
| Brier (piyasa / B / C) | 0.18817 / 0.1873 / 0.18625 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 983 adet, isabet 0.289, piyasa ort. 0.206 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8837, logit(piyasa) 1.2244, model-piyasa farkı 0.8568, log toplam baskı -0.2469, log en yüksek baskı 0.0013, dakika -0.2932, skor eşit 0.187, 1 gol fark 0.0492, kırmızı kart farkı -0.0902

## korner

| | Değer |
|---|---|
| Örneklem / test | 34985 / 10496 |
| Olay oranı | 0.22 |
| Log kayıp: piyasa | 0.76878 |
| Log kayıp: eski model | 0.50118 |
| Log kayıp: piyasa + maç durumu (B) | 0.51608 |
| Log kayıp: tam model (C) | 0.48827 |
| Brier (piyasa / B / C) | 0.24673 / 0.16959 / 0.16246 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1341 adet, isabet 0.254, piyasa ort. 0.288 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2699, logit(piyasa) 0.4933, model-piyasa farkı 0.6293, log toplam baskı 0.7917, log en yüksek baskı -0.0483, dakika 0.403, skor eşit 0.1338, 1 gol fark 0.0271, kırmızı kart farkı 0.1886, log faul temposu -0.3462

## kart

| | Değer |
|---|---|
| Örneklem / test | 10047 / 3010 |
| Olay oranı | 0.356 |
| Log kayıp: piyasa | 0.66991 |
| Log kayıp: eski model | 0.63229 |
| Log kayıp: piyasa + maç durumu (B) | 0.62264 |
| Log kayıp: tam model (C) | 0.62097 |
| Brier (piyasa / B / C) | 0.23514 / 0.21636 / 0.21569 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 6 adet, isabet 0.167, piyasa ort. 0.247 |
| Kullanımda | evet |

Ağırlıklar: sabit -1.0472, logit(piyasa) 0.6556, model-piyasa farkı 0.1117, log toplam baskı 0.0069, log en yüksek baskı 0.0118, dakika 0.8088, skor eşit -0.0063, 1 gol fark 0.0264, kırmızı kart farkı -0.6789, log faul temposu 0.1003

