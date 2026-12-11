# Canlı model eğitimi – 2026-12-11T04:31+03:00

Toplam örnek: 104582

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 62053 / 18616 |
| Olay oranı | 0.256 |
| Log kayıp: piyasa | 0.5679 |
| Log kayıp: eski model | 0.5906 |
| Log kayıp: piyasa + maç durumu (B) | 0.56505 |
| Log kayıp: tam model (C) | 0.5624 |
| Brier (piyasa / B / C) | 0.18951 / 0.18858 / 0.18787 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 446 adet, isabet 0.289, piyasa ort. 0.199 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8582, logit(piyasa) 1.2002, model-piyasa farkı 0.8501, log toplam baskı -0.3171, log en yüksek baskı 0.0726, dakika -0.2914, skor eşit 0.1972, 1 gol fark 0.0331, kırmızı kart farkı -0.0557

## korner

| | Değer |
|---|---|
| Örneklem / test | 21287 / 6387 |
| Olay oranı | 0.224 |
| Log kayıp: piyasa | 0.7763 |
| Log kayıp: eski model | 0.49601 |
| Log kayıp: piyasa + maç durumu (B) | 0.51344 |
| Log kayıp: tam model (C) | 0.48165 |
| Brier (piyasa / B / C) | 0.25042 / 0.16916 / 0.16091 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 929 adet, isabet 0.271, piyasa ort. 0.277 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3876, logit(piyasa) 0.4898, model-piyasa farkı 0.6008, log toplam baskı 0.8873, log en yüksek baskı -0.1101, dakika 0.4054, skor eşit 0.1382, 1 gol fark 0.0308, kırmızı kart farkı 0.1177, log faul temposu -0.3472

## kart

| | Değer |
|---|---|
| Örneklem / test | 6809 / 2043 |
| Olay oranı | 0.348 |
| Log kayıp: piyasa | 0.66432 |
| Log kayıp: eski model | 0.63499 |
| Log kayıp: piyasa + maç durumu (B) | 0.62475 |
| Log kayıp: tam model (C) | 0.62551 |
| Brier (piyasa / B / C) | 0.23466 / 0.21712 / 0.21752 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 10 adet, isabet 0.2, piyasa ort. 0.272 |
| Kullanımda | hayır |

Ağırlıklar: sabit -0.9292, logit(piyasa) 0.5872, model-piyasa farkı -0.0544, log toplam baskı 0.1533, log en yüksek baskı -0.1601, dakika 0.7209, skor eşit -0.2477, 1 gol fark -0.2048, kırmızı kart farkı -0.7732, log faul temposu 0.131

