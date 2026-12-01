# Canlı model eğitimi – 2026-12-01T04:35+03:00

Toplam örnek: 63803

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 35538 / 10662 |
| Olay oranı | 0.251 |
| Log kayıp: piyasa | 0.56586 |
| Log kayıp: eski model | 0.58986 |
| Log kayıp: piyasa + maç durumu (B) | 0.56146 |
| Log kayıp: tam model (C) | 0.55742 |
| Brier (piyasa / B / C) | 0.18889 / 0.18702 / 0.18574 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 159 adet, isabet 0.289, piyasa ort. 0.23 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.9104, logit(piyasa) 1.297, model-piyasa farkı 0.852, log toplam baskı -0.2692, log en yüksek baskı 0.0054, dakika -0.2997, skor eşit 0.267, 1 gol fark 0.0492, kırmızı kart farkı -0.0723

## korner

| | Değer |
|---|---|
| Örneklem / test | 9374 / 2813 |
| Olay oranı | 0.21 |
| Log kayıp: piyasa | 0.78007 |
| Log kayıp: eski model | 0.48058 |
| Log kayıp: piyasa + maç durumu (B) | 0.49697 |
| Log kayıp: tam model (C) | 0.46703 |
| Brier (piyasa / B / C) | 0.24861 / 0.16188 / 0.15376 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 312 adet, isabet 0.256, piyasa ort. 0.283 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.0914, logit(piyasa) 0.5631, model-piyasa farkı 0.6142, log toplam baskı 0.9414, log en yüksek baskı -0.1357, dakika 0.129, skor eşit 0.0754, 1 gol fark -0.1121, kırmızı kart farkı 0.1844, log faul temposu -0.41

## kart

| | Değer |
|---|---|
| Örneklem / test | 3679 / 1104 |
| Olay oranı | 0.376 |
| Log kayıp: piyasa | 0.70081 |
| Log kayıp: eski model | 0.67671 |
| Log kayıp: piyasa + maç durumu (B) | 0.65354 |
| Log kayıp: tam model (C) | 0.6538 |
| Brier (piyasa / B / C) | 0.25109 / 0.23041 / 0.23053 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 22 adet, isabet 0.409, piyasa ort. 0.308 |
| Kullanımda | hayır |

Ağırlıklar: sabit -0.9882, logit(piyasa) 0.5983, model-piyasa farkı -0.0763, log toplam baskı 0.1202, log en yüksek baskı -0.0848, dakika 0.7581, skor eşit -0.2629, 1 gol fark -0.3375, kırmızı kart farkı -0.8313, log faul temposu 0.165

