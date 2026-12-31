"""Verify every editorial article, navigation, citation, RSS and sitemap link."""
import argparse, json, pathlib, re, xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from urllib.request import urlopen, Request
from collections import Counter
from email.utils import parsedate_to_datetime

ROOT=pathlib.Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
URL=json.loads((ROOT/"data"/"picks.json").read_text(encoding="utf-8"))["site_url"].rstrip("/")+"/"
ARTICLES=json.loads((ROOT/"data"/"editorial.json").read_text(encoding="utf-8"))
HUBS={"news":"news.html","analysis":"analysis.html","security":"security.html","weekly":"weekly.html"}
NAV={"index.html","news.html","analysis.html","security.html","weekly.html","workbench.html"}
RECENT_SECURITY={"google-gemini-testing-environment-breach-2026","mistral-vibe-sandbox-incident-2026"}
# Independent expectation: newest calendar date first, later appended article first on ties.
ORDERED=list(reversed(sorted(enumerate(ARTICLES),key=lambda pair:(pair[1]["published"], pair[0]))))
EXPECTED_ARTICLES=[p for _,p in ORDERED]
EXPECTED_RECENT=["articles/"+p["slug"]+".html" for p in EXPECTED_ARTICLES
                 if p["category"]=="news" or p["slug"] in RECENT_SECURITY]
EXPECTED_FEATURES=["articles/"+p["slug"]+".html" for p in sorted(ARTICLES,key=lambda p:p["published"],reverse=True) if p.get("featured")][:16]
if not EXPECTED_FEATURES and ARTICLES:
    EXPECTED_FEATURES=["articles/"+sorted(ARTICLES,key=lambda p:p["published"],reverse=True)[0]["slug"]+".html"]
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

def recent_reporting(source):
    match=re.search(r'<h2>Recent reporting</h2>.*?<div class="cards">(.*?)</div>',source,re.S)
    return Page(match.group(1)).links if match else []

def article_dates(source):
    match=re.search(r'<script type="application/ld\+json">(.*?)</script>',source,re.S)
    record=json.loads(match.group(1)) if match else {}
    return record.get("datePublished"),record.get("dateModified")

def verify_feed(feed,failures):
    items=feed.findall("./channel/item")
    editorial_items=[item for item in items if (item.findtext("link") or "").startswith(URL+"articles/")]
    expected_urls=[URL+"articles/"+p["slug"]+".html" for p in EXPECTED_ARTICLES]
    expect([item.findtext("link") for item in editorial_items]==expected_urls,
           "RSS editorial order is not newest-first (same-date ties must use append order)",failures)
    expect(len(items)==len({item.findtext("guid") for item in items}),"Duplicate RSS GUID",failures)
    by_url={item.findtext("link"):item for item in editorial_items}
    for a,url in zip(EXPECTED_ARTICLES,expected_urls):
        if url not in by_url: continue
        item=by_url[url]
        expect(item.findtext("guid")==url and sum(x.findtext("guid")==url for x in items)==1,
               f"{a['slug']}: revised or new article must have exactly one unchanged canonical GUID",failures)
        pubdate=item.findtext("pubDate")
        expect(bool(pubdate) and parsedate_to_datetime(pubdate).date().isoformat()==a["published"],
               f"{a['slug']}: original RSS publication date changed",failures)

def verify_sitemap(sitemap,failures):
    ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
    records={node.findtext("s:loc",namespaces=ns):node.findtext("s:lastmod",namespaces=ns)
             for node in sitemap.findall("s:url",ns)}
    for a in ARTICLES:
        url=URL+"articles/"+a["slug"]+".html"
        expect(url in records and records[url]==a.get("modified"),
               f"{a['slug']}: missing or false sitemap lastmod",failures)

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
        expect(article_dates(source)==(a["published"],a.get("modified")),
               f"{slug}: publication or modification metadata mismatch",fails)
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
    idx=read("index.html")
    expect(recent_reporting(idx)==EXPECTED_RECENT[:4],"Homepage Recent reporting is not newest-first",fails)
    expect(recent_reporting(read("news.html"))==EXPECTED_RECENT,"News Recent reporting is not newest-first",fails)
    match=re.search(r'<script type="application/json" id="feature-data">(.*?)</script>',idx,re.S)
    expect(bool(match),"Missing feature data",fails)
    if match:
        feature=json.loads(match.group(1))
        expect(len(feature)>=1 and all(x["url"] in archive.links for x in feature),"Featured list has missing links",fails)
        expect([x["url"] for x in feature]==EXPECTED_FEATURES,"Featured rotation order changed",fails)
        expect("Date.UTC(2026,11,28)" in idx and "6048" not in idx,"Unexpected featured rotation epoch",fails)
        expect(f'href="{feature[0]["url"]}"' in idx,"Missing static featured fallback",fails)
    sitemap=ET.parse(SITE/"sitemap.xml").getroot()
    locs=[n.text for n in sitemap.iter() if n.tag.endswith("}loc")]
    feed=ET.parse(SITE/"feed.xml").getroot()
    feedlinks=[x.text for x in feed.findall("./channel/item/link")]
    verify_feed(feed,fails)
    verify_sitemap(sitemap,fails)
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
                    if path in {"index.html","news.html"} and recent_reporting(body)!=recent_reporting(read(path)):
                        return f"{path}: live Recent reporting order differs"
                    if path.startswith("articles/") and article_dates(body)!=article_dates(read(path)):
                        return f"{path}: live publication/modification metadata differs"
                    return None
            except Exception as exc: return f"{path}: {exc}"
        with ThreadPoolExecutor(max_workers=6) as pool:
            fails.extend(x for x in pool.map(check,paths) if x)
        for filename,verify_xml in (("feed.xml",verify_feed),("sitemap.xml",verify_sitemap)):
            try:
                with urlopen(Request(URL+filename+"?homeforge-verify=1",headers={"User-Agent":"HomeForge site verification"}),timeout=20) as r:
                    verify_xml(ET.fromstring(r.read()),fails)
            except Exception as exc:
                fails.append(f"{filename}: live verification failed: {exc}")
    if fails:
        for f in fails: print("FAIL",f)
        raise SystemExit(1)
    print(f"PASS: {len(ARTICLES)} articles; all citations, category links, canonical URLs, feature rotation data, RSS and sitemap validated; {len(paths)} pages {'live verified' if opt.live else 'locally verified'}")
if __name__=="__main__": main()
