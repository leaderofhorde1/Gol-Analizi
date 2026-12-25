# Canlı model eğitimi – 2026-12-25T08:40+03:00

Toplam örnek: 150954

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 91911 / 27574 |
| Olay oranı | 0.258 |
| Log kayıp: piyasa | 0.56712 |
| Log kayıp: eski model | 0.59338 |
| Log kayıp: piyasa + maç durumu (B) | 0.56484 |
| Log kayıp: tam model (C) | 0.56167 |
| Brier (piyasa / B / C) | 0.18972 / 0.1889 / 0.18787 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 990 adet, isabet 0.284, piyasa ort. 0.205 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8655, logit(piyasa) 1.2107, model-piyasa farkı 0.8579, log toplam baskı -0.2572, log en yüksek baskı 0.0119, dakika -0.275, skor eşit 0.1899, 1 gol fark 0.0463, kırmızı kart farkı -0.0733

## korner

| | Değer |
|---|---|
| Örneklem / test | 33184 / 9956 |
| Olay oranı | 0.223 |
| Log kayıp: piyasa | 0.77656 |
| Log kayıp: eski model | 0.50349 |
| Log kayıp: piyasa + maç durumu (B) | 0.52044 |
| Log kayıp: tam model (C) | 0.49205 |
| Brier (piyasa / B / C) | 0.24903 / 0.17146 / 0.16398 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1306 adet, isabet 0.259, piyasa ort. 0.283 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3025, logit(piyasa) 0.4873, model-piyasa farkı 0.6323, log toplam baskı 0.8263, log en yüksek baskı -0.0822, dakika 0.4575, skor eşit 0.1333, 1 gol fark 0.0187, kırmızı kart farkı 0.169, log faul temposu -0.3567

## kart

| | Değer |
|---|---|
| Örneklem / test | 9412 / 2824 |
| Olay oranı | 0.358 |
| Log kayıp: piyasa | 0.67166 |
| Log kayıp: eski model | 0.63394 |
| Log kayıp: piyasa + maç durumu (B) | 0.62372 |
| Log kayıp: tam model (C) | 0.62225 |
| Brier (piyasa / B / C) | 0.23551 / 0.21686 / 0.21626 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 8 adet, isabet 0.125, piyasa ort. 0.25 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9947, logit(piyasa) 0.6533, model-piyasa farkı 0.1167, log toplam baskı 0.017, log en yüksek baskı 0.0007, dakika 0.7513, skor eşit -0.0122, 1 gol fark 0.0458, kırmızı kart farkı -0.6603, log faul temposu 0.0802

