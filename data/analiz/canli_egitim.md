# Canlı model eğitimi – 2026-12-02T04:56+03:00

Toplam örnek: 66945

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 37766 / 11330 |
| Olay oranı | 0.259 |
| Log kayıp: piyasa | 0.5688 |
| Log kayıp: eski model | 0.60143 |
| Log kayıp: piyasa + maç durumu (B) | 0.56634 |
| Log kayıp: tam model (C) | 0.56383 |
| Brier (piyasa / B / C) | 0.19052 / 0.18961 / 0.1888 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 223 adet, isabet 0.332, piyasa ort. 0.23 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.9712, logit(piyasa) 1.3156, model-piyasa farkı 0.8707, log toplam baskı -0.3199, log en yüksek baskı 0.0474, dakika -0.3086, skor eşit 0.2579, 1 gol fark 0.0405, kırmızı kart farkı -0.0363

## korner

| | Değer |
|---|---|
| Örneklem / test | 10576 / 3172 |
| Olay oranı | 0.201 |
| Log kayıp: piyasa | 0.78173 |
| Log kayıp: eski model | 0.46866 |
| Log kayıp: piyasa + maç durumu (B) | 0.48527 |
| Log kayıp: tam model (C) | 0.45742 |
| Brier (piyasa / B / C) | 0.24799 / 0.15652 / 0.14959 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 399 adet, isabet 0.246, piyasa ort. 0.279 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.1617, logit(piyasa) 0.5488, model-piyasa farkı 0.6074, log toplam baskı 0.9393, log en yüksek baskı -0.1254, dakika 0.1817, skor eşit 0.1108, 1 gol fark -0.0798, kırmızı kart farkı 0.1977, log faul temposu -0.3989

## kart

| | Değer |
|---|---|
| Örneklem / test | 3770 / 1131 |
| Olay oranı | 0.365 |
| Log kayıp: piyasa | 0.69212 |
| Log kayıp: eski model | 0.66428 |
| Log kayıp: piyasa + maç durumu (B) | 0.64254 |
| Log kayıp: tam model (C) | 0.64186 |
| Brier (piyasa / B / C) | 0.24709 / 0.22557 / 0.22527 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 24 adet, isabet 0.375, piyasa ort. 0.301 |
| Kullanımda | evet |

Ağırlıklar: sabit -1.1731, logit(piyasa) 0.4915, model-piyasa farkı -0.1063, log toplam baskı 0.086, log en yüksek baskı -0.0777, dakika 0.8481, skor eşit -0.1138, 1 gol fark -0.1498, kırmızı kart farkı -0.7458, log faul temposu 0.1905

