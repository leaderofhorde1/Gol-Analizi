# Canlı model eğitimi – 2026-12-16T04:07+03:00

Toplam örnek: 131289

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 78818 / 23646 |
| Olay oranı | 0.259 |
| Log kayıp: piyasa | 0.56831 |
| Log kayıp: eski model | 0.59435 |
| Log kayıp: piyasa + maç durumu (B) | 0.56646 |
| Log kayıp: tam model (C) | 0.56296 |
| Brier (piyasa / B / C) | 0.19 / 0.18945 / 0.18835 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 801 adet, isabet 0.276, piyasa ort. 0.183 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8492, logit(piyasa) 1.1949, model-piyasa farkı 0.8646, log toplam baskı -0.3315, log en yüksek baskı 0.0851, dakika -0.2635, skor eşit 0.1942, 1 gol fark 0.0419, kırmızı kart farkı -0.0461

## korner

| | Değer |
|---|---|
| Örneklem / test | 27775 / 8333 |
| Olay oranı | 0.216 |
| Log kayıp: piyasa | 0.77715 |
| Log kayıp: eski model | 0.48764 |
| Log kayıp: piyasa + maç durumu (B) | 0.50733 |
| Log kayıp: tam model (C) | 0.47737 |
| Brier (piyasa / B / C) | 0.24889 / 0.16645 / 0.15892 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1131 adet, isabet 0.25, piyasa ort. 0.276 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3375, logit(piyasa) 0.4837, model-piyasa farkı 0.624, log toplam baskı 0.86, log en yüksek baskı -0.0961, dakika 0.4364, skor eşit 0.1371, 1 gol fark 0.0255, kırmızı kart farkı 0.1686, log faul temposu -0.369

## kart

| | Değer |
|---|---|
| Örneklem / test | 8303 / 2489 |
| Olay oranı | 0.35 |
| Log kayıp: piyasa | 0.65538 |
| Log kayıp: eski model | 0.62127 |
| Log kayıp: piyasa + maç durumu (B) | 0.61667 |
| Log kayıp: tam model (C) | 0.61558 |
| Brier (piyasa / B / C) | 0.22979 / 0.21355 / 0.21309 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 11 adet, isabet 0.091, piyasa ort. 0.244 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9397, logit(piyasa) 0.6871, model-piyasa farkı 0.1135, log toplam baskı 0.0018, log en yüksek baskı 0.0279, dakika 0.7206, skor eşit -0.0528, 1 gol fark -0.0284, kırmızı kart farkı -0.6558, log faul temposu 0.059

