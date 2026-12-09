# Canlı model eğitimi – 2026-12-09T04:17+03:00

Toplam örnek: 100299

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 58849 / 17655 |
| Olay oranı | 0.252 |
| Log kayıp: piyasa | 0.56456 |
| Log kayıp: eski model | 0.58663 |
| Log kayıp: piyasa + maç durumu (B) | 0.56094 |
| Log kayıp: tam model (C) | 0.55923 |
| Brier (piyasa / B / C) | 0.18816 / 0.18686 / 0.18649 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 404 adet, isabet 0.292, piyasa ort. 0.206 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.837, logit(piyasa) 1.1923, model-piyasa farkı 0.8214, log toplam baskı -0.3212, log en yüksek baskı 0.0841, dakika -0.3011, skor eşit 0.1849, 1 gol fark 0.0298, kırmızı kart farkı -0.0464

## korner

| | Değer |
|---|---|
| Örneklem / test | 19764 / 5930 |
| Olay oranı | 0.228 |
| Log kayıp: piyasa | 0.79959 |
| Log kayıp: eski model | 0.50106 |
| Log kayıp: piyasa + maç durumu (B) | 0.52008 |
| Log kayıp: tam model (C) | 0.4878 |
| Brier (piyasa / B / C) | 0.25705 / 0.17224 / 0.16345 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 835 adet, isabet 0.281, piyasa ort. 0.278 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3905, logit(piyasa) 0.5057, model-piyasa farkı 0.6115, log toplam baskı 0.9243, log en yüksek baskı -0.1506, dakika 0.4443, skor eşit 0.1341, 1 gol fark 0.0194, kırmızı kart farkı 0.1992, log faul temposu -0.3762

## kart

| | Değer |
|---|---|
| Örneklem / test | 6124 / 1838 |
| Olay oranı | 0.345 |
| Log kayıp: piyasa | 0.66711 |
| Log kayıp: eski model | 0.62977 |
| Log kayıp: piyasa + maç durumu (B) | 0.62026 |
| Log kayıp: tam model (C) | 0.6219 |
| Brier (piyasa / B / C) | 0.23601 / 0.2152 / 0.216 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 5 adet, isabet 0.2, piyasa ort. 0.27 |
| Kullanımda | hayır |

Ağırlıklar: sabit -1.162, logit(piyasa) 0.5156, model-piyasa farkı -0.1351, log toplam baskı 0.1289, log en yüksek baskı -0.1307, dakika 0.8228, skor eşit -0.1803, 1 gol fark -0.144, kırmızı kart farkı -0.7827, log faul temposu 0.1945

