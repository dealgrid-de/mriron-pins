# -*- coding: utf-8 -*-
"""Foto-Szenen Januar 2027: Lernjobs und Freebies auf dem Tisch (andere Fotos als im Dezember)."""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import creative as C, szene as S, mats, ja_ig
L, F = mats.L, C.FARBE
T = mats.T
done_ig = {x["link"] for x in ja_ig.X}
SKIP = ("Halloween", "Weihnacht", "9. November", "Black Friday", "Menschenrechte", "St. Martin", "Cyber")


def kl(m):
    return mats.kl(m)


def title_lj(m):
    t = mats.core(m); f = m["fach"]; k = "" if "Klasse" in t else kl(m)
    tail = "mit Lösungen" if m.get("loesungen") else "fertig zum Ausdrucken"
    s = f"{t} – Lernjob {f} {k} {tail}" if f != "Fächerübergreifend" else f"{t} – Lernjob {k} {tail}"
    s = re.sub(r"\s+", " ", s).replace(" :", ":")
    return s if len(s) <= 100 else T.cut(s, 99)


def title_free(m):
    t = mats.core(m); f = m["fach"]; k = "" if "Klasse" in t else kl(m)
    s = f"Kostenloses Arbeitsblatt: {t} – {f} {k}".replace(" Fächerübergreifend", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= 100 else T.cut(s, 99)


lj = [m for m in L.values() if m["typ"] == "lernjob" and m["id"] not in mats.foto_ids and m["url"] not in done_ig and m["id"] != "2347304"]
lj.sort(key=lambda m: (not m.get("meta"), -float(m.get("price") or 0)))
fr = [m for m in L.values() if m["typ"] == "gratis" and m["url"] not in done_ig and not any(s in m["title"] for s in SKIP)]
# Freebies, die im Dezember schon als Freebie-Karte liefen, zuerst nach hinten
fr.sort(key=lambda m: m["id"] in mats.free_ids)

ORDER = mats.ORDER
J = []
for i, m in enumerate(lj[:64]):
    J.append(dict(kind="foto", m=m, photo=ORDER[(i + 4) % len(ORDER)]))
for i, m in enumerate(fr[:48]):
    J.append(dict(kind="gfoto", m=m, photo=ORDER[(i + 7) % len(ORDER)]))
for i, m in enumerate(lj[64:74]):
    J.append(dict(kind="foto", m=m, photo=ORDER[(i + 2) % len(ORDER)]))
for i, m in enumerate(fr[48:54]):
    J.append(dict(kind="gfoto", m=m, photo=ORDER[(i + 3) % len(ORDER)]))


def build(j, outdir):
    m = j["m"]; col = F.get(m["fach"], C.NAVY)
    fx, pl = mats.PRESETS[j["photo"]]
    sp = os.path.join(outdir, f"sz_{m['id']}.jpg")
    img = S.fit(os.path.join(HERE, "fotos", j["photo"] + ".jpg"), 1000, 1050, fx=fx)
    img = S.place(img, m["cover"], pl["quad"], **{k: v for k, v in pl.items() if k != "quad"})
    S.save(S.grain(img), sp)
    c = col if (m["fach"] != "Deutsch" or j["photo"] != "orange_note") else C.NAVY
    if j["kind"] == "foto":
        h, st = mats.head_sticker(m)
        st = st.strip().rstrip("·").strip()
        return C.photo(mats.pill(m), h, sp, c, st)
    h = mats.core(m).split(" – ")[0].strip()
    return C.photo(mats.pill(m), h, sp, c, "Kostenlos", cta="Kostenlos auf eduki")


def meta(j):
    m = j["m"]
    if j["kind"] == "foto":
        return dict(title=title_lj(m), desc=mats.desc(m, "foto"), board=mats.B.board_for(m, "A"))
    return dict(title=title_free(m), desc=mats.desc(m, "freebie"), board="Kostenlose Arbeitsblätter")
