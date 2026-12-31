"""Build the HomeForge AI editorial desk from explicit publication metadata."""
import json
import re
from datetime import date
from html import escape
from urllib.parse import urlsplit

CATEGORIES = {"news": "News", "analysis": "Analysis", "security": "Security", "weekly": "Weekly recap"}
HUBS = {"news": "news.html", "analysis": "analysis.html", "security": "security.html", "weekly": "weekly.html"}
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK = re.compile(r"\]\(([^)\n]+)\)")
CSS = """.editorial{padding:32px 0 68px}.editorial h1{font-size:clamp(2.5rem,7vw,4.7rem);letter-spacing:-.045em;line-height:1.03;margin:12px 0 14px}
.editorial .lede{max-width:760px;font-size:1.17rem}.editorial h2{font-size:1.6rem;margin:2rem 0 .4rem}.editorial .section-intro{font-size:.97rem;color:var(--muted);max-width:76ch}.editorial .cards{grid-template-columns:repeat(auto-fit,minmax(min(100%,275px),1fr));gap:14px}
.editorial .card{padding:21px;box-shadow:0 5px 14px rgba(0,0,0,.035)}.editorial .card h3{font-size:1.22rem;line-height:1.2;margin:.7em 0 .4em}.editorial .card .tag{display:block}.editorial .card p{font-size:.95rem}
.editorial .feature{margin:30px 0 12px;padding:clamp(23px,5vw,42px);border:1px solid var(--line);border-radius:20px;background:var(--surface);border-left:5px solid var(--accent)}
.editorial .feature h2{font-size:clamp(1.8rem,4vw,3.3rem);letter-spacing:-.025em;margin:.35em 0;max-width:780px}.editorial .feature h2 a{color:var(--ink);text-decoration:none}.editorial .feature h2 a:hover{color:var(--accent)}.editorial .feature p{max-width:68ch;color:var(--muted)}
.editorial .section-links{display:flex;flex-wrap:wrap;gap:9px;margin:20px 0}.editorial .section-links a,.editorial .more{display:inline-block;border:1px solid var(--line);background:var(--surface);padding:9px 15px;border-radius:9px;text-decoration:none;font-weight:600}.editorial .more{margin-top:15px}
.editorial .note{color:var(--muted);font-size:.9rem}.editorial .subhead{display:flex;align-items:baseline;justify-content:space-between;gap:12px;flex-wrap:wrap}.editorial .subhead h2{margin-bottom:0}
.editorial-article{margin:26px auto 50px}.editorial-article .article-meta{font:500 .76rem "IBM Plex Mono",monospace;color:var(--muted);text-transform:uppercase;letter-spacing:.08em;margin-top:18px}.editorial-article h1{font-size:clamp(2.1rem,5vw,3.3rem)}.editorial-article p,.editorial-article li{font-size:1.04rem;line-height:1.78}.editorial-article a{overflow-wrap:anywhere}.editorial-article table{min-width:550px}
.editorial .series-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:10px}.editorial .series-list a{color:var(--ink);text-decoration:none;background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:11px 14px}.editorial .series-list a:hover{border-color:var(--accent)}
@media(max-width:620px){.editorial{padding-top:18px}.editorial .feature{padding:20px}.editorial .cards{grid-template-columns:1fr}.editorial .section-links a{flex:1;text-align:center}.editorial-article{margin-top:18px}}
"""
ROTATE = """<script>(function(){const f=document.querySelector('[data-featured]');const list=JSON.parse(document.getElementById('feature-data').textContent);if(!f||!list.length)return;const weeks=Math.floor((Date.now()-Date.UTC(2026,11,28))/(7*864e5));const x=list[((weeks%list.length)+list.length)%list.length];f.querySelector('.feature-title').textContent=x.title;f.querySelector('.feature-title').href=x.url;f.querySelector('.feature-desc').textContent=x.description;f.querySelector('.feature-meta').textContent=x.category+' · '+x.date;f.querySelector('.feature-open').href=x.url;})();</script>"""

def safe_url(u):
    parsed=urlsplit(u)
    return parsed.scheme in {"https", "http"} and bool(parsed.hostname) and not parsed.username and '"' not in u and "'" not in u

def articles(core):
    a=json.loads((core.ROOT/"data"/"editorial.json").read_text(encoding="utf-8"))
    seen=set()
    for manifest_order,item in enumerate(a):
        item["manifest_order"]=manifest_order
        slug=item["slug"]
        assert SLUG.fullmatch(slug) and slug not in seen, f"Invalid/duplicate slug {slug}"
        seen.add(slug)
        assert item["category"] in CATEGORIES and item["description"] and item["title"]
        published=date.fromisoformat(item["published"])
        if "modified" in item:
            modified=date.fromisoformat(item["modified"])
            assert modified>=published, f"Modification predates publication: {slug}"
        assert type(item.get("featured",False)) is bool
        path=core.ROOT/"editorial"/(slug+".md")
        md=path.read_text(encoding="utf-8")
        assert md.startswith("# "+item["title"]+"\n"), f"Heading mismatch: {slug}"
        assert not re.search(r"<\s*(script|iframe|div|img|svg|figure|picture|object|embed)\b|javascript:|file://|@gmail\.com|@parkeregency\.com|@hilton\.com",md,re.I), f"Disallowed private or active markup: {slug}"
        urls=LINK.findall(md)
        assert urls and all(safe_url(u) for u in urls), f"Missing/unsafe citation in {slug}"
        item["markdown"]=md
        item["url"]="articles/"+slug+".html"
        item["folder"]="articles"
        item["desc"]=item["description"]
    # Preserve the owner's actual publication date; append order breaks same-day ties.
    return sorted(a,key=lambda p:(p["published"],p["manifest_order"]),reverse=True)

def pretty_date(value):
    d=date.fromisoformat(value)
    return f"{d:%b} {d.day}, {d.year}"

def card(p):
    return (f'<a class="card" href="{p["url"]}"><span class="tag">{CATEGORIES[p["category"]]} · {pretty_date(p["published"])}</span>'
            f'<h3>{escape(p["title"])}</h3><p>{escape(p["description"])}</p></a>')

def cards(items):
    return '<div class="cards">'+''.join(card(p) for p in items)+"</div>" if items else ''

def section_links():
    return '<div class="section-links"><a href="news.html">News</a><a href="analysis.html">Analysis</a><a href="security.html">Security</a><a href="weekly.html">Weekly recap</a><a href="articles.html">All articles</a></div>'

def build(core):
    site=core.SITE
    rooturl=core.SITE_URL
    a=articles(core)
    (site/"articles").mkdir(exist_ok=True)
    (site/"editorial.css").write_text(CSS,encoding="utf-8")
    def render(path,title,desc,body,ld=None,article=False):
        rel="../" if article else ""
        canonical=rooturl+("" if path=="index.html" else path)
        is_article=article
        if ld is None:
            ld={"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":canonical}
        script='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace("<","\\u003c")+"</script>"
        h=core.page(title+" | HomeForge",desc,canonical,body,root=rel,jsonld=script).replace("</head>",f'<link rel="stylesheet" href="{rel}editorial.css">\n</head>')
        if not is_article:
            h=h.replace('property="og:type" content="article"','property="og:type" content="website"')
        if path=="index.html":
            h=h.replace("</head>",'<meta name="google-site-verification" content="dyM9AlZE2uDI9l_OkgZ6fbhMLiP1gC7hU1Gr2uGBxuY">\n</head>')
        (site/path).write_text(h,encoding="utf-8",newline="\n")
    def hub(path,label,head,desc,content):
        render(path,head,desc,f'<div class="editorial"><p class="crumb"><a href="index.html">HomeForge</a> / {escape(label)}</p><span class="eyebrow">HomeForge editorial</span><h1>{escape(head)}</h1><p class="lede">{escape(desc)}</p>{section_links()}{content}</div>')
    for p in a:
        cat=p["category"]
        ld={"@context":"https://schema.org","@type":"NewsArticle" if cat=="news" else "Article","headline":p["title"],"description":p["description"],"datePublished":p["published"],"author":{"@type":"Organization","name":"HomeForge Editorial"},"publisher":{"@type":"Organization","name":"HomeForge"},"mainEntityOfPage":rooturl+p["url"],"articleSection":CATEGORIES[cat]}
        if p.get("modified"):
            ld["dateModified"]=p["modified"]
        tail=f'<hr><p><a href="../{HUBS[cat]}">More {CATEGORIES[cat].lower()} articles</a> · <a href="../articles.html">Article archive</a> · <a href="../feed.xml">RSS feed</a></p>'
        if cat=="security":
            tail+='<p><a href="../articles/ai-security-2026-roundup.html">Explore the 2026 security series</a></p>'
        article=f'<article class="article editorial-article"><p class="crumb"><a href="../index.html">HomeForge</a> / <a href="../{HUBS[cat]}">{CATEGORIES[cat]}</a></p><div class="article-meta">{CATEGORIES[cat]} · <time datetime="{p["published"]}">{pretty_date(p["published"])}</time> · HomeForge Editorial</div>{core.md_to_html(p["markdown"])}{tail}</article>'
        render(p["url"],p["title"],p["description"],article,ld,True)
    bycat={c:[p for p in a if p["category"]==c] for c in CATEGORIES}
    recent_security={"google-gemini-testing-environment-breach-2026","mistral-vibe-sandbox-incident-2026"}
    latest=[p for p in a if p["category"]=="news" or p["slug"] in recent_security]
    hub("news.html","News","AI news","Verified developments in frontier models, research, products and the industry. Reporting distinguishes announced facts from unresolved questions.",'<h2>Recent reporting</h2>'+cards(latest)+('<p class="section-intro">More daily reports will appear here as substantive developments are verified.</p>' if not bycat["news"] else '')+'<p><a class="more" href="articles.html">Explore the complete archive</a></p>')
    hub("analysis.html","Analysis","AI analysis","Evidence-led explanations of the AI landscape, model competition, research, and the industry’s direction.",cards(bycat["analysis"])+'<p><a class="more" href="model-watch.html">Earlier model comparisons and releases</a></p>')
    hub("security.html","Security","AI security","Incidents, safety research and the practical consequences of increasingly autonomous systems. We distinguish confirmed access, allegations and unknowns.",cards(bycat["security"])+'<p><a class="more" href="ai-safety.html">Prior AI safety research and practical guides</a></p>')
    hub("weekly.html","Weekly recap","The AI week","A concise, sourced weekly briefing on developments that matter across the AI industry.",cards(bycat["weekly"]) if bycat["weekly"] else '<h2>Weekly editions</h2><p class="section-intro">No weekly edition has been published yet. In the meantime, start with our year in review or follow the RSS feed for new stories.</p><p><a class="more" href="articles/2026-ai-year-in-review.html">Read the 2026 year in review</a> <a class="more" href="feed.xml">RSS feed</a></p>')
    archive=''.join(f'<section><h2>{CATEGORIES[c]}</h2>{cards(bycat[c])}</section>' for c in CATEGORIES if bycat[c])
    hub("articles.html","Archive","AI article archive",f"Browse all {len(a)} AI editorial articles, organized by topic and publication date.",archive+'<p><a class="more" href="reads.html">Earlier articles, model guides and build write-ups</a></p>')
    # Keep featured rotation independent of news ordering: on same-date ties retain
    # original manifest order so that the annual review remains the default.
    feature_order=sorted(a,key=lambda p:(p["published"],-p["manifest_order"]),reverse=True)
    features=[p for p in feature_order if p.get("featured")][:16] or feature_order[:1]
    # Keep the annual review the default; each subsequent Monday rotates to the next selected article.
    first=features[0]
    data=[{k:p[k] for k in ("title","url","description")} | {"category":CATEGORIES[p["category"]],"date":pretty_date(p["published"])} for p in features]
    raw=json.dumps(data,ensure_ascii=False).replace("<","\\u003c").replace("&","\\u0026")
    feature=(f'<section class="feature" data-featured><span class="eyebrow">Featured this week · rotates Mondays</span><h2><a class="feature-title" href="{first["url"]}">{escape(first["title"])}</a></h2><p class="feature-desc">{escape(first["description"])}</p><p class="feature-meta note">{CATEGORIES[first["category"]]} · {pretty_date(first["published"])}</p><a class="more feature-open" href="{first["url"]}">Read the feature →</a></section><script type="application/json" id="feature-data">{raw}</script>{ROTATE}')
    latest_home=latest[:4]
    analysis_home=bycat["analysis"][:4]
    security_home=[p for p in bycat["security"] if p not in latest_home][:4]
    home=('<div class="editorial"><span class="eyebrow">Independent intelligence · HomeForge editorial</span><h1>AI is moving fast.<br>Make sense of it.</h1><p class="lede">Source-backed news, thoughtful analysis and reporting on the technology, companies, risks and research shaping artificial intelligence around the world.</p>'+section_links()+feature
          +'<div class="subhead"><h2>Recent reporting</h2><a href="news.html">All news →</a></div>'+cards(latest_home)
          +'<div class="subhead"><h2>Deep dives &amp; analysis</h2><a href="analysis.html">All analysis →</a></div>'+cards(analysis_home)
          +'<div class="subhead"><h2>Security &amp; safety</h2><a href="security.html">All security →</a></div>'+cards(security_home)
          +'<div class="subhead"><h2>The AI week</h2><a href="weekly.html">Weekly recap →</a></div>'+cards(bycat["weekly"][:2])+'<p class="section-intro">Follow the most consequential developments without chasing every announcement.</p>'
          +'<p><a class="more" href="articles.html">Explore the complete AI archive</a> <a class="more" href="feed.xml">Subscribe via RSS</a></p><hr>'
          +'<h2>The Workbench</h2><p class="section-intro">Our original practical guides, home automation, local AI, 3D printing, homelab projects and gear resources remain available in their own section.</p><div class="section-links"><a href="workbench.html">Visit the Workbench</a><a href="learn.html">Guides &amp; projects</a><a href="picks.html">Gear list</a><a href="model-watch.html">Model Watch</a><a href="resources.html">Watch &amp; build</a></div>'
          +'<div id="signup"><h2 id="email">Newsletter &amp; starter kit</h2><p class="section-intro">The original HomeForge newsletter and free practical starter kit remain available.</p><a class="more" href="workbench.html#signup">Get the starter kit</a></div></div>')
    render("index.html","AI news, analysis & security","Independent AI news, research-backed analysis, frontier model coverage, security reporting and weekly briefings.",home,{"@context":"https://schema.org","@type":"WebSite","name":"HomeForge","url":rooturl,"description":"Independent AI news, analysis and security reporting."})
    # Connect original Reads hub to the new article archive without deleting its historical categories.
    path=site/"reads.html"
    old=path.read_text(encoding="utf-8")
    note='<p><a class="cta" href="articles.html">Browse the new AI editorial archive →</a></p>'
    if note not in old:
        old=old.replace("<h1>Reads</h1>","<h1>Reads</h1>"+note)
        path.write_text(old,encoding="utf-8",newline="\n")
    # Workbench is the preserved original home. Add a prominent editorial link while retaining its content.
    wb=site/"workbench.html"
    if wb.exists():
        prior=wb.read_text(encoding="utf-8")
        if 'href="articles.html">AI editorial archive' not in prior:
            prior=prior.replace('<nav id="nav">','<nav id="nav"><a class="ghostbtn" href="index.html">AI news home</a><a class="ghostbtn" href="articles.html">AI editorial archive</a>',1)
            wb.write_text(prior,encoding="utf-8",newline="\n")
    return [{k:v for k,v in p.items() if k!="markdown"} for p in a]
