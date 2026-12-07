import sys, os, csv, shutil, datetime as dt, collections, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ja_arts, ja_ig, ja_mats
REPO = "/home/claude/mriron-pins"; R = "https://raw.githubusercontent.com/dealgrid-de/mriron-pins/main/pins/"
P = f"{REPO}/csv/QUEUE_GESAMT.csv"
DRY = "--dry" in sys.argv
rows = list(csv.reader(open(P, encoding="utf-8"))); h, rows = rows[0], rows[1:]
seen = set(r[0] for r in rows)

HALB = {"i_niveau", "im2347304", "i_fehler", "ja_gm1", "ja_rs1", "ja_sch2"}
NEU = {"im2366382"}
X = []
for a in ja_arts.A:
    X.append(dict(kind="art", K="A", img=f"{HERE}/ja/art/{a['slug']}.jpg", tag=a["slug"], title=a["title"], board=a["board"], desc=a["desc"], link=a["url"], kw=a["kw"], jan=a["jan"]))
for x in ja_ig.X:
    X.append(dict(kind="ig", K="I", img=f"{HERE}/ja/ig/{x['tag']}.jpg", tag=x["tag"], title=x["title"], board=x["board"], desc=x["desc"], link=x["link"], kw=x["kw"], jan=x["jan"]))
for i, j in enumerate(ja_mats.J):
    m = j["m"]; mt = ja_mats.meta(j)
    X.append(dict(kind=j["kind"], K="F" if j["kind"] == "foto" else "G", img=f"{HERE}/ja/mat/{i:03d}_{j['kind']}_{m['id']}.jpg", tag=m["id"], title=mt["title"], board=mt["board"],
                  desc=mt["desc"], link=m["url"], kw=ja_ig.kwj(m), jan=False))
for x in X:
    assert os.path.exists(x["img"]), x["img"]
    x["earliest"] = dt.date(2027, 1, 18) if x["tag"] in HALB else dt.date(2027, 1, 1)
    x["latest"] = dt.date(2027, 1, 31) if x["kind"] in ("foto", "gfoto") or x["tag"] in HALB else dt.date(2027, 2, 10)
    t = x["title"]; k = 2
    while x["title"] in seen:
        x["title"] = t[:88] + f" ({k})"; k += 1
    seen.add(x["title"])
    assert len(x["title"]) <= 100

# Reihenfolge: Neues Jahr, dann Januar-Themen, dann Mischung
Q = {k: [x for x in X if x["kind"] == k and not x["jan"] and x["tag"] not in NEU] for k in ["art", "ig", "foto", "gfoto"]}
pat = ["art", "ig", "foto", "gfoto", "art", "foto", "ig", "gfoto", "art", "foto"]
mix = []
while any(Q.values()):
    for k in pat:
        if Q[k]: mix.append(Q[k].pop(0))
jan = [x for x in X if x["jan"] and x["tag"] not in NEU]
# Januar-Themen gleichmäßig in die Mischung streuen (jeder 3. Platz)
pool = [x for x in X if x["tag"] in NEU]
while jan or mix:
    if jan: pool.append(jan.pop(0))
    for _ in range(2):
        if mix: pool.append(mix.pop(0))

SLOTS = ['05:30', '07:00', '07:30', '09:15', '10:00', '11:45', '13:15', '14:30', '18:45', '20:30']
last = collections.defaultdict(list)
for r in rows: last[r[5]].append(dt.date.fromisoformat(r[6][:10]))
taken = set(r[6][:16] for r in rows); perday = collections.Counter(r[6][:10] for r in rows)
ok = lambda x, d: x["earliest"] <= d <= x["latest"] and all(abs((d - y).days) >= 10 for y in last[x["link"]])
day = dt.date(2027, 1, 7); END = dt.date(2027, 2, 10); nr = 731; new = []
while pool and day <= END:
    for s in SLOTS:
        if perday[day.isoformat()] >= 10 or not pool: break
        t = f"{day.isoformat()}T{s}"
        if t in taken: continue
        for i, x in enumerate(pool):
            if ok(x, day):
                x = pool.pop(i); last[x["link"]].append(day); taken.add(t); perday[day.isoformat()] += 1
                fn = f"{nr}_{x['tag'].replace('ja_', '').replace('i_', '')}_{x['K']}.jpg"
                if not DRY: shutil.copy(x["img"], f"{REPO}/pins/{fn}")
                new.append([x["title"], R + fn, x["board"], "", x["desc"], x["link"], t + ":00", x["kw"]]); nr += 1; break
    day += dt.timedelta(days=1)
if not DRY:
    rows = sorted(rows + new, key=lambda r: r[6])
    w = csv.writer(open(P, 'w', encoding='utf-8', newline='')); w.writerow(h); w.writerows(rows)
c = collections.Counter(x[6][:10] for x in new)
print(len(new), "eingeplant, Rest", len(pool), collections.Counter(x["kind"] for x in pool))
print("Tage <10:", [(d, perday[d]) for d in sorted(perday) if "2027-01-07" <= d <= "2027-02-10" and perday[d] < 10])
print(collections.Counter(x[1].rsplit('_', 1)[1][0] for x in new))
