# Canlı model eğitimi – 2026-12-27T08:27+03:00

Toplam örnek: 155957

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 95005 / 28502 |
| Olay oranı | 0.256 |
| Log kayıp: piyasa | 0.56485 |
| Log kayıp: eski model | 0.59076 |
| Log kayıp: piyasa + maç durumu (B) | 0.56266 |
| Log kayıp: tam model (C) | 0.55958 |
| Brier (piyasa / B / C) | 0.18882 / 0.18801 / 0.18699 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1026 adet, isabet 0.284, piyasa ort. 0.204 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8706, logit(piyasa) 1.2173, model-piyasa farkı 0.8544, log toplam baskı -0.2508, log en yüksek baskı 0.0064, dakika -0.2848, skor eşit 0.1886, 1 gol fark 0.0518, kırmızı kart farkı -0.0894

## korner

| | Değer |
|---|---|
| Örneklem / test | 34353 / 10306 |
| Olay oranı | 0.221 |
| Log kayıp: piyasa | 0.7776 |
| Log kayıp: eski model | 0.49981 |
| Log kayıp: piyasa + maç durumu (B) | 0.51751 |
| Log kayıp: tam model (C) | 0.4879 |
| Brier (piyasa / B / C) | 0.24912 / 0.17026 / 0.16248 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1351 adet, isabet 0.259, piyasa ort. 0.283 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2814, logit(piyasa) 0.4893, model-piyasa farkı 0.6316, log toplam baskı 0.7798, log en yüksek baskı -0.0414, dakika 0.4304, skor eşit 0.1387, 1 gol fark 0.0313, kırmızı kart farkı 0.1792, log faul temposu -0.3611

## kart

| | Değer |
|---|---|
| Örneklem / test | 9828 / 2944 |
| Olay oranı | 0.359 |
| Log kayıp: piyasa | 0.67069 |
| Log kayıp: eski model | 0.63069 |
| Log kayıp: piyasa + maç durumu (B) | 0.6234 |
| Log kayıp: tam model (C) | 0.62172 |
| Brier (piyasa / B / C) | 0.23527 / 0.21677 / 0.21608 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 4 adet, isabet 0.0, piyasa ort. 0.225 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9912, logit(piyasa) 0.6651, model-piyasa farkı 0.132, log toplam baskı 0.0031, log en yüksek baskı 0.0133, dakika 0.7737, skor eşit -0.0144, 1 gol fark 0.0316, kırmızı kart farkı -0.6653, log faul temposu 0.0846

