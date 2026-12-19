import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import re
import csv
import os
import time
from datetime import datetime

BASE = "https://news.google.com/rss/search?"   

QUERIES = {
    "TR_Ekonomi": ("ekonomi OR enflasyon", "tr", "TR", "TR:tr"),
    "DE_KI_Politik": ("Künstliche Intelligenz OR Wirtschaft", "de", "DE", "DE:de"),
    "UK_AI_Tech": ("Artificial Intelligence OR Regulation", "en-GB", "GB", "GB:en")
}

TRIGGER_WORDS = re.compile(r"\b(şok|kriz|alarm|çöküş|patladı|shock|crisis|collapse|surge|warning|krise|schock|absturz)\b", re.I)

zaman = datetime.now().strftime("%Y-%m-%d %H:%M")
dosya_var = os.path.exists("radar_kayitlari.csv")

with open("radar_kayitlari.csv", "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if not dosya_var:
        writer.writerow(["tarih_saat", "pazar", "toplam_baslik", "alarm_sayisi", "alarm_orani"])
    
    for market, (q, hl, gl, ceid) in QUERIES.items():
        params = urllib.parse.urlencode({"q": q, "hl": hl, "gl": gl, "ceid": ceid})
        req = urllib.request.Request(BASE + params, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
        xml_data = urllib.request.urlopen(req, timeout=15).read()
        root = ET.fromstring(xml_data)
        titles = [item.find("title").text for item in root.findall(".//item")[:25] if item.find("title") is not None]
        hits = sum(1 for t in titles if TRIGGER_WORDS.search(t))
        oran = round((hits / max(len(titles), 1)) * 100, 1)
        writer.writerow([zaman, market, len(titles), hits, oran])
        print(f"[{zaman}] {market}: %{oran} ({hits}/{len(titles)}) -> Kaydedildi!")
        time.sleep(4)
