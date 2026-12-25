#!/usr/bin/env python3
"""Build the Explainers site for GitHub Pages.

usage: python3 tools/build.py [saved-pages-folder]

tools/catalog.json lists every page on the site: its section, address (slug), title and the
one-line blurb shown on the home page.

With a folder argument, each page found in that folder is rebuilt. The folder holds one
sub-folder per page, each with the page saved as index.html. A page is matched to its catalog
entry by the sub-folder name (the entry's "artifact" id) or, failing that, by its <title>.
Pages that are not supplied are kept as they are in the repository.

Without an argument, only the home page and 404 page are rebuilt from the catalog.

What a page gets, and nothing else:
  - a normal document head: language, charset, title, description, link-preview tags, icon;
  - one link at the foot, back to the home page.

A catalog entry may carry "css": a small style fix applied to that page only, for a layout fault
in the saved page (a chart that pushes a phone screen sideways, say). The saved page is not edited.

Run tools/shots.py afterwards to make the preview pictures for new or changed pages.
"""
import glob
import html
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIVATE = re.compile(r"https://claude\.ai/(?:code/)?artifact/[A-Za-z0-9-]+")
LEAD = re.compile(r"\s*(<title>.*?</title>|<link\b[^>]*>|<meta\b[^>]*>|<style\b[^>]*>.*?</style>|<!--.*?-->)", re.S)
BACK = ('<div style="clear:both;flex-basis:100%;grid-column:1/-1;box-sizing:border-box;width:100%;text-align:center;'
        'padding:48px 16px 40px;margin:0;position:relative;z-index:1">'
        '<a href="../" style="display:inline-block;padding:10px 20px;border-radius:999px;'
        'background:#101828;color:#fff;border:1px solid rgba(255,255,255,.3);text-decoration:none;'
        'font:600 15px/1.2 system-ui,-apple-system,\'Segoe UI\',sans-serif;letter-spacing:0">'
        '<span aria-hidden="true">&larr;&nbsp;</span>All explainers</a></div>\n')


def next_html(page):
    """An optional "what to read next" card at the foot of a page: the catalog entry's "next" (slug, title, question)."""
    n = page.get("next")
    if not n:
        return ""
    return ("<div data-next style=\"clear:both;flex-basis:100%;grid-column:1/-1;box-sizing:border-box;width:100%;padding:40px 16px 0;margin:0;"
            "position:relative;z-index:1\"><a href=\"../" + e(n["slug"]) + "/\" style=\"display:block;max-width:620px;margin:0 auto;padding:20px 24px 22px;"
            "border-radius:18px;background:#101828;color:#fff;text-decoration:none;border:1px solid rgba(255,255,255,.3);"
            "font:400 16px/1.45 system-ui,-apple-system,'Segoe UI',sans-serif;text-align:left\">"
            "<span style=\"display:block;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#FFD873\">Next question</span>"
            "<span style=\"display:block;margin-top:8px;font-size:20px;line-height:1.3;font-weight:600\">" + e(n["question"]) + "</span>"
            "<span style=\"display:block;margin-top:12px;font-weight:600;color:#FFD873\">" + e(n["title"]) + " <span aria-hidden=\"true\">&rarr;</span></span>"
            "</a></div>\n")


def analytics(site):
    """The GoatCounter view counter, or nothing while the catalog has no "goatcounter" code."""
    code = site.get("goatcounter")
    if not code:
        return ""
    return (f'<script data-goatcounter="https://{code}.goatcounter.com/count" '
            'async src="https://gc.zgo.at/count.js"></script>\n')


def e(t):
    return html.escape(t, quote=True)


def read(path):
    with open(path, encoding="utf8") as f:
        return f.read()


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        f.write(text)


def split(path):
    """Return (base style, page title, head tags the page brought, body attributes, body).

    Two shapes are accepted: a page saved from a published artifact, whose own <title>, fonts and
    styles sit at the top of <body> under a small wrapper head; and an ordinary full document.
    """
    s = read(path)
    m = re.search(r"<body([^>]*)>", s)
    if not m:
        raise SystemExit(f"{path}: no <body>")
    head, attrs, body = s[:m.start()], m.group(1), s[m.end():]
    body = body[:body.rindex("</body>")]
    title, lead, base = None, [], ""
    if "<title" in head:  # a full document: keep what its head loads, replace what describes it
        inner = re.search(r"<head[^>]*>(.*)</head>", head, re.S).group(1)
        title = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<title>.*?</title>", inner, re.S).group(0))).strip()
        inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
        inner = re.sub(r"<meta\b[^>]*(?:charset|viewport|description|og:|twitter:)[^>]*>", "", inner)
        inner = re.sub(r"<link\b[^>]*rel=[\"']?(?:canonical|icon)[^>]*>", "", inner)
        lead.append(re.sub(r"\n\s*\n+", "\n", inner).strip())
    else:
        w = re.search(r"<style>.*?</style>", head, re.S)
        base = w.group(0) if w else ""
        pos = 0
        while True:
            m = LEAD.match(body, pos)
            if not m:
                break
            tag, pos = m.group(1), m.end()
            if tag.startswith("<title"):
                title = html.unescape(re.sub(r"<[^>]+>", "", tag)).strip()
            elif tag.startswith("<meta") and re.search(r"charset|viewport", tag):
                pass
            else:
                lead.append(tag)
        body = body[pos:]
    if title is None:
        raise SystemExit(f"{path}: no <title> found")
    return base, title, "\n".join(lead), attrs, body.strip() + "\n"


def page_html(site, page, base, lead, attrs, body):
    url = site["url"] + page["slug"] + "/"
    title, desc = page["title"], page["blurb"]
    fix = f"<style>{page['css']}</style>\n" if page.get("css") else ""
    return ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">\n"
            f"<title>{e(title)} | {e(site['title'])}</title>\n"
            f"<meta name=\"description\" content=\"{e(desc)}\">\n"
            f"<link rel=\"canonical\" href=\"{e(url)}\">\n"
            "<link rel=\"icon\" href=\"../favicon.svg\" type=\"image/svg+xml\">\n"
            "<meta property=\"og:type\" content=\"article\">\n"
            f"<meta property=\"og:site_name\" content=\"{e(site['title'])}\">\n"
            f"<meta property=\"og:title\" content=\"{e(title)}\">\n"
            f"<meta property=\"og:description\" content=\"{e(desc)}\">\n"
            f"<meta property=\"og:url\" content=\"{e(url)}\">\n"
            f"<meta property=\"og:image\" content=\"{e(url)}card.jpg\">\n"
            "<meta property=\"og:image:width\" content=\"1200\">\n"
            "<meta property=\"og:image:height\" content=\"630\">\n"
            "<meta name=\"twitter:card\" content=\"summary_large_image\">\n"
            f"{base}\n{lead}\n{fix}{analytics(site)}</head>\n<body{attrs}>\n{body}{next_html(page)}{BACK}</body>\n</html>\n")


# ---- Shelves home page ----------------------------------------------------------------------
HOME_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
              '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
              '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
              'family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap">')

# Short names for the section buttons; a section not listed here uses its full name.
SHORT = {"data": "Data & analytics", "ai": "AI & tech", "body": "Body & health", "brain": "Brain & mind",
         "ideas": "Big ideas", "world": "World & history", "screen": "Screen & sport"}
SHOWN = 4  # cards on each shelf before "See all"

HOME_CSS = """
:root{color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#f5f6f9;color:#14161c;font:400 16px/1.5 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:#1d3fbf;text-decoration:none}a:hover{text-decoration:underline}
:focus-visible{outline:3px solid #1d3fbf;outline-offset:3px;border-radius:6px}
h1,h2,h3,p{margin:0}
h1,h2,h3,.mark{font-family:"Space Grotesk",Inter,system-ui,sans-serif}
.wrap{max-width:1208px;margin:0 auto;padding:20px clamp(16px,3vw,24px) 56px}
.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:4px 24px}
.mark{font-size:24px;font-weight:700;color:#14161c}
.top nav{display:flex;flex-wrap:wrap;column-gap:22px;font-size:14px}
.top nav a{display:inline-flex;align-items:center;min-height:44px}
h1{margin:32px 0 20px;font-size:clamp(30px,5vw,44px);line-height:1.1;max-width:720px}
.find{width:100%;height:52px;padding:0 20px;border-radius:12px;border:1px solid #8b93a7;background:#fff;color:inherit;font:inherit}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.chips a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid #cfd4e0;background:#fff;color:#14161c;font-size:14px;font-weight:500}
.shelf{margin-top:40px;scroll-margin-top:12px}
.head{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:10px}
h2{font-size:24px}
.all{min-height:44px;border:0;background:none;padding:0;color:#1d3fbf;font:500 15px Inter,system-ui,sans-serif;cursor:pointer;white-space:nowrap}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:20px;list-style:none;margin:0;padding:0}
.c{display:flex;flex-direction:column;height:100%;background:#fff;border:1px solid #dde1ea;border-radius:14px;overflow:hidden;color:#14161c}
.c:hover{border-color:#1d3fbf;text-decoration:none}
.c img{display:block;width:100%;height:auto;aspect-ratio:640/336;object-fit:cover;object-position:top;border-bottom:1px solid #dde1ea}
.t{display:flex;flex-direction:column;gap:10px;flex:1;padding:14px 16px 16px}
.t h3{font-size:17px;line-height:1.3}
.t span{margin-top:auto;font-size:13px;color:#565d6e}
.js .shelf:not(.open) li:nth-child(n+5){display:none}
.js body.searching .shelf li:nth-child(n){display:list-item}
body.searching .all,body.searching .chips,html:not(.js) .all,html:not(.js) .find{display:none}
.none{margin-top:32px;color:#565d6e}
.suggest{margin-top:56px;padding:24px;border:1px solid #dde1ea;border-radius:16px;background:#fff;scroll-margin-top:12px}
.suggest p{margin-top:6px;color:#565d6e}
.suggest .acts{display:flex;flex-wrap:wrap;gap:8px 24px;margin-top:10px}
.suggest .acts a{display:inline-flex;align-items:center;min-height:44px;font-weight:600}
footer{margin-top:40px;padding-top:20px;border-top:1px solid #dde1ea;color:#565d6e;font-size:14px}
footer p{margin-bottom:6px}
[hidden]{display:none!important}
@media (max-width:560px){.g{grid-template-columns:1fr;gap:10px}.c{flex-direction:row}.c img{width:112px;flex:none;aspect-ratio:auto;height:auto;align-self:stretch;border:0;border-right:1px solid #dde1ea}.t{padding:12px;gap:6px}.t h3{font-size:15px}.chips{flex-wrap:nowrap;overflow-x:auto}.chips a{flex:none}}
""".strip()

HOME_JS = """
(function(){
  var q=document.getElementById('find'),shelves=[].slice.call(document.querySelectorAll('.shelf')),
      none=document.getElementById('none'),count=document.getElementById('count');
  function norm(s){return s.toLowerCase().replace(/[\\u2018\\u2019']/g,'').replace(/[^a-z0-9]+/g,' ').trim();}
  function filter(){
    var w=norm(q.value).split(' ').filter(Boolean),total=0;
    document.body.classList.toggle('searching',w.length>0);
    shelves.forEach(function(s){
      var n=0;
      [].forEach.call(s.querySelectorAll('li'),function(li){
        var hay=' '+norm(li.getAttribute('data-find'));
        var ok=w.every(function(x){return hay.indexOf(' '+x)>=0;});
        li.hidden=!ok;if(ok)n++;
      });
      s.hidden=!n;total+=n;
    });
    none.hidden=!w.length||total>0;
    count.textContent=w.length?total+(total===1?' page matches':' pages match'):'';
  }
  shelves.forEach(function(s){
    var b=s.querySelector('.all');if(!b)return;
    var label=b.textContent;
    b.addEventListener('click',function(){
      var open=s.classList.toggle('open');
      b.textContent=open?'Show fewer':label;b.setAttribute('aria-expanded',open);
      if(!open)s.scrollIntoView();
    });
  });
  q.addEventListener('input',filter);filter();
})();
""".strip()


def card_html(p):
    ask = p.get("ask")
    note = p.get("note")
    foot = " · ".join(x for x in (p["title"] if ask else "", note or "") if x)
    find = " ".join((p["title"], ask or "", p["blurb"]))
    return (f"<li data-find=\"{e(find)}\"><a class=\"c\" href=\"{e(p['slug'])}/\" title=\"{e(p['blurb'])}\">"
            f"<img src=\"{e(p['slug'])}/thumb.webp\" width=\"640\" height=\"336\" alt=\"\" loading=\"lazy\" decoding=\"async\">"
            f"<div class=\"t\"><h3>{e(ask or p['title'])}</h3>" + (f"<span>{e(foot)}</span>" if foot else "") + "</div></a></li>\n")


def index_html(cat):
    site = cat["site"]
    pages = [p for s in cat["sections"] for p in s["pages"]]
    names = [x["name"][0].lower() + x["name"][1:] if not x["name"].startswith("AI") else x["name"] for x in cat["sections"]]
    desc = f"{site['intro']} {len(pages)} pages on {', '.join(names[:-1])}, and {names[-1]}."
    out = ["<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
           "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">\n"
           f"<title>{e(site['title'])}</title>\n"
           f"<meta name=\"description\" content=\"{e(desc)}\">\n"
           f"<link rel=\"canonical\" href=\"{e(site['url'])}\">\n"
           "<link rel=\"icon\" href=\"favicon.svg\" type=\"image/svg+xml\">\n"
           "<meta name=\"theme-color\" content=\"#f5f6f9\">\n"
           f"<meta name=\"author\" content=\"{e(site['author'])}\">\n"
           "<meta property=\"og:type\" content=\"website\">\n"
           f"<meta property=\"og:title\" content=\"{e(site['title'])}\">\n"
           f"<meta property=\"og:description\" content=\"{e(desc)}\">\n"
           f"<meta property=\"og:url\" content=\"{e(site['url'])}\">\n"
           f"<meta property=\"og:image\" content=\"{e(site['url'])}card.jpg\">\n"
           "<meta property=\"og:image:width\" content=\"1200\">\n"
           "<meta property=\"og:image:height\" content=\"630\">\n"
           "<meta name=\"twitter:card\" content=\"summary_large_image\">\n"
           "<script>document.documentElement.className='js'</script>\n"
           f"{HOME_FONTS}\n<style>\n{HOME_CSS}\n</style>\n{analytics(site)}</head>\n<body>\n<div class=\"wrap\">\n"
           f"<header class=\"top\"><a class=\"mark\" href=\"./\">{e(site['title'])}</a>\n"
           f"<nav aria-label=\"Site\"><a href=\"{e(site['handbook'])}\">DS/ML Handbook</a>"
           f"<a href=\"{e(site['linkedin'])}\" rel=\"me noopener\">LinkedIn</a><a href=\"#suggest\">Suggest an idea</a></nav></header>\n"
           "<main>\n<h1>One idea per page, with a picture you can play with.</h1>\n"
           f"<input class=\"find\" id=\"find\" type=\"search\" aria-label=\"Search all {len(pages)} pages\" "
           f"placeholder=\"Search {len(pages)} pages\u2026\" autocomplete=\"off\">\n"
           "<p id=\"count\" role=\"status\" style=\"position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)\"></p>\n"
           "<nav class=\"chips\" aria-label=\"Sections\">"]
    for s in cat["sections"]:
        out.append(f"<a href=\"#{e(s['id'])}\">{e(SHORT.get(s['id'], s['name']))} · {len(s['pages'])}</a>")
    out.append("</nav>\n<p class=\"none\" id=\"none\" hidden>No pages match. Try one word.</p>\n")
    for s in cat["sections"]:
        # starter pages lead their shelf
        ordered = sorted(s["pages"], key=lambda p: not p.get("starter"))
        more = (f"<button type=\"button\" class=\"all\" aria-expanded=\"false\">See all {len(ordered)}</button>"
                if len(ordered) > SHOWN else "")
        out.append(f"<section class=\"shelf\" id=\"{e(s['id'])}\"><div class=\"head\"><h2>{e(s['name'])}</h2>{more}</div>\n<ul class=\"g\">\n")
        out.extend(card_html(p) for p in ordered)
        out.append("</ul></section>\n")
    ask_body = "What idea or question would you like explained?\n\n\n\nWhy does it matter to you? (optional)\n"
    issue = f"{site['repo']}/issues/new?" + urllib.parse.urlencode({"title": "Idea: ", "body": ask_body}, quote_via=urllib.parse.quote)
    mail = f"mailto:{site['email']}?" + urllib.parse.urlencode({"subject": "An idea for Explainers", "body": ask_body}, quote_via=urllib.parse.quote)
    out.append("<section class=\"suggest\" id=\"suggest\"><h2>Is there an idea you wish someone would explain?</h2>\n"
               "<p>Tell me what you are curious about.</p>\n"
               f"<div class=\"acts\"><a href=\"{e(issue)}\" rel=\"noopener\">Suggest on GitHub</a><a href=\"{e(mail)}\">Or send an email</a></div></section>\n"
               f"</main>\n<footer>\n<p>Curated by {e(site['author'])}. <a href=\"{e(site['github'])}\">GitHub</a></p>\n"
               "<p>These pages are for understanding. The health pages are not medical advice.</p>\n"
               f"</footer>\n</div>\n<script>\n{HOME_JS}\n</script>\n</body>\n</html>\n")
    return "".join(out)


def notfound_html(site):
    return ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
            f"<title>Page not found | {e(site['title'])}</title>\n<meta name=\"robots\" content=\"noindex\">\n"
            f"{HOME_FONTS}\n<style>\n{HOME_CSS}\n</style>\n{analytics(site)}</head>\n<body>\n<div class=\"wrap\">\n"
            "<h1>This page isn't here.</h1>\n<p style=\"margin-bottom:20px\">The address may have changed, or the page was never published.</p>\n"
            f"<p><a href=\"{e(site['url'])}\">Back to all explainers</a></p>\n</div>\n</body>\n</html>\n")


def main():
    args = sys.argv[1:]
    if len(args) > 1 or (args and args[0] in ("-h", "--help")):
        raise SystemExit(__doc__)
    cat = json.loads(read(os.path.join(ROOT, "tools", "catalog.json")))
    site = cat["site"]
    pages = [p for s in cat["sections"] for p in s["pages"]]
    slugs = [p["slug"] for p in pages]
    dup = sorted({s for s in slugs if slugs.count(s) > 1})
    if dup:
        raise SystemExit(f"catalog repeats a slug: {dup}")

    by_id, by_title = {}, {}
    if args:
        for f in sorted(glob.glob(os.path.join(args[0], "*", "index.html"))):
            if "artifact-type/" in read(f):
                continue  # not a self-contained page
            by_id[os.path.basename(os.path.dirname(f))] = f
            by_title.setdefault(split(f)[1], []).append(f)

    built, kept, missing = [], [], []
    for p in pages:
        src = by_id.get(p.get("artifact", ""))
        if not src:
            hits = by_title.get(p.get("source_title", p["title"]), [])
            if len(hits) > 1:
                raise SystemExit(f"{p['title']}: {len(hits)} saved pages share this title; set \"artifact\" in the catalog")
            src = hits[0] if hits else None
        if src:
            base, _, lead, attrs, body = split(src)
            if PRIVATE.search(body):
                raise SystemExit(f"{p['title']}: links to a private page")
            write(f"{p['slug']}/index.html", page_html(site, p, base, lead, attrs, body))
            built.append(p["slug"])
        elif os.path.exists(os.path.join(ROOT, p["slug"], "index.html")):
            kept.append(p["slug"])
            path = os.path.join(ROOT, p["slug"], "index.html")
            old = read(path)
            new = re.sub(r'<script data-goatcounter=[^>]*></script>\n', "", old).replace("</head>", analytics(site) + "</head>", 1)
            if new != old:
                write(f"{p['slug']}/index.html", new)
        else:
            missing.append(p["title"])
    if missing:
        raise SystemExit(f"in the catalog but not supplied and not in the repository: {missing}")

    write("index.html", index_html(cat))
    write("404.html", notfound_html(site))
    print(f"home page: {len(pages)} pages in {len(cat['sections'])} sections")
    print(f"pages rebuilt: {len(built)}; kept as they were: {len(kept)}")
    no_pic = [s for s in slugs if not os.path.exists(os.path.join(ROOT, s, "thumb.webp"))]
    if no_pic:
        print(f"no preview picture yet (run tools/shots.py): {', '.join(no_pic)}")


if __name__ == "__main__":
    main()
