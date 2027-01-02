# Canlı model eğitimi – 2027-01-02T08:50+03:00

Toplam örnek: 163713

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 100615 / 30185 |
| Olay oranı | 0.254 |
| Log kayıp: piyasa | 0.56142 |
| Log kayıp: eski model | 0.58746 |
| Log kayıp: piyasa + maç durumu (B) | 0.55978 |
| Log kayıp: tam model (C) | 0.55721 |
| Brier (piyasa / B / C) | 0.18734 / 0.18677 / 0.18591 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 917 adet, isabet 0.293, piyasa ort. 0.213 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8684, logit(piyasa) 1.2181, model-piyasa farkı 0.8516, log toplam baskı -0.2375, log en yüksek baskı -0.0076, dakika -0.2864, skor eşit 0.1881, 1 gol fark 0.0563, kırmızı kart farkı -0.0884

## korner

| | Değer |
|---|---|
| Örneklem / test | 37276 / 11183 |
| Olay oranı | 0.224 |
| Log kayıp: piyasa | 0.76431 |
| Log kayıp: eski model | 0.5095 |
| Log kayıp: piyasa + maç durumu (B) | 0.52392 |
| Log kayıp: tam model (C) | 0.49487 |
| Brier (piyasa / B / C) | 0.24543 / 0.17276 / 0.1652 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1435 adet, isabet 0.251, piyasa ort. 0.29 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2899, logit(piyasa) 0.4841, model-piyasa farkı 0.6291, log toplam baskı 0.7372, log en yüksek baskı -0.0155, dakika 0.4502, skor eşit 0.1185, 1 gol fark 0.0304, kırmızı kart farkı 0.1676, log faul temposu -0.3435

## kart

| | Değer |
|---|---|
| Örneklem / test | 10904 / 3264 |
| Olay oranı | 0.353 |
| Log kayıp: piyasa | 0.67208 |
| Log kayıp: eski model | 0.63858 |
| Log kayıp: piyasa + maç durumu (B) | 0.62589 |
| Log kayıp: tam model (C) | 0.6245 |
| Brier (piyasa / B / C) | 0.23604 / 0.21791 / 0.21737 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 14 adet, isabet 0.143, piyasa ort. 0.255 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9683, logit(piyasa) 0.6507, model-piyasa farkı 0.1045, log toplam baskı 0.046, log en yüksek baskı -0.0429, dakika 0.7718, skor eşit -0.0288, 1 gol fark -0.0036, kırmızı kart farkı -0.674, log faul temposu 0.0825

