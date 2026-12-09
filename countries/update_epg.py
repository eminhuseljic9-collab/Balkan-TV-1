import requests
import xml.etree.ElementTree as ET
from pathlib import Path

SOURCES = {
    "Albania": "https://iptv-org.github.io/epg/guides/al.xml",
    "Bosnia": "https://iptv-org.github.io/epg/guides/ba.xml",
    "Croatia": "https://iptv-org.github.io/epg/guides/hr.xml",
    "Montenegro": "https://iptv-org.github.io/epg/guides/me.xml",
    "North Macedonia": "https://iptv-org.github.io/epg/guides/mk.xml",
    "Serbia": "https://iptv-org.github.io/epg/guides/rs.xml",
    "Slovenia": "https://iptv-org.github.io/epg/guides/si.xml",
    "Kosovo": "https://iptv-org.github.io/epg/guides/xk.xml",
}

root = ET.Element("tv", attrib={"source-info-name": "Balkan TV"})

channels = set()
programmes = set()

for country, url in SOURCES.items():
    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()

        guide = ET.fromstring(response.content)

        for channel in guide.findall("channel"):
            channel_id = channel.get("id")
            if channel_id and channel_id not in channels:
                root.append(channel)
                channels.add(channel_id)

        for programme in guide.findall("programme"):
            key = (
                programme.get("channel"),
                programme.get("start"),
                programme.get("stop")
            )
            if key not in programmes:
                root.append(programme)
                programmes.add(key)

        print(f"OK: {country}")

    except Exception as error:
        print(f"ERROR: {country}: {error}")

ET.indent(root, space="  ")

output = Path("epg.xml")
ET.ElementTree(root).write(
    output,
    encoding="utf-8",
    xml_declaration=True
)

print(f"EPG saved: {output}")
print(f"Channels: {len(channels)}")
print(f"Programmes: {len(programmes)}")
