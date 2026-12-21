# Canlı model eğitimi – 2026-12-21T08:12+03:00

Toplam örnek: 147100

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 88945 / 26684 |
| Olay oranı | 0.257 |
| Log kayıp: piyasa | 0.56656 |
| Log kayıp: eski model | 0.5921 |
| Log kayıp: piyasa + maç durumu (B) | 0.56429 |
| Log kayıp: tam model (C) | 0.56124 |
| Brier (piyasa / B / C) | 0.18945 / 0.18865 / 0.18768 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 991 adet, isabet 0.276, piyasa ort. 0.203 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8484, logit(piyasa) 1.2021, model-piyasa farkı 0.8545, log toplam baskı -0.2651, log en yüksek baskı 0.0208, dakika -0.271, skor eşit 0.1919, 1 gol fark 0.049, kırmızı kart farkı -0.0582

## korner

| | Değer |
|---|---|
| Örneklem / test | 32021 / 9607 |
| Olay oranı | 0.229 |
| Log kayıp: piyasa | 0.7613 |
| Log kayıp: eski model | 0.51698 |
| Log kayıp: piyasa + maç durumu (B) | 0.53108 |
| Log kayıp: tam model (C) | 0.50557 |
| Brier (piyasa / B / C) | 0.24501 / 0.17581 / 0.16899 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1319 adet, isabet 0.255, piyasa ort. 0.283 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3531, logit(piyasa) 0.4841, model-piyasa farkı 0.625, log toplam baskı 0.8535, log en yüksek baskı -0.0928, dakika 0.4606, skor eşit 0.1449, 1 gol fark 0.0393, kırmızı kart farkı 0.1748, log faul temposu -0.3558

## kart

| | Değer |
|---|---|
| Örneklem / test | 9327 / 2799 |
| Olay oranı | 0.349 |
| Log kayıp: piyasa | 0.67018 |
| Log kayıp: eski model | 0.6291 |
| Log kayıp: piyasa + maç durumu (B) | 0.62077 |
| Log kayıp: tam model (C) | 0.61939 |
| Brier (piyasa / B / C) | 0.23487 / 0.21542 / 0.21486 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 12 adet, isabet 0.083, piyasa ort. 0.254 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9851, logit(piyasa) 0.646, model-piyasa farkı 0.1241, log toplam baskı 0.0084, log en yüksek baskı 0.008, dakika 0.7503, skor eşit -0.0012, 1 gol fark 0.0473, kırmızı kart farkı -0.634, log faul temposu 0.0695

