# Canlı model eğitimi – 2026-12-30T08:57+03:00

Toplam örnek: 160613

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 98073 / 29422 |
| Olay oranı | 0.254 |
| Log kayıp: piyasa | 0.56227 |
| Log kayıp: eski model | 0.58687 |
| Log kayıp: piyasa + maç durumu (B) | 0.56003 |
| Log kayıp: tam model (C) | 0.55693 |
| Brier (piyasa / B / C) | 0.18766 / 0.18683 / 0.1858 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 963 adet, isabet 0.294, piyasa ort. 0.205 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8719, logit(piyasa) 1.2215, model-piyasa farkı 0.8569, log toplam baskı -0.241, log en yüksek baskı -0.0056, dakika -0.2821, skor eşit 0.1902, 1 gol fark 0.0557, kırmızı kart farkı -0.091

## korner

| | Değer |
|---|---|
| Örneklem / test | 36059 / 10818 |
| Olay oranı | 0.223 |
| Log kayıp: piyasa | 0.77235 |
| Log kayıp: eski model | 0.50676 |
| Log kayıp: piyasa + maç durumu (B) | 0.52026 |
| Log kayıp: tam model (C) | 0.493 |
| Brier (piyasa / B / C) | 0.24766 / 0.17136 / 0.16432 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1421 adet, isabet 0.256, piyasa ort. 0.289 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2843, logit(piyasa) 0.4907, model-piyasa farkı 0.6308, log toplam baskı 0.7692, log en yüksek baskı -0.0473, dakika 0.4379, skor eşit 0.1368, 1 gol fark 0.0355, kırmızı kart farkı 0.1804, log faul temposu -0.3481

## kart

| | Değer |
|---|---|
| Örneklem / test | 10315 / 3095 |
| Olay oranı | 0.365 |
| Log kayıp: piyasa | 0.67914 |
| Log kayıp: eski model | 0.64655 |
| Log kayıp: piyasa + maç durumu (B) | 0.63232 |
| Log kayıp: tam model (C) | 0.63077 |
| Brier (piyasa / B / C) | 0.23911 / 0.22084 / 0.22022 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 8 adet, isabet 0.125, piyasa ort. 0.251 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9966, logit(piyasa) 0.647, model-piyasa farkı 0.1021, log toplam baskı 0.004, log en yüksek baskı -0.0028, dakika 0.8056, skor eşit -0.0079, 1 gol fark 0.0192, kırmızı kart farkı -0.7368, log faul temposu 0.0942

