# Canlı model eğitimi – 2026-12-03T05:14+03:00

Toplam örnek: 70382

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 40110 / 12033 |
| Olay oranı | 0.26 |
| Log kayıp: piyasa | 0.57005 |
| Log kayıp: eski model | 0.60323 |
| Log kayıp: piyasa + maç durumu (B) | 0.56833 |
| Log kayıp: tam model (C) | 0.56586 |
| Brier (piyasa / B / C) | 0.19064 / 0.19016 / 0.18948 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 229 adet, isabet 0.332, piyasa ort. 0.228 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.9054, logit(piyasa) 1.2694, model-piyasa farkı 0.8625, log toplam baskı -0.3504, log en yüksek baskı 0.0838, dakika -0.263, skor eşit 0.2431, 1 gol fark 0.0429, kırmızı kart farkı -0.016

## korner

| | Değer |
|---|---|
| Örneklem / test | 11538 / 3462 |
| Olay oranı | 0.192 |
| Log kayıp: piyasa | 0.8 |
| Log kayıp: eski model | 0.44815 |
| Log kayıp: piyasa + maç durumu (B) | 0.4718 |
| Log kayıp: tam model (C) | 0.43641 |
| Brier (piyasa / B / C) | 0.25459 / 0.1509 / 0.14214 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 457 adet, isabet 0.256, piyasa ort. 0.283 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2129, logit(piyasa) 0.505, model-piyasa farkı 0.5857, log toplam baskı 0.9932, log en yüksek baskı -0.1995, dakika 0.2398, skor eşit 0.0957, 1 gol fark -0.0964, kırmızı kart farkı 0.176, log faul temposu -0.3931

## kart

| | Değer |
|---|---|
| Örneklem / test | 4152 / 1246 |
| Olay oranı | 0.36 |
| Log kayıp: piyasa | 0.68039 |
| Log kayıp: eski model | 0.6584 |
| Log kayıp: piyasa + maç durumu (B) | 0.63455 |
| Log kayıp: tam model (C) | 0.63425 |
| Brier (piyasa / B / C) | 0.24181 / 0.22209 / 0.22196 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 3 adet, isabet 0.0, piyasa ort. 0.231 |
| Kullanımda | evet |

Ağırlıklar: sabit -1.1871, logit(piyasa) 0.524, model-piyasa farkı -0.126, log toplam baskı 0.1022, log en yüksek baskı -0.0867, dakika 0.8517, skor eşit -0.1514, 1 gol fark -0.1383, kırmızı kart farkı -0.7888, log faul temposu 0.1728

