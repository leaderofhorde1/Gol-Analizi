# Canlı model eğitimi – 2026-12-22T09:29+03:00

Toplam örnek: 147472

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 89270 / 26782 |
| Olay oranı | 0.258 |
| Log kayıp: piyasa | 0.56775 |
| Log kayıp: eski model | 0.59327 |
| Log kayıp: piyasa + maç durumu (B) | 0.56542 |
| Log kayıp: tam model (C) | 0.56229 |
| Brier (piyasa / B / C) | 0.18998 / 0.18914 / 0.18815 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 997 adet, isabet 0.283, piyasa ort. 0.204 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8511, logit(piyasa) 1.2016, model-piyasa farkı 0.8595, log toplam baskı -0.2742, log en yüksek baskı 0.0299, dakika -0.273, skor eşit 0.1954, 1 gol fark 0.0503, kırmızı kart farkı -0.0636

## korner

| | Değer |
|---|---|
| Örneklem / test | 32153 / 9646 |
| Olay oranı | 0.23 |
| Log kayıp: piyasa | 0.76298 |
| Log kayıp: eski model | 0.51955 |
| Log kayıp: piyasa + maç durumu (B) | 0.53247 |
| Log kayıp: tam model (C) | 0.50753 |
| Brier (piyasa / B / C) | 0.24537 / 0.17643 / 0.16976 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1332 adet, isabet 0.253, piyasa ort. 0.284 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3381, logit(piyasa) 0.4896, model-piyasa farkı 0.6304, log toplam baskı 0.8451, log en yüksek baskı -0.0888, dakika 0.4613, skor eşit 0.1435, 1 gol fark 0.0363, kırmızı kart farkı 0.1832, log faul temposu -0.3571

## kart

| | Değer |
|---|---|
| Örneklem / test | 9379 / 2814 |
| Olay oranı | 0.355 |
| Log kayıp: piyasa | 0.67174 |
| Log kayıp: eski model | 0.6326 |
| Log kayıp: piyasa + maç durumu (B) | 0.62294 |
| Log kayıp: tam model (C) | 0.62157 |
| Brier (piyasa / B / C) | 0.23554 / 0.21648 / 0.21593 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 11 adet, isabet 0.091, piyasa ort. 0.25 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.972, logit(piyasa) 0.6569, model-piyasa farkı 0.1241, log toplam baskı 0.0121, log en yüksek baskı 0.0069, dakika 0.7369, skor eşit -0.0132, 1 gol fark 0.044, kırmızı kart farkı -0.6554, log faul temposu 0.0696

