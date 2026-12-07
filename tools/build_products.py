#!/usr/bin/env python3
"""Build products.json: packaged foods sold in Pakistan, from Open Food Facts.

Data: Open Food Facts contributors, https://openfoodfacts.org, under the
Open Database License (ODbL). products.json is a derived database and is
also available under the ODbL.

Run again any time to pick up newly added products:
    python3 tools/build_products.py
"""
import json, re, sys, time, urllib.parse, urllib.request
from datetime import date

API = "https://search.openfoodfacts.org/search"   # Open Food Facts search service
FIELDS = "code,product_name,product_name_en,brands,nutriments,serving_size,serving_quantity,product_quantity,quantity"
UA = "LeanDaily-product-list/1.0"
OUT = "products.json"

def fetch(page):
    q = urllib.parse.urlencode({"q": 'countries:"en:pakistan"', "fields": FIELDS, "page_size": 100, "page": page})
    req = urllib.request.Request(f"{API}?{q}", headers={"User-Agent": UA})
    for attempt in range(7):   # the server is busy at times: back off and try again
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except Exception as e:
            wait = min(240, 15 * 2 ** attempt)
            print(f"  page {page} failed ({e}), trying again in {wait}s", file=sys.stderr, flush=True); time.sleep(wait)
    raise SystemExit(f"could not fetch page {page}")

def num(v):
    try:
        v = float(str(v).replace(",", "."))
        return v if v == v else None
    except (TypeError, ValueError):
        return None

def tidy(s):
    s = re.sub(r"\s+", " ", (s or "").replace("_", " ")).strip(" -,.;")
    if s and s == s.lower(): s = " ".join(w[:1].upper() + w[1:] for w in s.split(" "))
    return s

# Not for this app: alcohol, pork, and baby foods
SKIP = re.compile(r"\b(beer|lager|ale|stout|whisk(?:e)?y|vodka|rum|gin|wine|brandy|liquor|brewer(?:y|ys|ies)|alcohol(?:ic)?|pork|bacon|ham|lard|infant|formula|baby|bf ?[1-3]|chilmil|lactogen|similac|cerelac)\b", re.I)

def item(p):
    name = tidy(p.get("product_name_en") or p.get("product_name"))
    if not name or len(name) < 2 or re.fullmatch(r"[\d\W]+", name): return None
    b = p.get("brands") or ""
    b = (b[0] if b else "") if isinstance(b, list) else b.split(",")[0]
    brand = tidy(re.sub(r"^[a-z]{2}:", "", b))
    if SKIP.search(name) or SKIP.search(brand): return None
    n = p.get("nutriments") or {}
    k100 = num(n.get("energy-kcal_100g"))
    if k100 is None and num(n.get("energy_100g")) is not None: k100 = num(n.get("energy_100g")) / 4.184
    if k100 is None or not (0 <= k100 <= 920): return None
    mp, mc, mf = num(n.get("proteins_100g")), num(n.get("carbohydrates_100g")), num(n.get("fat_100g"))
    if None not in (mp, mc, mf):
        est = 4 * mp + 4 * mc + 9 * mf
        if est > 0 and (k100 > est * 1.6 + 20 or k100 < est * 0.6 - 20): k100 = est   # the label calories look like a typo
    if k100 > 300 and re.search(r"\b(ketchup|sauce|juice|drink|water|soda|cola|squash|nectar|vinegar|soup)\b", name, re.I) and not re.search(r"powder|mix\b", name, re.I):
        k100 = k100 / 4.184   # watery foods over 300 kcal/100 g: the label number was kilojoules
    sq = num(p.get("serving_quantity"))
    unit = "100 g"
    if sq and 1 <= sq <= 500 and k100 * sq / 100 <= 900:   # a "serving" over 900 kcal is a whole pack: use 100 g
        unit = re.sub(r"\s+", " ", str(p.get("serving_size") or f"{sq:g} g")).strip()[:28]
        unit = re.sub(r"(\d+)\.0(?!\d)", r"\1", unit)
    else:
        sq = 100
    def per(key):
        v = num(n.get(key)); return None if v is None else round(v * sq / 100, 1)
    flat = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    full = name if not brand or flat(brand) in flat(name) or "-" in brand else f"{brand} {name}"
    return {"code": p.get("code") or "", "name": full[:60], "unit": unit, "g": round(sq, 1), "k100": round(k100, 1),
            "kcal": round(k100 * sq / 100), "p": per("proteins_100g"), "c": per("carbohydrates_100g"), "f": per("fat_100g")}

def main():
    first = fetch(1); total = first.get("count", 0); pages = (total + 99) // 100
    print(f"{total} products tagged Pakistan, {pages} pages")
    seen, items = set(), []
    for page in range(1, pages + 1):
        data = first if page == 1 else fetch(page)
        for p in data.get("hits") or data.get("products") or []:
            it = item(p)
            if not it: continue
            key = re.sub(r"[^a-z0-9]", "", it["name"].lower()) + "|" + it["unit"]
            if key in seen: continue
            seen.add(key); items.append(it)
        print(f"  page {page}/{pages}: {len(items)} kept", flush=True)
        if page < pages: time.sleep(4)   # be gentle with the free service
    rows = [[i["name"], i["kcal"], i["unit"], i["p"], i["c"], i["f"], i["code"], i["k100"], i["g"]] for i in items]
    out = {"source": "Open Food Facts contributors (openfoodfacts.org), Open Database License (ODbL)", "country": "Pakistan",
           "updated": date.today().isoformat(), "fields": ["name", "kcal", "unit", "p", "c", "f", "code", "kcal_100g", "grams"], "items": rows}
    with open(OUT, "w", encoding="utf-8") as f: json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"wrote {OUT}: {len(rows)} products")

if __name__ == "__main__":
    main()
