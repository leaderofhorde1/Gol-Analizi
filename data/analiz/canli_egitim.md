# Canlı model eğitimi – 2026-12-26T08:36+03:00

Toplam örnek: 152124

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 92821 / 27847 |
| Olay oranı | 0.258 |
| Log kayıp: piyasa | 0.56647 |
| Log kayıp: eski model | 0.59301 |
| Log kayıp: piyasa + maç durumu (B) | 0.56427 |
| Log kayıp: tam model (C) | 0.56115 |
| Brier (piyasa / B / C) | 0.18947 / 0.18867 / 0.18766 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 985 adet, isabet 0.284, piyasa ort. 0.205 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8663, logit(piyasa) 1.211, model-piyasa farkı 0.8545, log toplam baskı -0.2531, log en yüksek baskı 0.0089, dakika -0.2793, skor eşit 0.1858, 1 gol fark 0.0458, kırmızı kart farkı -0.0728

## korner

| | Değer |
|---|---|
| Örneklem / test | 33296 / 9989 |
| Olay oranı | 0.222 |
| Log kayıp: piyasa | 0.77885 |
| Log kayıp: eski model | 0.50194 |
| Log kayıp: piyasa + maç durumu (B) | 0.51897 |
| Log kayıp: tam model (C) | 0.49048 |
| Brier (piyasa / B / C) | 0.24988 / 0.17089 / 0.16342 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1310 adet, isabet 0.259, piyasa ort. 0.283 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3069, logit(piyasa) 0.4862, model-piyasa farkı 0.63, log toplam baskı 0.815, log en yüksek baskı -0.07, dakika 0.4603, skor eşit 0.1309, 1 gol fark 0.0169, kırmızı kart farkı 0.1666, log faul temposu -0.3544

## kart

| | Değer |
|---|---|
| Örneklem / test | 9412 / 2824 |
| Olay oranı | 0.358 |
| Log kayıp: piyasa | 0.67166 |
| Log kayıp: eski model | 0.63394 |
| Log kayıp: piyasa + maç durumu (B) | 0.62372 |
| Log kayıp: tam model (C) | 0.62225 |
| Brier (piyasa / B / C) | 0.23551 / 0.21686 / 0.21626 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 8 adet, isabet 0.125, piyasa ort. 0.25 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9947, logit(piyasa) 0.6533, model-piyasa farkı 0.1167, log toplam baskı 0.017, log en yüksek baskı 0.0007, dakika 0.7513, skor eşit -0.0122, 1 gol fark 0.0458, kırmızı kart farkı -0.6603, log faul temposu 0.0802

