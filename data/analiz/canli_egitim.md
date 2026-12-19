# Canlı model eğitimi – 2026-12-19T03:51+03:00

Toplam örnek: 137522

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 83371 / 25011 |
| Olay oranı | 0.26 |
| Log kayıp: piyasa | 0.57034 |
| Log kayıp: eski model | 0.59646 |
| Log kayıp: piyasa + maç durumu (B) | 0.56824 |
| Log kayıp: tam model (C) | 0.56464 |
| Brier (piyasa / B / C) | 0.19094 / 0.19024 / 0.18909 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 879 adet, isabet 0.283, piyasa ort. 0.197 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8476, logit(piyasa) 1.1949, model-piyasa farkı 0.865, log toplam baskı -0.2926, log en yüksek baskı 0.0439, dakika -0.2644, skor eşit 0.1972, 1 gol fark 0.0469, kırmızı kart farkı -0.0391

## korner

| | Değer |
|---|---|
| Örneklem / test | 29907 / 8973 |
| Olay oranı | 0.21 |
| Log kayıp: piyasa | 0.78032 |
| Log kayıp: eski model | 0.48237 |
| Log kayıp: piyasa + maç durumu (B) | 0.50194 |
| Log kayıp: tam model (C) | 0.47072 |
| Brier (piyasa / B / C) | 0.24861 / 0.16383 / 0.15568 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1172 adet, isabet 0.247, piyasa ort. 0.277 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3332, logit(piyasa) 0.4739, model-piyasa farkı 0.6151, log toplam baskı 0.8078, log en yüksek baskı -0.0536, dakika 0.4384, skor eşit 0.1234, 1 gol fark 0.0169, kırmızı kart farkı 0.1766, log faul temposu -0.3409

## kart

| | Değer |
|---|---|
| Örneklem / test | 8543 / 2563 |
| Olay oranı | 0.346 |
| Log kayıp: piyasa | 0.65336 |
| Log kayıp: eski model | 0.62318 |
| Log kayıp: piyasa + maç durumu (B) | 0.61522 |
| Log kayıp: tam model (C) | 0.61448 |
| Brier (piyasa / B / C) | 0.2289 / 0.21287 / 0.21257 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 17 adet, isabet 0.176, piyasa ort. 0.254 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9593, logit(piyasa) 0.7105, model-piyasa farkı 0.1032, log toplam baskı 0.0004, log en yüksek baskı 0.0316, dakika 0.7168, skor eşit -0.0471, 1 gol fark -0.0244, kırmızı kart farkı -0.6825, log faul temposu 0.0626

