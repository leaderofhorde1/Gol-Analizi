# Canlı model eğitimi – 2026-12-15T04:32+03:00

Toplam örnek: 129274

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 77474 / 23243 |
| Olay oranı | 0.258 |
| Log kayıp: piyasa | 0.56718 |
| Log kayıp: eski model | 0.59346 |
| Log kayıp: piyasa + maç durumu (B) | 0.56543 |
| Log kayıp: tam model (C) | 0.56214 |
| Brier (piyasa / B / C) | 0.1896 / 0.18909 / 0.18803 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 802 adet, isabet 0.268, piyasa ort. 0.181 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.874, logit(piyasa) 1.2111, model-piyasa farkı 0.8679, log toplam baskı -0.3344, log en yüksek baskı 0.0869, dakika -0.274, skor eşit 0.1956, 1 gol fark 0.0406, kırmızı kart farkı -0.0413

## korner

| | Değer |
|---|---|
| Örneklem / test | 27373 / 8212 |
| Olay oranı | 0.217 |
| Log kayıp: piyasa | 0.78395 |
| Log kayıp: eski model | 0.48829 |
| Log kayıp: piyasa + maç durumu (B) | 0.50715 |
| Log kayıp: tam model (C) | 0.47753 |
| Brier (piyasa / B / C) | 0.25136 / 0.16657 / 0.15927 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1143 adet, isabet 0.25, piyasa ort. 0.278 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3107, logit(piyasa) 0.4969, model-piyasa farkı 0.6333, log toplam baskı 0.8808, log en yüksek baskı -0.111, dakika 0.4258, skor eşit 0.1304, 1 gol fark 0.0301, kırmızı kart farkı 0.1586, log faul temposu -0.3801

## kart

| | Değer |
|---|---|
| Örneklem / test | 8232 / 2470 |
| Olay oranı | 0.355 |
| Log kayıp: piyasa | 0.65788 |
| Log kayıp: eski model | 0.62513 |
| Log kayıp: piyasa + maç durumu (B) | 0.62128 |
| Log kayıp: tam model (C) | 0.62016 |
| Brier (piyasa / B / C) | 0.23097 / 0.21567 / 0.21519 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 10 adet, isabet 0.1, piyasa ort. 0.24 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.913, logit(piyasa) 0.6846, model-piyasa farkı 0.1167, log toplam baskı -0.0034, log en yüksek baskı 0.0327, dakika 0.6988, skor eşit -0.0705, 1 gol fark -0.0522, kırmızı kart farkı -0.6209, log faul temposu 0.0629

