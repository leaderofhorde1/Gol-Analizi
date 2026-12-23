# Canlı model eğitimi – 2026-12-23T08:47+03:00

Toplam örnek: 148672

Log kayıp: düşük = daha iyi. Yeni model ancak testte piyasadan iyiyse kullanılır.

## gol

| | Değer |
|---|---|
| Örneklem / test | 90238 / 27072 |
| Olay oranı | 0.259 |
| Log kayıp: piyasa | 0.56832 |
| Log kayıp: eski model | 0.59353 |
| Log kayıp: piyasa + maç durumu (B) | 0.56607 |
| Log kayıp: tam model (C) | 0.56288 |
| Brier (piyasa / B / C) | 0.19025 / 0.18945 / 0.18842 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1011 adet, isabet 0.29, piyasa ort. 0.207 |
| Kullanımda | evet |

Ağırlıklar: sabit 0.8563, logit(piyasa) 1.2083, model-piyasa farkı 0.8627, log toplam baskı -0.2667, log en yüksek baskı 0.0213, dakika -0.271, skor eşit 0.2002, 1 gol fark 0.0545, kırmızı kart farkı -0.0668

## korner

| | Değer |
|---|---|
| Örneklem / test | 32550 / 9765 |
| Olay oranı | 0.229 |
| Log kayıp: piyasa | 0.76701 |
| Log kayıp: eski model | 0.51532 |
| Log kayıp: piyasa + maç durumu (B) | 0.53008 |
| Log kayıp: tam model (C) | 0.50368 |
| Brier (piyasa / B / C) | 0.24614 / 0.17541 / 0.16839 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 1330 adet, isabet 0.255, piyasa ort. 0.284 |
| Kullanımda | hayır (sinyal anlarında piyasayı geçmiyor) |

Ağırlıklar: sabit -1.3227, logit(piyasa) 0.487, model-piyasa farkı 0.6313, log toplam baskı 0.8396, log en yüksek baskı -0.0911, dakika 0.4629, skor eşit 0.1393, 1 gol fark 0.0292, kırmızı kart farkı 0.1776, log faul temposu -0.3543

## kart

| | Değer |
|---|---|
| Örneklem / test | 9394 / 2819 |
| Olay oranı | 0.355 |
| Log kayıp: piyasa | 0.67153 |
| Log kayıp: eski model | 0.63256 |
| Log kayıp: piyasa + maç durumu (B) | 0.62291 |
| Log kayıp: tam model (C) | 0.62146 |
| Brier (piyasa / B / C) | 0.23544 / 0.21647 / 0.21589 |
| Simüle sinyal (yeni − piyasa ≥ 5 puan) | 12 adet, isabet 0.083, piyasa ort. 0.254 |
| Kullanımda | evet |

Ağırlıklar: sabit -0.9781, logit(piyasa) 0.6564, model-piyasa farkı 0.124, log toplam baskı 0.0138, log en yüksek baskı 0.0054, dakika 0.74, skor eşit -0.0123, 1 gol fark 0.0429, kırmızı kart farkı -0.6553, log faul temposu 0.0729

