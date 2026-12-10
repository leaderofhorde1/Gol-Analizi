# Canlı model eğitimi – 2026-12-10T04:34+03:00

Toplam örnek: 102843

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 60614 / 18185 |
| Olay oranı | 0.254 |
| Log kayıp: piyasa | 0.56574 |
| Log kayıp: eski model | 0.58856 |
| Log kayıp: piyasa + maç durumu (B) | 0.56261 |
| Log kayıp: tam model (C) | 0.56024 |
| Brier (piyasa / B / C) | 0.18852 / 0.18748 / 0.1869 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 442 adet, isabet 0.294, piyasa ort. 0.202 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8398, logit(piyasa) 1.1903, model-piyasa farkı 0.8423, log toplam baskı -0.3277, log en yüksek baskı 0.0829, dakika -0.2816, skor eşit 0.1948, 1 gol fark 0.0354, kırmızı kart farkı -0.0507

## korner

| | Değer |
|---|---|
| Örneklem / test | 20522 / 6157 |
| Olay oranı | 0.226 |
| Log kayıp: piyasa | 0.79729 |
| Log kayıp: eski model | 0.49902 |
| Log kayıp: piyasa + maç durumu (B) | 0.51748 |
| Log kayıp: tam model (C) | 0.48504 |
| Brier (piyasa / B / C) | 0.25637 / 0.17105 / 0.16242 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 879 adet, isabet 0.28, piyasa ort. 0.279 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.4277, logit(piyasa) 0.4896, model-piyasa farkı 0.6045, log toplam baskı 0.8934, log en yüksek baskı -0.1236, dakika 0.4717, skor eşit 0.1269, 1 gol fark 0.0301, kırmızı kart farkı 0.1457, log faul temposu -0.3584

## kart

| | Değer |
|---|---|
| Örneklem / test | 6445 / 1934 |
| Olay oranı | 0.351 |
| Log kayıp: piyasa | 0.66624 |
| Log kayıp: eski model | 0.63852 |
| Log kayıp: piyasa + maç durumu (B) | 0.62527 |
| Log kayıp: tam model (C) | 0.6264 |
| Brier (piyasa / B / C) | 0.23547 / 0.2175 / 0.21808 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 8 adet, isabet 0.125, piyasa ort. 0.266 |
| Kullanımda | hayır |

Ağırlıklar: sabit -1.1071, logit(piyasa) 0.5102, model-piyasa farkı -0.1051, log toplam baskı 0.0911, log en yüksek baskı -0.0977, dakika 0.8147, skor eşit -0.1675, 1 gol fark -0.1237, kırmızı kart farkı -0.7432, log faul temposu 0.1708

