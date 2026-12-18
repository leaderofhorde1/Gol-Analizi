# Canlı model eğitimi – 2026-12-18T03:52+03:00

Toplam örnek: 134709

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 81255 / 24377 |
| Olay oranı | 0.261 |
| Log kayıp: piyasa | 0.57023 |
| Log kayıp: eski model | 0.597 |
| Log kayıp: piyasa + maç durumu (B) | 0.56865 |
| Log kayıp: tam model (C) | 0.56505 |
| Brier (piyasa / B / C) | 0.19093 / 0.19047 / 0.18931 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 823 adet, isabet 0.279, piyasa ort. 0.193 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8346, logit(piyasa) 1.194, model-piyasa farkı 0.8572, log toplam baskı -0.322, log en yüksek baskı 0.0789, dakika -0.2539, skor eşit 0.196, 1 gol fark 0.0421, kırmızı kart farkı -0.0406

## korner

| | Değer |
|---|---|
| Örneklem / test | 28987 / 8697 |
| Olay oranı | 0.214 |
| Log kayıp: piyasa | 0.77438 |
| Log kayıp: eski model | 0.48787 |
| Log kayıp: piyasa + maç durumu (B) | 0.50796 |
| Log kayıp: tam model (C) | 0.47645 |
| Brier (piyasa / B / C) | 0.24765 / 0.16637 / 0.15815 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1154 adet, isabet 0.254, piyasa ort. 0.276 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3508, logit(piyasa) 0.4817, model-piyasa farkı 0.6223, log toplam baskı 0.8241, log en yüksek baskı -0.0607, dakika 0.4642, skor eşit 0.1368, 1 gol fark 0.0319, kırmızı kart farkı 0.1605, log faul temposu -0.355

## kart

| | Değer |
|---|---|
| Örneklem / test | 8449 / 2535 |
| Olay oranı | 0.345 |
| Log kayıp: piyasa | 0.6535 |
| Log kayıp: eski model | 0.62099 |
| Log kayıp: piyasa + maç durumu (B) | 0.61442 |
| Log kayıp: tam model (C) | 0.61352 |
| Brier (piyasa / B / C) | 0.22893 / 0.21244 / 0.21207 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 16 adet, isabet 0.188, piyasa ort. 0.261 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9618, logit(piyasa) 0.6994, model-piyasa farkı 0.1018, log toplam baskı -0.0004, log en yüksek baskı 0.0315, dakika 0.7255, skor eşit -0.0543, 1 gol fark -0.0281, kırmızı kart farkı -0.6744, log faul temposu 0.0652

