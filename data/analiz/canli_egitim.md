# Canlı model eğitimi – 2026-12-06T04:03+03:00

Toplam örnek: 88000

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 51173 / 15352 |
| Olay oranı | 0.259 |
| Log kayıp: piyasa | 0.57149 |
| Log kayıp: eski model | 0.59816 |
| Log kayıp: piyasa + maç durumu (B) | 0.5685 |
| Log kayıp: tam model (C) | 0.56707 |
| Brier (piyasa / B / C) | 0.19093 / 0.18995 / 0.1898 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 307 adet, isabet 0.326, piyasa ort. 0.227 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8113, logit(piyasa) 1.1712, model-piyasa farkı 0.8107, log toplam baskı -0.4221, log en yüksek baskı 0.1895, dakika -0.2872, skor eşit 0.1773, 1 gol fark 0.016, kırmızı kart farkı -0.0386

## korner

| | Değer |
|---|---|
| Örneklem / test | 16392 / 4918 |
| Olay oranı | 0.224 |
| Log kayıp: piyasa | 0.815 |
| Log kayıp: eski model | 0.4895 |
| Log kayıp: piyasa + maç durumu (B) | 0.51645 |
| Log kayıp: tam model (C) | 0.4782 |
| Brier (piyasa / B / C) | 0.25845 / 0.17065 / 0.15966 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 620 adet, isabet 0.287, piyasa ort. 0.273 |
| Kullanımda | evet |

Ağırlıklar: sabit -1.3667, logit(piyasa) 0.4974, model-piyasa farkı 0.6076, log toplam baskı 0.8567, log en yüksek baskı -0.0936, dakika 0.4158, skor eşit 0.1361, 1 gol fark 0.0402, kırmızı kart farkı 0.0852, log faul temposu -0.3584

## kart

| | Değer |
|---|---|
| Örneklem / test | 5252 / 1573 |
| Olay oranı | 0.315 |
| Log kayıp: piyasa | 0.65856 |
| Log kayıp: eski model | 0.62275 |
| Log kayıp: piyasa + maç durumu (B) | 0.6071 |
| Log kayıp: tam model (C) | 0.60796 |
| Brier (piyasa / B / C) | 0.23229 / 0.20899 / 0.20942 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 15 adet, isabet 0.133, piyasa ort. 0.291 |
| Kullanımda | hayır |

Ağırlıklar: sabit -1.1093, logit(piyasa) 0.479, model-piyasa farkı -0.0949, log toplam baskı 0.0469, log en yüksek baskı -0.0427, dakika 0.8241, skor eşit -0.1128, 1 gol fark -0.1525, kırmızı kart farkı -0.7293, log faul temposu 0.1712

