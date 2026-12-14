# Canlı model eğitimi – 2026-12-14T04:33+03:00

Toplam örnek: 127582

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 76194 / 22859 |
| Olay oranı | 0.258 |
| Log kayıp: piyasa | 0.5674 |
| Log kayıp: eski model | 0.59395 |
| Log kayıp: piyasa + maç durumu (B) | 0.5655 |
| Log kayıp: tam model (C) | 0.56246 |
| Brier (piyasa / B / C) | 0.18966 / 0.1891 / 0.18814 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 782 adet, isabet 0.263, piyasa ort. 0.18 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8592, logit(piyasa) 1.2029, model-piyasa farkı 0.8577, log toplam baskı -0.3315, log en yüksek baskı 0.0862, dakika -0.268, skor eşit 0.191, 1 gol fark 0.0363, kırmızı kart farkı -0.0544

## korner

| | Değer |
|---|---|
| Örneklem / test | 26787 / 8037 |
| Olay oranı | 0.218 |
| Log kayıp: piyasa | 0.7845 |
| Log kayıp: eski model | 0.49033 |
| Log kayıp: piyasa + maç durumu (B) | 0.50806 |
| Log kayıp: tam model (C) | 0.47948 |
| Brier (piyasa / B / C) | 0.25217 / 0.16703 / 0.16009 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1122 adet, isabet 0.25, piyasa ort. 0.278 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3214, logit(piyasa) 0.4879, model-piyasa farkı 0.6214, log toplam baskı 0.8676, log en yüksek baskı -0.0918, dakika 0.3987, skor eşit 0.126, 1 gol fark 0.0349, kırmızı kart farkı 0.1425, log faul temposu -0.3703

## kart

| | Değer |
|---|---|
| Örneklem / test | 8142 / 2443 |
| Olay oranı | 0.353 |
| Log kayıp: piyasa | 0.65542 |
| Log kayıp: eski model | 0.62266 |
| Log kayıp: piyasa + maç durumu (B) | 0.61823 |
| Log kayıp: tam model (C) | 0.61722 |
| Brier (piyasa / B / C) | 0.22976 / 0.21432 / 0.21391 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 10 adet, isabet 0.1, piyasa ort. 0.24 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9095, logit(piyasa) 0.6871, model-piyasa farkı 0.1141, log toplam baskı -0.0118, log en yüksek baskı 0.0413, dakika 0.7117, skor eşit -0.08, 1 gol fark -0.0556, kırmızı kart farkı -0.6307, log faul temposu 0.0589

