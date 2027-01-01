# Canlı model eğitimi – 2027-01-01T09:28+03:00

Toplam örnek: 162536

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 99611 / 29884 |
| Olay oranı | 0.254 |
| Log kayıp: piyasa | 0.56206 |
| Log kayıp: eski model | 0.58704 |
| Log kayıp: piyasa + maç durumu (B) | 0.56004 |
| Log kayıp: tam model (C) | 0.55687 |
| Brier (piyasa / B / C) | 0.1876 / 0.18686 / 0.1858 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 951 adet, isabet 0.292, piyasa ort. 0.204 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8772, logit(piyasa) 1.2235, model-piyasa farkı 0.8607, log toplam baskı -0.235, log en yüksek baskı -0.0131, dakika -0.2816, skor eşit 0.1893, 1 gol fark 0.0574, kırmızı kart farkı -0.0905

## korner

| | Değer |
|---|---|
| Örneklem / test | 36724 / 11018 |
| Olay oranı | 0.223 |
| Log kayıp: piyasa | 0.77395 |
| Log kayıp: eski model | 0.50484 |
| Log kayıp: piyasa + maç durumu (B) | 0.5197 |
| Log kayıp: tam model (C) | 0.49099 |
| Brier (piyasa / B / C) | 0.24814 / 0.17113 / 0.16371 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1407 adet, isabet 0.257, piyasa ort. 0.289 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2899, logit(piyasa) 0.4888, model-piyasa farkı 0.6277, log toplam baskı 0.7443, log en yüksek baskı -0.0264, dakika 0.4425, skor eşit 0.1305, 1 gol fark 0.031, kırmızı kart farkı 0.1718, log faul temposu -0.3437

## kart

| | Değer |
|---|---|
| Örneklem / test | 10609 / 3183 |
| Olay oranı | 0.364 |
| Log kayıp: piyasa | 0.67734 |
| Log kayıp: eski model | 0.64644 |
| Log kayıp: piyasa + maç durumu (B) | 0.63218 |
| Log kayıp: tam model (C) | 0.63089 |
| Brier (piyasa / B / C) | 0.23818 / 0.22077 / 0.22026 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 10 adet, isabet 0.1, piyasa ort. 0.253 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9496, logit(piyasa) 0.6418, model-piyasa farkı 0.1144, log toplam baskı 0.0487, log en yüksek baskı -0.0525, dakika 0.7938, skor eşit -0.0164, 1 gol fark 0.0139, kırmızı kart farkı -0.6683, log faul temposu 0.0699

