# Canlı model eğitimi – 2026-11-30T04:09+03:00

Toplam örnek: 61665

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 34225 / 10268 |
| Olay oranı | 0.247 |
| Log kayıp: piyasa | 0.56166 |
| Log kayıp: eski model | 0.58115 |
| Log kayıp: piyasa + maç durumu (B) | 0.55703 |
| Log kayıp: tam model (C) | 0.55263 |
| Brier (piyasa / B / C) | 0.18696 / 0.185 / 0.18359 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 149 adet, isabet 0.282, piyasa ort. 0.227 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.913, logit(piyasa) 1.3014, model-piyasa farkı 0.8642, log toplam baskı -0.3205, log en yüksek baskı 0.0622, dakika -0.3085, skor eşit 0.2762, 1 gol fark 0.0604, kırmızı kart farkı -0.0556

## korner

| | Değer |
|---|---|
| Örneklem / test | 8817 / 2646 |
| Olay oranı | 0.205 |
| Log kayıp: piyasa | 0.78304 |
| Log kayıp: eski model | 0.47309 |
| Log kayıp: piyasa + maç durumu (B) | 0.48844 |
| Log kayıp: tam model (C) | 0.45914 |
| Brier (piyasa / B / C) | 0.25087 / 0.15814 / 0.15048 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 296 adet, isabet 0.25, piyasa ort. 0.275 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.0781, logit(piyasa) 0.5571, model-piyasa farkı 0.592, log toplam baskı 0.9528, log en yüksek baskı -0.1502, dakika 0.0949, skor eşit 0.0689, 1 gol fark -0.1199, kırmızı kart farkı 0.1928, log faul temposu -0.3811

## kart

| | Değer |
|---|---|
| Örneklem / test | 3604 / 1082 |
| Olay oranı | 0.367 |
| Log kayıp: piyasa | 0.70186 |
| Log kayıp: eski model | 0.67115 |
| Log kayıp: piyasa + maç durumu (B) | 0.65069 |
| Log kayıp: tam model (C) | 0.65086 |
| Brier (piyasa / B / C) | 0.25147 / 0.22894 / 0.22903 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 23 adet, isabet 0.391, piyasa ort. 0.31 |
| Kullanımda | hayır |

Ağırlıklar: sabit -1.0009, logit(piyasa) 0.5939, model-piyasa farkı -0.0913, log toplam baskı 0.1057, log en yüksek baskı -0.0684, dakika 0.7625, skor eşit -0.2676, 1 gol fark -0.3451, kırmızı kart farkı -0.8296, log faul temposu 0.1757

