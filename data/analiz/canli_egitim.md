# Canlı model eğitimi – 2026-12-05T04:19+03:00

Toplam örnek: 76346

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 44197 / 13260 |
| Olay oranı | 0.26 |
| Log kayıp: piyasa | 0.57071 |
| Log kayıp: eski model | 0.60298 |
| Log kayıp: piyasa + maç durumu (B) | 0.56838 |
| Log kayıp: tam model (C) | 0.56704 |
| Brier (piyasa / B / C) | 0.19097 / 0.19019 / 0.19002 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 276 adet, isabet 0.348, piyasa ort. 0.248 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8457, logit(piyasa) 1.2305, model-piyasa farkı 0.8137, log toplam baskı -0.36, log en yüksek baskı 0.1134, dakika -0.278, skor eşit 0.216, 1 gol fark 0.0335, kırmızı kart farkı -0.0317

## korner

| | Değer |
|---|---|
| Örneklem / test | 13246 / 3974 |
| Olay oranı | 0.201 |
| Log kayıp: piyasa | 0.81982 |
| Log kayıp: eski model | 0.46041 |
| Log kayıp: piyasa + maç durumu (B) | 0.48319 |
| Log kayıp: tam model (C) | 0.44733 |
| Brier (piyasa / B / C) | 0.25976 / 0.15617 / 0.14716 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 518 adet, isabet 0.276, piyasa ort. 0.277 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2021, logit(piyasa) 0.5272, model-piyasa farkı 0.6176, log toplam baskı 0.9518, log en yüksek baskı -0.1812, dakika 0.3093, skor eşit 0.0994, 1 gol fark -0.0634, kırmızı kart farkı 0.2787, log faul temposu -0.3859

## kart

| | Değer |
|---|---|
| Örneklem / test | 4484 / 1346 |
| Olay oranı | 0.35 |
| Log kayıp: piyasa | 0.67833 |
| Log kayıp: eski model | 0.65416 |
| Log kayıp: piyasa + maç durumu (B) | 0.632 |
| Log kayıp: tam model (C) | 0.6318 |
| Brier (piyasa / B / C) | 0.24098 / 0.22103 / 0.22092 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 9 adet, isabet 0.222, piyasa ort. 0.249 |
| Kullanımda | hayır |

Ağırlıklar: sabit -0.9745, logit(piyasa) 0.5722, model-piyasa farkı -0.0239, log toplam baskı 0.0484, log en yüksek baskı -0.0764, dakika 0.801, skor eşit -0.0941, 1 gol fark -0.1416, kırmızı kart farkı -0.7679, log faul temposu 0.1333

