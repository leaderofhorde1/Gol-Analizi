# Canlı model eğitimi – 2026-12-13T04:38+03:00

Toplam örnek: 117470

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 70316 / 21095 |
| Olay oranı | 0.254 |
| Log kayıp: piyasa | 0.5652 |
| Log kayıp: eski model | 0.58711 |
| Log kayıp: piyasa + maç durumu (B) | 0.5619 |
| Log kayıp: tam model (C) | 0.55834 |
| Brier (piyasa / B / C) | 0.1884 / 0.18731 / 0.18621 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 695 adet, isabet 0.262, piyasa ort. 0.18 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8446, logit(piyasa) 1.1843, model-piyasa farkı 0.8611, log toplam baskı -0.3101, log en yüksek baskı 0.0621, dakika -0.2706, skor eşit 0.1884, 1 gol fark 0.0318, kırmızı kart farkı -0.0536

## korner

| | Değer |
|---|---|
| Örneklem / test | 24514 / 7355 |
| Olay oranı | 0.221 |
| Log kayıp: piyasa | 0.80186 |
| Log kayıp: eski model | 0.49281 |
| Log kayıp: piyasa + maç durumu (B) | 0.51088 |
| Log kayıp: tam model (C) | 0.48083 |
| Brier (piyasa / B / C) | 0.25697 / 0.16834 / 0.16076 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1052 adet, isabet 0.26, piyasa ort. 0.275 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3901, logit(piyasa) 0.4844, model-piyasa farkı 0.6056, log toplam baskı 0.8812, log en yüksek baskı -0.1056, dakika 0.4219, skor eşit 0.1351, 1 gol fark 0.0412, kırmızı kart farkı 0.098, log faul temposu -0.3583

## kart

| | Değer |
|---|---|
| Örneklem / test | 7597 / 2280 |
| Olay oranı | 0.353 |
| Log kayıp: piyasa | 0.6586 |
| Log kayıp: eski model | 0.62808 |
| Log kayıp: piyasa + maç durumu (B) | 0.62134 |
| Log kayıp: tam model (C) | 0.62129 |
| Brier (piyasa / B / C) | 0.23152 / 0.2157 / 0.21572 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 6 adet, isabet 0.0, piyasa ort. 0.253 |
| Kullanımda | hayır |

Ağırlıklar: sabit -0.794, logit(piyasa) 0.6096, model-piyasa farkı -0.0309, log toplam baskı 0.1314, log en yüksek baskı -0.1479, dakika 0.6303, skor eşit -0.2587, 1 gol fark -0.1859, kırmızı kart farkı -0.7982, log faul temposu 0.0775

