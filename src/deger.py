"""Hatalı oran avı (sanal): çok sayıda sitenin maç öncesi oranlarını karşılaştırır.

Yöntem (Kaunitz ve ark. 2017): şirketlerin marjı temizlenmiş ortak görüşü "adil oran" sayılır; bir oran
bunun belirgin üstündeyse sanal olarak 100 TL oynanır. Adil oran, en iyi oranı veren site hariç hesaplanır.
Başarı ölçüsü yalnız kâr değil: maç başlarken adil orana göre hâlâ avantajlı mıydık (kapanış değeri).
Site adı mesajda yazılmaz ve kasaya karışmaz; ayrı defter: data/deger.csv
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import os
import statistics
import threading
import time

from main import API_KEY, DATA, DETAY_MARK, TZ, Api, log, notify

DOSYA = DATA / "deger.csv"
DURUM = DATA / "kontrol" / "deger_durum.json"
MIN_DEGER = float(os.environ.get("DEGER_MIN", "0.03"))   # adil orana göre en az avantaj
MAX_DEGER = 0.20                                         # üstü büyük ihtimalle veri hatası
MIN_ORAN, MAX_ORAN = 1.30, 6.0
MIN_SITE = 5                                             # en iyi site hariç en az bu kadar site
ARALIK = 5400                                            # tarama aralığı (sn)
UFUK = 12 * 3600                                         # en çok bu kadar sonra başlayacak maçlar
KAPANIS_DK = 25                                          # başlamaya bu kadar kala kapanış oranı alınır
PAY = 100
ALAN = ["id", "tarih", "fixture_id", "mac", "lig", "baslama", "pazar", "secim", "oran", "adil", "deger", "site",
        "site_say", "alindi", "kapanis_adil", "kapanis_deger", "sonuc", "skor", "kar"]
PAZAR = {"ms": ("Match Winner", ["Home", "Draw", "Away"], ["Maç sonucu 1", "Beraberlik", "Maç sonucu 2"]),
         "au": ("Goals Over/Under", ["Over 2.5", "Under 2.5"], ["2.5 ÜST", "2.5 ALT"]),
         "kg": ("Both Teams Score", ["Yes", "No"], ["KG VAR", "KG YOK"])}
_kilit = threading.Lock()


def adil(oranlar) -> list[float]:
    """Marjı güç yöntemiyle temizle: olasılıkların toplamı 1 olur."""
    lo, hi = 0.5, 4.0
    for _ in range(45):
        k = (lo + hi) / 2
        if sum((1 / o) ** k for o in oranlar) > 1:
            lo = k
        else:
            hi = k
    return [(1 / o) ** k for o in oranlar]


def pazarlar(item) -> dict:
    """{pazar: {site: [oranlar]}}"""
    out: dict = {}
    for b in item.get("bookmakers") or []:
        for m in b.get("bets") or []:
            for key, (ad, degerler, _) in PAZAR.items():
                if m.get("name") != ad:
                    continue
                try:
                    v = {str(z["value"]): float(z["odd"]) for z in m.get("values") or []}
                    o = [v[d] for d in degerler]
                except (KeyError, TypeError, ValueError):
                    continue
                if min(o) > 1.0:
                    out.setdefault(key, {})[b.get("name")] = o
    return out


def ortak(siteler: dict, haric: str | None = None) -> tuple[list[float] | None, int]:
    fs = [adil(o) for s, o in siteler.items() if s != haric]
    if len(fs) < MIN_SITE:
        return None, len(fs)
    c = [statistics.median(z) for z in zip(*fs)]
    t = sum(c)
    return [x / t for x in c], len(fs)


def adaylar(item) -> list[dict]:
    out = []
    for key, siteler in pazarlar(item).items():
        for i in range(len(PAZAR[key][1])):
            site = max(siteler, key=lambda s: siteler[s][i])
            o = siteler[site][i]
            if not MIN_ORAN <= o <= MAX_ORAN:
                continue
            c, n = ortak(siteler, site)
            if c is None:
                continue
            d = o * c[i] - 1
            if MIN_DEGER <= d <= MAX_DEGER:
                out.append({"pazar": key, "secim": i, "oran": o, "adil": round(1 / c[i], 3), "deger": round(d, 4),
                            "site": site, "site_say": n})
    return out


def tuttu(pazar: str, i: int, h: int, a: int) -> bool:
    if pazar == "ms":
        return i == (0 if h > a else 1 if h == a else 2)
    if pazar == "au":
        return (h + a > 2) == (i == 0)
    return (h > 0 and a > 0) == (i == 0)


# ---------------------------------------------------------------- dosya
def oku() -> list[dict]:
    if not DOSYA.exists():
        return []
    with open(DOSYA, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def yaz(rows):
    tmp = DOSYA.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ALAN, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, DOSYA)


def _durum() -> dict:
    try:
        return json.loads(DURUM.read_text())
    except (OSError, ValueError):
        return {}


def _durum_yaz(d):
    DURUM.parent.mkdir(parents=True, exist_ok=True)
    DURUM.write_text(json.dumps(d, ensure_ascii=False))


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------- adımlar
def tara(api, rows) -> list[dict]:
    now = dt.datetime.now(TZ)
    gunler = [now.date()] + ([now.date() + dt.timedelta(days=1)] if now.hour >= 12 else [])
    var = {r["fixture_id"] for r in rows}
    yeni = []
    for g in gunler:
        fx = {f["fixture"]["id"]: f for f in api.get("fixtures", date=g.isoformat(), timezone="Europe/Istanbul")}
        sayfa, toplam = 1, 1
        while sayfa <= toplam and sayfa <= 120:
            r = api.s.get("https://v3.football.api-sports.io/odds", timeout=40,
                          params={"date": g.isoformat(), "timezone": "Europe/Istanbul", "page": sayfa})
            api.used += 1
            if r.status_code == 429:
                time.sleep(10)
                continue
            js = r.json()
            if js.get("errors"):
                log("Değer taraması API hatası:", js["errors"])
                return yeni
            toplam = (js.get("paging") or {}).get("total") or 1
            sayfa += 1
            for it in js.get("response") or []:
                f = fx.get(it["fixture"]["id"])
                if not f or f["fixture"]["status"]["short"] != "NS" or str(f["fixture"]["id"]) in var:
                    continue
                ts = f["fixture"]["timestamp"]
                if not 600 <= ts - time.time() <= UFUK:
                    continue
                ad = adaylar(it)
                if not ad:
                    continue
                a = max(ad, key=lambda x: x["deger"])  # maç başına tek bahis
                fid = str(f["fixture"]["id"])
                var.add(fid)
                yeni.append({"id": f"{fid}-{a['pazar']}-{a['secim']}", "tarih": now.date().isoformat(),
                             "fixture_id": fid, "mac": f"{f['teams']['home']['name']} - {f['teams']['away']['name']}",
                             "lig": f"{f['league']['country']} - {f['league']['name']}", "baslama": ts, **a,
                             "alindi": now.isoformat(timespec="minutes"), "sonuc": "bekliyor"})
            time.sleep(0.4)  # canlı takibin dakikalık istek hakkını yeme
    return yeni


def kapanis(api, rows) -> bool:
    """Maç başlamadan hemen önceki ortak görüşe göre aldığımız oran hâlâ değerli mi?"""
    deg = False
    for r in rows:
        kalan = float(r["baslama"]) - time.time()
        if r["sonuc"] != "bekliyor" or not 0 < kalan < KAPANIS_DK * 60 or r.get("kapanis_adil"):
            continue
        resp = api.get("odds", fixture=r["fixture_id"])
        if not resp:
            continue
        c, _ = ortak(pazarlar(resp[0]).get(r["pazar"], {}), r["site"])
        if c:
            p = c[int(r["secim"])]
            r["kapanis_adil"], r["kapanis_deger"] = round(1 / p, 3), round(float(r["oran"]) * p - 1, 4)
            deg = True
    return deg


def sonuclandir(api, rows) -> bool:
    acik = [r for r in rows if r["sonuc"] == "bekliyor" and time.time() - float(r["baslama"]) > 6900]
    deg = False
    for i in range(0, len(acik), 20):
        grup = acik[i:i + 20]
        res = {str(f["fixture"]["id"]): f for f in api.get("fixtures", ids="-".join(r["fixture_id"] for r in grup))}
        for r in grup:
            f = res.get(r["fixture_id"])
            st = f["fixture"]["status"]["short"] if f else ""
            s = (f["score"].get("fulltime") or {}) if f else {}
            if st in ("FT", "AET", "PEN") and s.get("home") is not None:
                ok = tuttu(r["pazar"], int(r["secim"]), s["home"], s["away"])
                r.update(sonuc="isabet" if ok else "ıska", skor=f"{s['home']}-{s['away']}",
                         kar=round((float(r["oran"]) - 1) * PAY) if ok else -PAY)
                deg = True
            elif st in ("CANC", "ABD", "AWD", "WO", "PST") or time.time() - float(r["baslama"]) > 2 * 86400:
                r.update(sonuc="iptal", kar=0)
                deg = True
    return deg


def ozet(rows) -> list[str]:
    b = [r for r in rows if r["sonuc"] in ("isabet", "ıska")]
    if not b:
        return []
    w, k = sum(r["sonuc"] == "isabet" for r in b), sum(_f(r["kar"]) or 0 for r in b)
    L = [f"{len(b)} bahis: ✅ {w} tuttu • ❌ {len(b) - w} yattı",
         f"💰 Her birine {PAY} TL ile: {k:+.0f} TL (100 TL'de {100 * k / (PAY * len(b)):+.1f} TL)"]
    kd = [_f(r.get("kapanis_deger")) for r in b]
    kd = [x for x in kd if x is not None]
    if kd:
        L.append(f"🎯 Maç başlarken kalan avantaj: ortalama %{100 * sum(kd) / len(kd):+.1f} ({len(kd)} bahiste ölçüldü)")
    return L


def mesaj(yeni) -> str:
    L = []
    for r in yeni[:10]:
        s = dt.datetime.fromtimestamp(float(r["baslama"]), TZ).strftime("%H:%M")
        L += [f"⚽ {r['mac']} ({s})", f"🎯 {PAZAR[r['pazar']][2][int(r['secim'])]} • 💰 {float(r['oran']):.2f} "
              f"(olması gereken {float(r['adil']):.2f})", ""]
    if len(yeni) > 10:
        L += [f"+{len(yeni) - 10} bahis daha deftere yazıldı.", ""]
    L += ["🧪 Sanal deneme: iddaa'da bu oranlar yok, gerçek parayla oynamak için değildir.", DETAY_MARK,
          "Oran, diğer sitelerin ortak görüşüne göre yüksek kalmış. Her bahse sanal 100 TL yazılır; kasaya karışmaz.",
          ""] + [f"• {r['mac']}: {r['lig']}, avantaj %{100 * float(r['deger']):.1f}, {r['site_say']} site karşılaştırıldı"
                 for r in yeni[:10]]
    return "\n".join(L)


def gunluk(rows, d) -> bool:
    now = dt.datetime.now(TZ)
    dun = (now.date() - dt.timedelta(days=1)).isoformat()
    if now.hour < 10 or d.get("ozet") == dun:
        return False
    d["ozet"] = dun
    g = ozet([r for r in rows if r["tarih"] == dun])
    if g:
        notify("🔍 HATALI ORAN AVI — DÜN", "\n".join(g + ["", "📒 Başından beri:"] + ozet(rows)
               + ["", "🧪 Sanal. Karar için en az 300 bahis gerekli."]), priority=3, tags=["mag"])
    return True


def _calis():
    if not _kilit.acquire(blocking=False):
        return
    try:
        api, rows, d = Api(API_KEY), oku(), _durum()
        for ad, fn in (("kapanış", kapanis), ("sonuç", sonuclandir)):
            try:
                if fn(api, rows):
                    yaz(rows)
            except Exception as e:
                log(f"Hatalı oran avı {ad} hatası:", repr(e))
        if time.time() - (d.get("tarama") or 0) >= ARALIK:
            yeni = tara(api, rows)
            d["tarama"] = time.time()
            if yeni:
                yaz(rows + yeni)
                rows += yeni
            _durum_yaz(d)
            log(f"Hatalı oran avı: {len(yeni)} yeni bahis, {api.used} istek")
            if yeni:
                notify(f"🔍 HATALI ORAN AVI: {len(yeni)} bahis", mesaj(yeni), priority=3, tags=["mag"])
        if gunluk(rows, d):
            _durum_yaz(d)
    except Exception as e:
        log("Hatalı oran avı hatası:", repr(e))
    finally:
        _kilit.release()


def tick():
    """Canlı takibi bekletmemek için arka planda çalışır."""
    threading.Thread(target=_calis, daemon=True).start()
