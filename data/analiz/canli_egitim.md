# Canlı model eğitimi – 2026-12-17T03:53+03:00

Toplam örnek: 133154

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 80074 / 24023 |
| Olay oranı | 0.259 |
| Log kayıp: piyasa | 0.5685 |
| Log kayıp: eski model | 0.59475 |
| Log kayıp: piyasa + maç durumu (B) | 0.56698 |
| Log kayıp: tam model (C) | 0.56348 |
| Brier (piyasa / B / C) | 0.19017 / 0.18974 / 0.18862 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 818 adet, isabet 0.278, piyasa ort. 0.19 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.838, logit(piyasa) 1.1945, model-piyasa farkı 0.8593, log toplam baskı -0.3239, log en yüksek baskı 0.08, dakika -0.2536, skor eşit 0.196, 1 gol fark 0.0388, kırmızı kart farkı -0.0441

## korner

| | Değer |
|---|---|
| Örneklem / test | 28407 / 8523 |
| Olay oranı | 0.212 |
| Log kayıp: piyasa | 0.77827 |
| Log kayıp: eski model | 0.48273 |
| Log kayıp: piyasa + maç durumu (B) | 0.50456 |
| Log kayıp: tam model (C) | 0.47227 |
| Brier (piyasa / B / C) | 0.24874 / 0.16503 / 0.15658 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1135 adet, isabet 0.255, piyasa ort. 0.275 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3512, logit(piyasa) 0.4762, model-piyasa farkı 0.6152, log toplam baskı 0.8272, log en yüksek baskı -0.0708, dakika 0.4491, skor eşit 0.1346, 1 gol fark 0.0318, kırmızı kart farkı 0.1582, log faul temposu -0.3451

## kart

| | Değer |
|---|---|
| Örneklem / test | 8417 / 2526 |
| Olay oranı | 0.346 |
| Log kayıp: piyasa | 0.65427 |
| Log kayıp: eski model | 0.62184 |
| Log kayıp: piyasa + maç durumu (B) | 0.61506 |
| Log kayıp: tam model (C) | 0.61424 |
| Brier (piyasa / B / C) | 0.22928 / 0.21277 / 0.21244 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 15 adet, isabet 0.2, piyasa ort. 0.263 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9323, logit(piyasa) 0.6942, model-piyasa farkı 0.1088, log toplam baskı 0.0009, log en yüksek baskı 0.0273, dakika 0.7189, skor eşit -0.0567, 1 gol fark -0.0318, kırmızı kart farkı -0.666, log faul temposu 0.0556

