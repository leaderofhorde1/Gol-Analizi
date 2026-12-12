# Canlı model eğitimi – 2026-12-12T04:28+03:00

Toplam örnek: 107449

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 64343 / 19303 |
| Olay oranı | 0.257 |
| Log kayıp: piyasa | 0.56828 |
| Log kayıp: eski model | 0.59195 |
| Log kayıp: piyasa + maç durumu (B) | 0.56556 |
| Log kayıp: tam model (C) | 0.56303 |
| Brier (piyasa / B / C) | 0.18973 / 0.18888 / 0.18822 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 455 adet, isabet 0.29, piyasa ort. 0.189 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8499, logit(piyasa) 1.198, model-piyasa farkı 0.8434, log toplam baskı -0.2993, log en yüksek baskı 0.0571, dakika -0.2888, skor eşit 0.1969, 1 gol fark 0.0341, kırmızı kart farkı -0.066

## korner

| | Değer |
|---|---|
| Örneklem / test | 22223 / 6667 |
| Olay oranı | 0.215 |
| Log kayıp: piyasa | 0.79036 |
| Log kayıp: eski model | 0.48318 |
| Log kayıp: piyasa + maç durumu (B) | 0.50059 |
| Log kayıp: tam model (C) | 0.46807 |
| Brier (piyasa / B / C) | 0.25361 / 0.16385 / 0.15574 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 925 adet, isabet 0.267, piyasa ort. 0.276 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3734, logit(piyasa) 0.4979, model-piyasa farkı 0.6068, log toplam baskı 0.8662, log en yüksek baskı -0.1028, dakika 0.4205, skor eşit 0.1291, 1 gol fark 0.0453, kırmızı kart farkı 0.1086, log faul temposu -0.347

## kart

| | Değer |
|---|---|
| Örneklem / test | 6995 / 2099 |
| Olay oranı | 0.352 |
| Log kayıp: piyasa | 0.65922 |
| Log kayıp: eski model | 0.6324 |
| Log kayıp: piyasa + maç durumu (B) | 0.62332 |
| Log kayıp: tam model (C) | 0.62362 |
| Brier (piyasa / B / C) | 0.23252 / 0.21657 / 0.21676 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 9 adet, isabet 0.111, piyasa ort. 0.246 |
| Kullanımda | hayır |

Ağırlıklar: sabit -0.9254, logit(piyasa) 0.5744, model-piyasa farkı -0.0416, log toplam baskı 0.142, log en yüksek baskı -0.1513, dakika 0.7165, skor eşit -0.2243, 1 gol fark -0.1567, kırmızı kart farkı -0.7934, log faul temposu 0.1121

