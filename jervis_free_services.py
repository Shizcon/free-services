"""Jervis/Shizcon system ke liye free services search.
Use: python jervis_free_services.py email
     python jervis_free_services.py hosting --curated
Data: services.json (isi folder mein, ya GitHub Pages se khud download ho jayega)
"""
import json, sys, pathlib, urllib.request

DATA_URL = "https://shizcon.github.io/free-services/services.json"

def load():
    local = pathlib.Path(__file__).with_name("services.json")
    if local.exists():
        return json.loads(local.read_text(encoding="utf-8"))
    with urllib.request.urlopen(DATA_URL, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

def search(word, curated_only=False):
    data = load(); word = word.lower(); results = []
    for cat in data["categories"]:
        for s in cat["services"]:
            if curated_only and not s.get("fayaz_curated"):
                continue
            hay = (cat["category"] + " " + s["name"] + " " + s["description"]).lower()
            if word in hay:
                results.append((cat["category"], s))
    return results

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--curated"]
    if not args:
        print("Use: python jervis_free_services.py <word> [--curated]"); raise SystemExit
    for category, s in search(" ".join(args), "--curated" in sys.argv):
        mark = " *Fayaz ke kaam ki*" if s.get("fayaz_curated") else ""
        print(f"[{category}] {s['name']}{mark}\n  {s['url']}\n  {s['description'][:180]}")
