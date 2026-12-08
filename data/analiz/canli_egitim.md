# Canlı model eğitimi – 2026-12-08T04:08+03:00

Toplam örnek: 97288

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 57276 / 17183 |
| Olay oranı | 0.248 |
| Log kayıp: piyasa | 0.56078 |
| Log kayıp: eski model | 0.58184 |
| Log kayıp: piyasa + maç durumu (B) | 0.55653 |
| Log kayıp: tam model (C) | 0.55533 |
| Brier (piyasa / B / C) | 0.18638 / 0.18483 / 0.18466 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 394 adet, isabet 0.279, piyasa ort. 0.203 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8152, logit(piyasa) 1.1759, model-piyasa farkı 0.811, log toplam baskı -0.3608, log en yüksek baskı 0.1283, dakika -0.3039, skor eşit 0.1771, 1 gol fark 0.0234, kırmızı kart farkı -0.0334

## korner

| | Değer |
|---|---|
| Örneklem / test | 19031 / 5710 |
| Olay oranı | 0.222 |
| Log kayıp: piyasa | 0.81231 |
| Log kayıp: eski model | 0.48792 |
| Log kayıp: piyasa + maç durumu (B) | 0.51096 |
| Log kayıp: tam model (C) | 0.47479 |
| Brier (piyasa / B / C) | 0.26022 / 0.16838 / 0.15817 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 732 adet, isabet 0.301, piyasa ort. 0.275 |
| Kullanımda | evet |

Ağırlıklar: sabit -1.3002, logit(piyasa) 0.4971, model-piyasa farkı 0.633, log toplam baskı 0.8676, log en yüksek baskı -0.0996, dakika 0.426, skor eşit 0.1294, 1 gol fark 0.0311, kırmızı kart farkı 0.1574, log faul temposu -0.3801

## kart

| | Değer |
|---|---|
| Örneklem / test | 5801 / 1741 |
| Olay oranı | 0.34 |
| Log kayıp: piyasa | 0.67663 |
| Log kayıp: eski model | 0.64018 |
| Log kayıp: piyasa + maç durumu (B) | 0.62529 |
| Log kayıp: tam model (C) | 0.62758 |
| Brier (piyasa / B / C) | 0.24054 / 0.21745 / 0.21852 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 11 adet, isabet 0.091, piyasa ort. 0.312 |
| Kullanımda | hayır |

Ağırlıklar: sabit -1.2522, logit(piyasa) 0.499, model-piyasa farkı -0.1417, log toplam baskı 0.1055, log en yüksek baskı -0.0993, dakika 0.9076, skor eşit -0.1297, 1 gol fark -0.1273, kırmızı kart farkı -0.7863, log faul temposu 0.2072

