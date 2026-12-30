"""Verify every editorial article, navigation, citation, RSS and sitemap link."""
import argparse, json, pathlib, re, xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from urllib.request import urlopen, Request
from collections import Counter

ROOT=pathlib.Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
URL=json.loads((ROOT/"data"/"picks.json").read_text(encoding="utf-8"))["site_url"].rstrip("/")+"/"
ARTICLES=json.loads((ROOT/"data"/"editorial.json").read_text(encoding="utf-8"))
HUBS={"news":"news.html","analysis":"analysis.html","security":"security.html","weekly":"weekly.html"}
NAV={"index.html","news.html","analysis.html","security.html","weekly.html","workbench.html"}
class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.links=[]; self.canon=[]; self.h1=[]; self.in_h1=False
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="a" and "href" in a: self.links.append(a["href"])
        if tag=="link" and a.get("rel")=="canonical": self.canon.append(a.get("href"))
        if tag=="h1": self.in_h1=True; self.h1.append("")
    def handle_endtag(self,tag):
        if tag=="h1": self.in_h1=False
    def handle_data(self,data):
        if self.in_h1: self.h1[-1]+=data

def read(path):
    return (SITE/path).read_text(encoding="utf-8")
def expect(ok,msg,failures):
    if not ok: failures.append(msg)
def validate(path,source,failures):
    parser=Page(source)
    expected=URL+("" if path=="index.html" else path)
    expect(parser.canon==[expected],f"{path}: canonical {parser.canon!r}",failures)
    expect(len(parser.h1)==1,f"{path}: expected one H1, got {parser.h1!r}",failures)
    if path!="workbench.html":
        expected_nav={("../" if "/" in path else "")+p for p in NAV}
        expect(expected_nav.issubset(parser.links),f"{path}: missing nav {expected_nav-set(parser.links)}",failures)
    for link in parser.links:
        u=urlsplit(link)
        if u.scheme or u.netloc or not u.path: continue
        target=(SITE/path).parent/unquote(u.path)
        expect(target.exists(),f"{path}: broken local link {link}",failures)
    return parser

def main():
    args=argparse.ArgumentParser();args.add_argument("--live",action="store_true");opt=args.parse_args()
    fails=[]; paths=sorted(NAV|{"articles.html"})
    slugs=[a["slug"] for a in ARTICLES]; expect(len(slugs)==len(set(slugs)),"Duplicate slug",fails)
    all_urls=[]
    for a in ARTICLES:
        slug=a["slug"]; path=f"articles/{slug}.html";paths.append(path);all_urls.append(URL+path)
        source=read(path)
        p=validate(path,source,fails)
        expect(p.h1==[a["title"]],f"{slug}: article H1 {p.h1}",fails)
        expect(f'href="../{HUBS[a["category"]]}"' in source,f"{slug}: missing category breadcrumb",fails)
        md=(ROOT/"editorial"/(slug+".md")).read_text(encoding="utf-8")
        citation_urls=re.findall(r"\]\((https?://[^)\n]+)\)",md)
        actual=Counter(p.links)
        for u,n in Counter(citation_urls).items(): expect(actual[u]>=n,f"{slug}: citation missing or changed {u}",fails)
    for path in sorted(NAV|{"articles.html"}): validate(path,read(path),fails)
    archive=Page(read("articles.html"))
    expect(all(f"articles/{s}.html" in archive.links for s in slugs),"Article missing from archive",fails)
    for a in ARTICLES:
        hub=Page(read(HUBS[a["category"]]))
        expect(f'articles/{a["slug"]}.html' in hub.links,f"{a['slug']}: missing category index",fails)
    idx=read("index.html"); match=re.search(r'<script type="application/json" id="feature-data">(.*?)</script>',idx,re.S)
    expect(bool(match),"Missing feature data",fails)
    if match:
        feature=json.loads(match.group(1))
        expect(len(feature)>=1 and all(x["url"] in archive.links for x in feature),"Featured list has missing links",fails)
        expect("Date.UTC(2026,11,28)" in idx and "6048" not in idx,"Unexpected featured rotation epoch",fails)
        expect(f'href="{feature[0]["url"]}"' in idx,"Missing static featured fallback",fails)
    sitemap=ET.parse(SITE/"sitemap.xml").getroot()
    locs=[n.text for n in sitemap.iter() if n.tag.endswith("}loc")]
    feed=ET.parse(SITE/"feed.xml").getroot()
    feedlinks=[x.text for x in feed.findall("./channel/item/link")]
    expect(all(u in locs and u in feedlinks for u in all_urls),"Missing article from feed/sitemap",fails)
    expect(len(locs)==len(set(locs)),"Duplicate sitemap URL",fails)
    for path in ("workbench.html","learn.html","picks.html","reads.html","model-watch.html","ai-safety.html","resources.html","starter-kit.html","privacy.html","terms.html"): expect((SITE/path).exists(),f"Legacy page missing: {path}",fails)
    if opt.live:
        def check(path):
            try:
                url=URL+("" if path=="index.html" else path)
                with urlopen(Request(url+"?homeforge-verify=1",headers={"User-Agent":"HomeForge site verification"}),timeout=20) as r:
                    body=r.read().decode("utf-8"); expected=Page(read(path)).canon
                    if r.status!=200 or Page(body).canon!=expected or Page(body).h1!=Page(read(path)).h1: return f"{path}: published copy mismatch"
                    return None
            except Exception as exc: return f"{path}: {exc}"
        with ThreadPoolExecutor(max_workers=6) as pool:
            fails.extend(x for x in pool.map(check,paths) if x)
    if fails:
        for f in fails: print("FAIL",f)
        raise SystemExit(1)
    print(f"PASS: {len(ARTICLES)} articles; all citations, category links, canonical URLs, feature rotation data, RSS and sitemap validated; {len(paths)} pages {'live verified' if opt.live else 'locally verified'}")
if __name__=="__main__": main()
