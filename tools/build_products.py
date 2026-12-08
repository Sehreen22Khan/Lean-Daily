#!/usr/bin/env python3
"""Build the app's offline product lists from Open Food Facts.

    python3 tools/build_products.py           # every country below
    python3 tools/build_products.py ca us     # just these

    pk  products.json      every product tagged as sold in Pakistan
    ca  products-ca.json   up to 5,000 of the products scanned most in Canada
    us  products-us.json   the same for the USA
    in  products-in.json   the same for India

Run it again any time to pick up new products. The app downloads only the
countries picked in Settings › Packaged products; its online search covers
every product in Open Food Facts, in every country.

Data: Open Food Facts contributors, https://openfoodfacts.org, under the
Open Database License (ODbL). The product lists are derived databases and are
also available under the ODbL.
"""
import json, math, re, sys, time, unicodedata, urllib.parse, urllib.request
from datetime import date

API = "https://search.openfoodfacts.org/search"   # Open Food Facts search service
FIELDS = "code,product_name,product_name_en,brands,nutriments,serving_size,serving_quantity"
UA = "LeanDaily-product-list/1.0"
LIMIT = 5000   # products kept per country (Pakistan has fewer, so it keeps them all)

COUNTRIES = {   # code: (name, Open Food Facts country, file, how to pick)
    "pk": ("Pakistan", "en:pakistan", "products.json", "all"),
    "ca": ("Canada", "en:canada", "products-ca.json", "popular"),
    "us": ("USA", "en:united-states", "products-us.json", "popular"),
    "in": ("India", "en:india", "products-in.json", "popular"),
}

# Not for this app: alcohol, pork and baby foods, wherever Open Food Facts knows it...
EXCLUDE = "".join(f" AND NOT {x}" for x in [
    'categories:"en:alcoholic-beverages"', 'categories:"en:pork"', 'categories:"en:baby-foods"', 'categories:"en:baby-milks"',
    'ingredients_tags:"en:pork"', 'ingredients_tags:"en:pork-fat"', 'ingredients_tags:"en:lard"', 'ingredients_tags:"en:bacon"',
    'ingredients_tags:"en:ham"', 'ingredients_tags:"en:pork-gelatin"', 'ingredients_tags:"en:alcohol"', 'ingredients_tags:"en:wine"',
    'ingredients_tags:"en:beer"'])
# ...and by name, since many products have no categories or ingredients yet. Root beer, ginger ale and
# baby spinach are fine; "chicken salami" and "beef pepperoni" are too.
SOFT = re.compile(r"\b(root|ginger|birch) (beer|ale)s?\b", re.I)
ALCOHOL_BABY = re.compile(r"\b(beers?|lager|ales?|stout|ipa|whisk(?:e)?y|vodka|rum|gin|wines?|vin|bi[eè]re|brandy|cognac|tequila|liqueur|liquor|soju|"
                          r"brewer(?:y|ys|ies)|brewing|alcohol(?:ic)?|hennes+y|jameson|smirnoff|bacardi|absolut|budweiser|bud light|heineken|"
                          r"carlsberg|tuborg|kingfisher|guinness|coors|molson|labatt|stella artois|corona extra|white claw|johnnie walker|"
                          r"jack daniel'?s|jim beam|captain morgan|old monk|royal stag|blenders pride|imperial blue|mcdowell'?s|magic moments|"
                          r"officer'?s choice|infants?|baby (?:food|cereal|formula|milk|snacks?|puffs)|toddler|"
                          r"(?:infant|baby|follow[- ]on|growing[- ]up) (?:formula|milk)|bf ?[1-3]|chilmil|lactogen|similac|enfamil|"
                          r"cerelac|gerber|aptamil|nestogen|isomil|farex)\b", re.I)
PORK = re.compile(r"\b(pork|porc|bacon|hams?|jambon|jam[oó]n|lard|lardons|prosciutto|pancetta|spam|gammon|chicharr[oó]n(?:es)?|carnitas)\b", re.I)
PORKISH = re.compile(r"\b(pepperoni|salami|chorizo|bratwurst|kielbasa|saucisson)\b", re.I)
NOT_PORK = re.compile(r"\b(chicken|beef|turkey|halal|mutton|lamb|vegan|vegetarian|veggie|plant[- ]based|meatless|meat[- ]free)\b", re.I)

JUNK = re.compile(r"qwert|asdf|zxcv|\b(test(ing)?|dummy|sample|unknown|n/a|none|null)\b", re.I)   # test entries, not real products

def not_for_us(text):
    t = SOFT.sub(r"\1 soda", text)
    return bool(ALCOHOL_BABY.search(t) or PORK.search(t) or (PORKISH.search(t) and not NOT_PORK.search(t)))

def fetch(q, page, size=100):
    params = {"q": q, "fields": FIELDS, "page_size": size, "page": page, "sort_by": "-unique_scans_n"}
    req = urllib.request.Request(f"{API}?{urllib.parse.urlencode(params)}", headers={"User-Agent": UA})
    for attempt in range(7):   # the server is busy at times: back off and try again
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except Exception as e:
            wait = min(240, 15 * 2 ** attempt)
            print(f"  page {page} failed ({e}), trying again in {wait}s", file=sys.stderr, flush=True); time.sleep(wait)
    raise SystemExit(f"could not fetch page {page} of {q}")

def num(v):
    try:
        v = float(str(v).replace(",", "."))
        return v if v == v else None
    except (TypeError, ValueError):
        return None

def tidy(s):
    s = re.sub(r"[®™©]", "", (s or "").replace("_", " "))
    s = re.sub(r"\s+", " ", s).strip(" -,.;")
    if s and s == s.lower(): s = " ".join(w[:1].upper() + w[1:] for w in s.split(" "))
    return s

# "CANADA DRY GINGER ALE" reads better as "Canada Dry Ginger Ale"; KFC, BBQ and UHT stay as they are
ACRONYMS = {"UHT", "BBQ", "IPA", "USA", "UK", "DHA", "EPA", "MCT", "KFC", "GMO", "BLT", "PB", "XL", "XXL", "ORS", "OJ", "BPA", "RTD", "HP", "ABC", "CBD", "NY"}
SMALL = {"a", "an", "and", "or", "of", "in", "on", "with", "the", "for", "to", "n", "de", "du", "la", "le", "les", "et", "au", "aux", "en", "avec", "à", "alla", "al"}

def plain(w): return unicodedata.normalize("NFD", w).encode("ascii", "ignore").decode()

def fixcase(s):
    words = s.split(" ")
    shout = lambda w: w == w.upper() and w != w.lower()
    if sum(1 for w in words if shout(w) and len(re.sub(r"[^A-Za-z]", "", plain(w))) >= 2) < 2: return s
    out = []
    for i, w in enumerate(words):
        core = re.sub(r"[^A-Z]", "", plain(w).upper())
        if not shout(w) or "&" in w or re.search(r"\d", w) or core in ACRONYMS or not re.search(r"[AEIOUY]", core): out.append(w)
        elif i and w.lower() in SMALL: out.append(w.lower())
        else: out.append(re.sub(r"(^|[-/(\"'])([^\W\d_])", lambda m: m.group(1) + m.group(2).upper() if m.group(1) != "'" else m.group(0), w.lower()))
    return " ".join(out)

VAGUE = set("original classic regular plain light lite mild hot spicy sweet salted unsalted natural organic fresh new now wavy family value mix "
            "assorted flavour flavor flavoured flavored product products food foods snack snacks drink drinks beverage item premium special".split())

# "0.667 cup (170 g)" reads better as "2/3 cup (170 g)", and "1 serving (499.792 g)" as "1 serving (500 g)"
FRACTIONS = [(1 / 8, "1/8"), (1 / 4, "1/4"), (1 / 3, "1/3"), (1 / 2, "1/2"), (2 / 3, "2/3"), (3 / 4, "3/4")]

def tidy_unit(u):
    u = re.sub(r"\s+", " ", u).strip()
    u = re.sub(r"\(\s+", "(", re.sub(r"\s+\)", ")", re.sub(r"(\S)\(", r"\1 (", u)))
    def number(m):
        t = m.group(0); x = float(t)
        for f, txt in FRACTIONS:
            if x < 1 and abs(x - f) < 0.01: return txt
        if x == int(x): return str(int(x))
        if len(t.split(".")[1]) == 1: return t
        return f"{x:.1f}".rstrip("0").rstrip(".") if x < 10 else str(int(x + 0.5))
    return re.sub(r"\d+\.\d+", number, u)[:28]

COMPANY = re.compile(r"[\s,]+\(?(?:pvt|ltd|limited|inc|llc|corp|corporation|co|plc|gmbh)\.?\)?$", re.I)   # "Millac Foods (Pvt.) Ltd"

def company(s):
    while True:
        t = COMPANY.sub("", s)
        if t == s: return s
        s = t

def item(p):
    name = tidy(p.get("product_name_en") or p.get("product_name"))
    if not name or len(name) < 2 or not re.search(r"[A-Za-z]", name) or JUNK.search(name): return None   # needs a real name you can type
    b = p.get("brands") or ""
    b = (b[0] if b else "") if isinstance(b, list) else b.split(",")[0]
    brand = company(tidy(re.sub(r"^[a-z]{2}:", "", b)))
    if not_for_us(f"{brand} {name}"): return None   # together, so "Halal Choice" + "Pepperoni" is fine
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
        unit = tidy_unit(str(p.get("serving_size") or f"{sq:g} g"))
    else:
        sq = 100
    def per(key):
        v = num(n.get(key)); return None if v is None else round(v * sq / 100, 1)
    flat = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    branded = bool(brand) and ("-" not in brand or flat(brand) in flat(name))
    full = fixcase(name if not brand or flat(brand) in flat(name) or "-" in brand else f"{brand} {name}")
    if not branded and " " not in full and (full.lower() in VAGUE or len(full) < 3 or not re.search(r"[aeiouy]", full.lower())):
        return None   # "Original" or "Classic" on its own says nothing
    if JUNK.search(full): return None   # a test brand
    return {"code": p.get("code") or "", "name": full[:60], "unit": unit, "g": round(sq, 1), "k100": round(k100, 1),
            "kcal": round(k100 * sq / 100), "p": per("proteins_100g"), "c": per("carbohydrates_100g"), "f": per("fat_100g")}

def latest_year(cc):
    for y in range(date.today().year, date.today().year - 3, -1):
        if (fetch(f'popularity_tags:"top-100-{cc}-scans-{y}"', 1, 1).get("count") or 0) > 0: return y
    raise SystemExit(f"no scan statistics for {cc}")

def queries(cc, where, how):
    """The searches to run, best first."""
    if how == "all":
        return [f'countries:"{where}"']
    y = latest_year(cc)
    tag = lambda size, year=y: f'popularity_tags:"top-{size}-{cc}-scans-{year}"'
    out, prev = [], None
    for size in (100, 500, 1000, 5000, 10000):   # most scanned in that country this year first...
        out.append(f'countries:"{where}" AND {tag(size)}' + (f" AND NOT {prev}" if prev else ""))
        prev = tag(size)
    out.append(f'countries:"{where}" AND {tag(10000, y - 1)} AND NOT {tag(10000)}')   # ...then last year's
    return out

def build(cc):
    country, where, out_file, how = COUNTRIES[cc]
    limit = LIMIT if how == "popular" else 10 ** 6
    seen, codes, items = set(), set(), []
    for q in queries(cc, where, how):
        page, pages = 1, 1
        while page <= pages and len(items) < limit:
            data = fetch(q + EXCLUDE, page)
            pages = min(100, math.ceil((data.get("count") or 0) / 100))
            for p in data.get("hits") or []:
                it = item(p)
                if not it or (it["code"] and it["code"] in codes): continue
                key = re.sub(r"[^a-z0-9]", "", plain(it["name"]).lower())   # one entry per product, whatever the pack size
                if key in seen: continue
                seen.add(key); codes.add(it["code"]); items.append(it)
                if len(items) >= limit: break
            print(f"  {country}: page {page}/{pages}, {len(items)} kept", flush=True)
            page += 1
            time.sleep(3)   # be gentle with the free service
    rows = [[i["name"], i["kcal"], i["unit"], i["p"], i["c"], i["f"], i["code"], i["k100"], i["g"]] for i in items]
    out = {"source": "Open Food Facts contributors (openfoodfacts.org), Open Database License (ODbL)", "country": country, "cc": cc,
           "updated": date.today().isoformat(), "fields": ["name", "kcal", "unit", "p", "c", "f", "code", "kcal_100g", "grams"], "items": rows}
    with open(out_file, "w", encoding="utf-8") as f: json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"wrote {out_file}: {len(rows)} products from {country}", flush=True)

def main():
    picked = [a.lower() for a in sys.argv[1:]] or list(COUNTRIES)
    bad = [a for a in picked if a not in COUNTRIES]
    if bad: raise SystemExit(f"unknown country {', '.join(bad)}; pick from {', '.join(COUNTRIES)}")
    for cc in picked: build(cc)

if __name__ == "__main__":
    main()
