# Canlı model eğitimi – 2026-12-31T08:58+03:00

Toplam örnek: 161910

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 99085 / 29725 |
| Olay oranı | 0.253 |
| Log kayıp: piyasa | 0.56129 |
| Log kayıp: eski model | 0.58571 |
| Log kayıp: piyasa + maç durumu (B) | 0.55919 |
| Log kayıp: tam model (C) | 0.55599 |
| Brier (piyasa / B / C) | 0.18723 / 0.18647 / 0.1854 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 955 adet, isabet 0.293, piyasa ort. 0.204 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.878, logit(piyasa) 1.225, model-piyasa farkı 0.8595, log toplam baskı -0.2384, log en yüksek baskı -0.0091, dakika -0.2859, skor eşit 0.1906, 1 gol fark 0.0587, kırmızı kart farkı -0.0922

## korner

| | Değer |
|---|---|
| Örneklem / test | 36607 / 10983 |
| Olay oranı | 0.224 |
| Log kayıp: piyasa | 0.77565 |
| Log kayıp: eski model | 0.50734 |
| Log kayıp: piyasa + maç durumu (B) | 0.52196 |
| Log kayıp: tam model (C) | 0.49321 |
| Brier (piyasa / B / C) | 0.24878 / 0.17214 / 0.1646 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1398 adet, isabet 0.258, piyasa ort. 0.288 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.2898, logit(piyasa) 0.4877, model-piyasa farkı 0.6269, log toplam baskı 0.7515, log en yüksek baskı -0.0344, dakika 0.4418, skor eşit 0.1303, 1 gol fark 0.0296, kırmızı kart farkı 0.1717, log faul temposu -0.3385

## kart

| | Değer |
|---|---|
| Örneklem / test | 10535 / 3161 |
| Olay oranı | 0.366 |
| Log kayıp: piyasa | 0.67817 |
| Log kayıp: eski model | 0.64693 |
| Log kayıp: piyasa + maç durumu (B) | 0.63322 |
| Log kayıp: tam model (C) | 0.63185 |
| Brier (piyasa / B / C) | 0.23857 / 0.22125 / 0.22071 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 9 adet, isabet 0.111, piyasa ort. 0.253 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9406, logit(piyasa) 0.6423, model-piyasa farkı 0.1181, log toplam baskı 0.0251, log en yüksek baskı -0.0284, dakika 0.7857, skor eşit -0.0165, 1 gol fark 0.0189, kırmızı kart farkı -0.6757, log faul temposu 0.0713

