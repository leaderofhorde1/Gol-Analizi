"""Gölge denemeleri: sinyallere ek bilgi yazar, gönderimi ETKİLEMEZ. Karne bu alanlarla "uygulasaydık ne olurdu"yu ölçer.

1) Lig karnesi  (lig_n, lig_roi, lig_engel): o ligdeki geçmiş adaylar 100 TL'lik sabit bahisle ne yaptı.
   lig_engel=evet → "kötü lig filtresi" açık olsaydı bu sinyal gitmeyecekti.
2) Maç öncesi oran hareketi (on_hareket): sabahtan maç başına piyasanın bizim bahsimize doğru
   kayması (adil olasılık farkı). + = piyasa da aynı yöne gitti, − = ters yöne.
3) Claude taklidi (taklit): gol adaylarında, Claude'un geçmiş onay/ret kararlarından öğrenen basit model
   "Claude onaylar" olasılığını yazar. Claude yanıt vermese ne olurdu ölçülür.
"""
from __future__ import annotations

import math
import time

LIG_GUN = 45          # son kaç günün adayları
LIG_MIN_N = 12        # en az bu kadar sonuçlanmış aday
LIG_KOTU_ROI = -0.10  # bunun altı "kötü lig"


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _profit(r):
    o = _f(r.get("oran"))
    return (o - 1) if r.get("sonuc") == "isabet" else -1.0


# ---------------------------------------------------------------- 1) lig karnesi
class LigKarne:
    def __init__(self):
        self.t, self.stat = 0.0, {}

    def refresh(self, rows, today: str):
        import datetime as dt
        if time.time() - self.t < 3600:
            return
        start = (dt.date.fromisoformat(today) - dt.timedelta(days=LIG_GUN)).isoformat()
        st = {}
        for r in rows:
            if (r.get("tarih") or "") < start or r.get("tur") in ("baski", "iy_korner", "", None):
                continue
            if r.get("sonuc") not in ("isabet", "ıska") or (_f(r.get("oran")) or 0) <= 1.01:
                continue
            if r.get("gonderildi") not in ("evet", "gölge"):
                continue
            s = st.setdefault(r.get("lig"), [0, 0.0])
            s[0] += 1
            s[1] += _profit(r)
        self.stat, self.t = st, time.time()

    def fields(self, lig: str) -> dict:
        n, k = self.stat.get(lig, [0, 0.0])
        roi = k / n if n else None
        return {"lig_n": n, "lig_roi": "" if roi is None else round(roi, 3),
                "lig_engel": "evet" if n >= LIG_MIN_N and roi is not None and roi < LIG_KOTU_ROI else ""}


# ---------------------------------------------------------------- 2) maç öncesi oran hareketi
def _fair2(a, b):
    if not a or not b:
        return None
    return (1 / a) / (1 / a + 1 / b)


def on_hareket(book, fid, tur: str):
    """Sabahki ilk orandan son maç öncesi orana, bizim tarafın adil olasılığı ne kadar değişti."""
    rec = (getattr(book, "data", None) or {}).get(str(fid))
    if not rec:
        return ""
    ilk, son = rec.get("ilk") or {}, rec.get("son") or {}
    try:
        if tur in ("gol", "iy", "alt"):
            a, b = ilk.get("ou"), son.get("ou")
            if not a or not b:
                return ""
            p0, p1 = _fair2(a["ust"], a["alt"]), _fair2(b["ust"], b["alt"])
            d = p1 - p0
            return round(-d if tur == "alt" else d, 3)
        if tur == "kg":
            a, b = ilk.get("kg"), son.get("kg")
            if not a or not b:
                return ""
            return round(_fair2(b["var"], b["yok"]) - _fair2(a["var"], a["yok"]), 3)
        if tur == "korner":
            a, b = ilk.get("korner") or {}, son.get("korner") or {}
            ds = [_fair2(b[l]["ust"], b[l]["alt"]) - _fair2(a[l]["ust"], a[l]["alt"]) for l in a if l in b]
            ds = [d for d in ds if d is not None]
            return round(sum(ds) / len(ds), 3) if ds else ""
    except (KeyError, TypeError, ZeroDivisionError):
        return ""
    return ""


# ---------------------------------------------------------------- 3) Claude taklidi
def _feat(r) -> list[float] | None:
    p, q, dk = _f(r.get("p_model")), _f(r.get("p_piyasa")), _f(r.get("dakika"))
    if p is None or q is None or dk is None:
        return None
    try:
        gh, ga = (int(x) for x in (r.get("skor") or "0-0").split("-"))
    except ValueError:
        gh = ga = 0
    b1, b2 = _f(r.get("baski")) or 0.0, _f(r.get("baski_rakip")) or 0.0
    fh, fn = 0.0, 0.0
    if "/" in (r.get("form") or ""):
        a, b = r["form"].split("/")
        fh, fn = _f(a) or 0.0, _f(b) or 0.0
    form = fh / fn if fn else 0.5
    o = _f(r.get("oran")) or (1 / q if q else 2.0)
    return [p - q, p, q, dk / 90, (gh + ga) / 4, abs(gh - ga) / 3, (b1 + b2) / 30, (b1 - b2) / 15, form,
            1 / max(o, 1.01)]


class Taklit:
    """Lojistik regresyon (saf Python): Claude'un gol adaylarındaki onay kararını taklit eder."""

    def __init__(self):
        self.w, self.mu, self.sd, self.n, self.t = None, None, None, 0, 0.0

    def train(self, rows):
        if self.w is not None and time.time() - self.t < 6 * 3600:
            return
        X, y = [], []
        for r in rows:
            if r.get("tur") != "gol" or r.get("ai_onay") not in ("evet", "hayır"):
                continue
            if "değer filtresi" in (r.get("ai_yorum") or "") or "yanıt vermedi" in (r.get("ai_yorum") or ""):
                continue
            x = _feat(r)
            if x:
                X.append(x)
                y.append(1.0 if r["ai_onay"] == "evet" else 0.0)
        self.t = time.time()
        if len(X) < 80:
            return
        k = len(X[0])
        self.mu = [sum(x[j] for x in X) / len(X) for j in range(k)]
        self.sd = [max(1e-6, math.sqrt(sum((x[j] - self.mu[j]) ** 2 for x in X) / len(X))) for j in range(k)]
        Z = [[(x[j] - self.mu[j]) / self.sd[j] for j in range(k)] for x in X]
        w = [0.0] * (k + 1)
        for _ in range(400):  # gradyan inişi + L2
            g = [0.0] * (k + 1)
            for z, t in zip(Z, y):
                s = w[0] + sum(wj * zj for wj, zj in zip(w[1:], z))
                e = 1 / (1 + math.exp(-max(-30, min(30, s)))) - t
                g[0] += e
                for j in range(k):
                    g[j + 1] += e * z[j]
            for j in range(k + 1):
                w[j] -= 0.1 * (g[j] / len(Z) + (0.01 * w[j] if j else 0))
        self.w, self.n = w, len(X)

    def prob(self, r) -> float | None:
        if self.w is None:
            return None
        x = _feat(r)
        if not x:
            return None
        s = self.w[0] + sum(wj * (xj - m) / sd for wj, xj, m, sd in zip(self.w[1:], x, self.mu, self.sd))
        return 1 / (1 + math.exp(-max(-30, min(30, s))))
