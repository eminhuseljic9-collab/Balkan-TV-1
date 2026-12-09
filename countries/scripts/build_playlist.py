from urllib.request import urlopen, Request
from pathlib import Path

countries = {
    "ba": "Bosna i Hercegovina",
    "hr": "Hrvatska",
    "rs": "Srbija",
    "me": "Crna Gora",
    "si": "Slovenija",
    "mk": "Sjeverna Makedonija",
    "al": "Albanija",
    "xk": "Kosovo",
    "bg": "Bugarska",
    "ro": "Rumunija",
    "gr": "Grčka"
}

playlist = [
    "#EXTM3U",
    "# Balkan TV - Cijeli Balkan",
    ""
]

total = 0

for code, country in countries.items():
    url = f"https://iptv-org.github.io/iptv/countries/{code}.m3u"
    try:
        req = Request(url, headers={"User-Agent": "Balkan-TV"})
        data = urlopen(req, timeout=30).read().decode("utf-8-sig")

        playlist.append(f"# {country}")

        for line in data.splitlines():
            line = line.strip()
            if line and line.upper() != "#EXTM3U":
                playlist.append(line)
                if line.startswith(("http://", "https://")):
                    total += 1

        playlist.append("")
        print(country, "OK")

    except Exception as error:
        print(country, "GREŠKA:", error)

if total == 0:
    raise SystemExit("Nema preuzetih kanala.")

Path("playlist.m3u").write_text(
    "\n".join(playlist) + "\n",
    encoding="utf-8"
)

print("BALKAN TV GOTOV!")
print("Ukupno streamova:", total)
