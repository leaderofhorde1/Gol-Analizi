# Canlı model eğitimi – 2026-12-29T09:54+03:00

Toplam örnek: 159022

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 96775 / 29033 |
| Olay oranı | 0.255 |
| Log kayıp: piyasa | 0.56287 |
| Log kayıp: eski model | 0.58797 |
| Log kayıp: piyasa + maç durumu (B) | 0.56057 |
| Log kayıp: tam model (C) | 0.55733 |
| Brier (piyasa / B / C) | 0.18795 / 0.18709 / 0.18602 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 978 adet, isabet 0.287, piyasa ort. 0.206 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8893, logit(piyasa) 1.2293, model-piyasa farkı 0.8599, log toplam baskı -0.2537, log en yüksek baskı 0.0072, dakika -0.2938, skor eşit 0.1889, 1 gol fark 0.0517, kırmızı kart farkı -0.0913

## korner

| | Değer |
|---|---|
| Örneklem / test | 35196 / 10555 |
| Olay oranı | 0.216 |
| Log kayıp: piyasa | 0.77003 |
| Log kayıp: eski model | 0.49585 |
| Log kayıp: piyasa + maç durumu (B) | 0.51044 |
| Log kayıp: tam model (C) | 0.48264 |
| Brier (piyasa / B / C) | 0.24665 / 0.16714 / 0.16016 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1361 adet, isabet 0.251, piyasa ort. 0.289 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2733, logit(piyasa) 0.4896, model-piyasa farkı 0.6245, log toplam baskı 0.7777, log en yüksek baskı -0.0422, dakika 0.4011, skor eşit 0.1313, 1 gol fark 0.023, kırmızı kart farkı 0.1827, log faul temposu -0.3402

## kart

| | Değer |
|---|---|
| Örneklem / test | 10063 / 3019 |
| Olay oranı | 0.357 |
| Log kayıp: piyasa | 0.66995 |
| Log kayıp: eski model | 0.63258 |
| Log kayıp: piyasa + maç durumu (B) | 0.6228 |
| Log kayıp: tam model (C) | 0.62111 |
| Brier (piyasa / B / C) | 0.23517 / 0.21643 / 0.21575 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 7 adet, isabet 0.143, piyasa ort. 0.253 |
| Kullanımda | evet |

Ağırlıklar: sabit -1.0527, logit(piyasa) 0.6552, model-piyasa farkı 0.1109, log toplam baskı 0.0114, log en yüksek baskı 0.0068, dakika 0.8139, skor eşit -0.006, 1 gol fark 0.0261, kırmızı kart farkı -0.6793, log faul temposu 0.1018

