# Canlı model eğitimi – 2026-11-29T04:02+03:00

Toplam örnek: 51147

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 27846 / 8354 |
| Olay oranı | 0.26 |
| Log kayıp: piyasa | 0.57412 |
| Log kayıp: eski model | 0.59938 |
| Log kayıp: piyasa + maç durumu (B) | 0.57133 |
| Log kayıp: tam model (C) | 0.56691 |
| Brier (piyasa / B / C) | 0.19281 / 0.19157 / 0.19012 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 103 adet, isabet 0.291, piyasa ort. 0.18 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8895, logit(piyasa) 1.2943, model-piyasa farkı 0.8718, log toplam baskı -0.358, log en yüksek baskı 0.1019, dakika -0.288, skor eşit 0.2947, 1 gol fark 0.0797, kırmızı kart farkı -0.0126

## korner

| | Değer |
|---|---|
| Örneklem / test | 6065 / 1820 |
| Olay oranı | 0.236 |
| Log kayıp: piyasa | 0.8363 |
| Log kayıp: eski model | 0.50783 |
| Log kayıp: piyasa + maç durumu (B) | 0.54169 |
| Log kayıp: tam model (C) | 0.5036 |
| Brier (piyasa / B / C) | 0.27082 / 0.18042 / 0.16869 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 234 adet, isabet 0.278, piyasa ort. 0.243 |
| Kullanımda | evet |

Ağırlıklar: sabit -1.0459, logit(piyasa) 0.5617, model-piyasa farkı 0.594, log toplam baskı 0.9276, log en yüksek baskı -0.1199, dakika 0.0621, skor eşit 0.0438, 1 gol fark -0.1279, kırmızı kart farkı 0.1915, log faul temposu -0.375

## kart

| | Değer |
|---|---|
| Örneklem / test | 2947 / 885 |
| Olay oranı | 0.346 |
| Log kayıp: piyasa | 0.68281 |
| Log kayıp: eski model | 0.65967 |
| Log kayıp: piyasa + maç durumu (B) | 0.6378 |
| Log kayıp: tam model (C) | 0.63843 |
| Brier (piyasa / B / C) | 0.24337 / 0.22282 / 0.22305 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 10 adet, isabet 0.1, piyasa ort. 0.293 |
| Kullanımda | hayır |

Ağırlıklar: sabit -1.024, logit(piyasa) 0.6087, model-piyasa farkı -0.0551, log toplam baskı 0.0833, log en yüksek baskı -0.1021, dakika 0.9029, skor eşit -0.1904, 1 gol fark -0.3129, kırmızı kart farkı -0.7818, log faul temposu 0.2006

