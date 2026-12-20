# Canlı model eğitimi – 2026-12-20T07:42+03:00

Toplam örnek: 147015

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 88903 / 26671 |
| Olay oranı | 0.258 |
| Log kayıp: piyasa | 0.56696 |
| Log kayıp: eski model | 0.59283 |
| Log kayıp: piyasa + maç durumu (B) | 0.56475 |
| Log kayıp: tam model (C) | 0.56164 |
| Brier (piyasa / B / C) | 0.18964 / 0.18886 / 0.18787 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 990 adet, isabet 0.275, piyasa ort. 0.203 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8531, logit(piyasa) 1.2047, model-piyasa farkı 0.8568, log toplam baskı -0.2657, log en yüksek baskı 0.0205, dakika -0.2723, skor eşit 0.1934, 1 gol fark 0.0503, kırmızı kart farkı -0.0587

## korner

| | Değer |
|---|---|
| Örneklem / test | 32012 / 9604 |
| Olay oranı | 0.23 |
| Log kayıp: piyasa | 0.76028 |
| Log kayıp: eski model | 0.51742 |
| Log kayıp: piyasa + maç durumu (B) | 0.53139 |
| Log kayıp: tam model (C) | 0.50591 |
| Brier (piyasa / B / C) | 0.24466 / 0.17593 / 0.16911 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1319 adet, isabet 0.255, piyasa ort. 0.283 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3555, logit(piyasa) 0.4835, model-piyasa farkı 0.6247, log toplam baskı 0.8532, log en yüksek baskı -0.093, dakika 0.4622, skor eşit 0.1453, 1 gol fark 0.0407, kırmızı kart farkı 0.1719, log faul temposu -0.3549

## kart

| | Değer |
|---|---|
| Örneklem / test | 9319 / 2796 |
| Olay oranı | 0.35 |
| Log kayıp: piyasa | 0.67062 |
| Log kayıp: eski model | 0.62977 |
| Log kayıp: piyasa + maç durumu (B) | 0.62162 |
| Log kayıp: tam model (C) | 0.62023 |
| Brier (piyasa / B / C) | 0.23508 / 0.21581 / 0.21524 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 12 adet, isabet 0.083, piyasa ort. 0.254 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.984, logit(piyasa) 0.6457, model-piyasa farkı 0.1246, log toplam baskı 0.009, log en yüksek baskı 0.0079, dakika 0.747, skor eşit -0.0005, 1 gol fark 0.0472, kırmızı kart farkı -0.6331, log faul temposu 0.0696

