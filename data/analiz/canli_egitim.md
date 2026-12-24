# Canlı model eğitimi – 2026-12-24T08:49+03:00

Toplam örnek: 150057

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 91291 / 27388 |
| Olay oranı | 0.259 |
| Log kayıp: piyasa | 0.5683 |
| Log kayıp: eski model | 0.59487 |
| Log kayıp: piyasa + maç durumu (B) | 0.56611 |
| Log kayıp: tam model (C) | 0.56302 |
| Brier (piyasa / B / C) | 0.19026 / 0.18948 / 0.18849 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1001 adet, isabet 0.29, piyasa ort. 0.206 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8681, logit(piyasa) 1.2139, model-piyasa farkı 0.8579, log toplam baskı -0.2571, log en yüksek baskı 0.0115, dakika -0.2761, skor eşit 0.1911, 1 gol fark 0.0484, kırmızı kart farkı -0.0742

## korner

| | Değer |
|---|---|
| Örneklem / test | 32964 / 9889 |
| Olay oranı | 0.224 |
| Log kayıp: piyasa | 0.77499 |
| Log kayıp: eski model | 0.50704 |
| Log kayıp: piyasa + maç durumu (B) | 0.52314 |
| Log kayıp: tam model (C) | 0.49554 |
| Brier (piyasa / B / C) | 0.2485 / 0.17257 / 0.1653 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1316 adet, isabet 0.255, piyasa ort. 0.284 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3011, logit(piyasa) 0.4915, model-piyasa farkı 0.6349, log toplam baskı 0.8229, log en yüksek baskı -0.077, dakika 0.4604, skor eşit 0.1385, 1 gol fark 0.0263, kırmızı kart farkı 0.1761, log faul temposu -0.3576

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

