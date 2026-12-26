#!/usr/bin/env python3
"""Fetch public RSS/press-release listings into a small, source-linked JSON feed."""
import json, re, time, urllib.request, urllib.error, xml.etree.ElementTree as ET
from html.parser import HTMLParser
from datetime import datetime, timezone
from pathlib import Path
from email.utils import parsedate_to_datetime

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"data/current-affairs.json"
UA="Mozilla/5.0 (compatible; OdishaPoliceAcademyBot/1.0; +https://github.com/shankardaleibio/odisha-police-academy)"
RSS_URL="https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=1"
CM_URL="https://cm.odisha.gov.in/en/media-library/press-release"

def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA})
    with urllib.request.urlopen(req,timeout=25) as res:return res.read()

def clean(s):
    s=re.sub(r"<[^>]+>"," ",s or "")
    return re.sub(r"\s+"," ",s).strip()

def parse_rss(raw):
    root=ET.fromstring(raw); out=[]
    for item in root.findall(".//item")[:60]:
        title=clean(item.findtext("title"))
        link=clean(item.findtext("link"))
        desc=clean(item.findtext("description"))
        date=clean(item.findtext("pubDate"))
        try: date=parsedate_to_datetime(date).astimezone(timezone.utc).strftime("%Y-%m-%d")
        except Exception: pass
        if title and link:out.append({"title":title,"link":link,"summary":desc[:420],"date":date,"source":"PIB RSS"})
    return out

class CMParser(HTMLParser):
    def __init__(self):super().__init__();self.items=[];self.in_link=False;self.href="";self.buf=""
    def handle_starttag(self,tag,attrs):
        if tag.lower()=="a":
            d=dict(attrs); href=d.get("href","")
            if href and ("press-release" in href.lower() or ".pdf" in href.lower()):
                self.in_link=True;self.href=href;self.buf=""
    def handle_data(self,data):
        if self.in_link:self.buf+=" "+data
    def handle_endtag(self,tag):
        if tag.lower()=="a" and self.in_link:
            title=clean(self.buf)
            if len(title)>12:
                link=self.href if self.href.startswith("http") else "https://cm.odisha.gov.in"+(self.href if self.href.startswith("/") else "/"+self.href)
                self.items.append({"title":title,"link":link,"summary":"Odisha Chief Minister's official press-release listing. Open the original page for details.","date":"","source":"CM Odisha"})
            self.in_link=False

def main():
    items=[]; errors=[]
    try:items.extend(parse_rss(get(RSS_URL)))
    except Exception as e:errors.append("PIB RSS: "+str(e))
    try:
        parser=CMParser();parser.feed(get(CM_URL).decode("utf-8","ignore"));items.extend(parser.items[:40])
    except Exception as e:errors.append("CM Odisha page: "+str(e))
    unique={}
    for x in items:
        key=x["link"].split("?")[0]
        if key and key not in unique:unique[key]=x
    data=sorted(unique.values(),key=lambda x:x.get("date",""),reverse=True)[:100]
    OUT.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"Saved {len(data)} items to {OUT}")
    if errors:print("Source warnings:", "; ".join(errors))
    if not data:raise SystemExit("No feed items collected. Check source availability and workflow logs.")

if __name__=="__main__":main()
