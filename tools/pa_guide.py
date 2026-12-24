#!/usr/bin/env python3
"""Build "The Product Analytics Field Guide" page from its markdown files.

usage: python3 tools/pa_guide.py [saved-folder]   (default: saved)

The guide lives in product-analytics-field-guide/:

  stages/NN-id.md    one file per stage of the product analytics loop. Front matter:
                       number, id, name, question, icon,
                       explainers (comma-separated slugs of pages on this site, may be empty)
                     then an intro paragraph, a "## Best practices" list and a
                     "## Methods and tools" list.
  library/NN-id.md   one file per recommended read. Front matter:
                       title, source, url,
                       stage  (a stage id),
                       type   engineering | paper | guide | book | tool
                       level  start | practitioner | deep
                       added  month it was added, e.g. 2026-12
                       date   optional publication or update label
                       pick   optional positive integer for the editor's reading order
                       question, focus, exercise   optional reading notes, supplied together
                     then one or two sentences, in your own words, on why it is worth reading.

The script writes the page to <saved-folder>/product-analytics-field-guide/index.html and
rewrites product-analytics-field-guide/README.md. Then run `python3 tools/build.py saved`.
"""
import glob
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "product-analytics-field-guide"
DIR = os.path.join(ROOT, SLUG)
SITE = "https://anilkumaroleti.github.io/Explainers/" + SLUG + "/"
REPO = "https://github.com/AnilkumarOleti/Explainers/tree/main/" + SLUG
TYPES = {"engineering": "Engineering blog", "paper": "Paper", "guide": "Guide", "book": "Book", "tool": "Open-source tool"}
LEVELS = {"start": "Start here", "practitioner": "Practitioner", "deep": "Deep dive"}
HUES = ["#2F6FED", "#0E9F6E", "#D97706", "#7C3AED", "#DB2777", "#0891B2", "#65A30D", "#B45309", "#E11D48"]


def front(path):
    text = open(path, encoding="utf8").read()
    if not text.startswith("---\n"):
        raise SystemExit(f"{path}: no front matter")
    head, body = text[4:].split("\n---\n", 1)
    meta = {}
    for line in head.splitlines():
        if line.strip():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
    return meta, body.strip()


def bullets(body, heading):
    m = re.search(r"^## " + re.escape(heading) + r"\s*\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    if not m:
        return []
    return [l[2:].strip() for l in m.group(1).splitlines() if l.startswith("- ")]


def load():
    catalog = json.load(open(os.path.join(ROOT, "tools", "catalog.json"), encoding="utf8"))
    pages = {p["slug"]: p for sec in catalog["sections"] for p in sec["pages"]} if "sections" in catalog else {}
    stages = []
    for path in sorted(glob.glob(os.path.join(DIR, "stages", "*.md"))):
        m, body = front(path)
        for k in ("number", "id", "name", "question", "icon"):
            if not m.get(k):
                raise SystemExit(f"{path}: missing {k}")
        intro = body.split("\n## ", 1)[0].strip()
        ex = []
        for s in [x.strip() for x in m.get("explainers", "").split(",") if x.strip()]:
            p = pages.get(s)
            if not p:
                raise SystemExit(f"{path}: explainer '{s}' is not in tools/catalog.json")
            ex.append({"slug": s, "title": p["title"], "blurb": p.get("ask") or p.get("blurb", "")})
        stages.append({"n": int(m["number"]), "id": m["id"], "name": m["name"], "q": m["question"], "icon": m["icon"],
                       "intro": intro, "practices": bullets(body, "Best practices"),
                       "methods": bullets(body, "Methods and tools"), "explainers": ex})
    stages.sort(key=lambda s: s["n"])
    for i, s in enumerate(stages):
        s["hue"] = HUES[i % len(HUES)]
    ids = {s["id"] for s in stages}
    reads = []
    for path in sorted(glob.glob(os.path.join(DIR, "library", "*.md"))):
        m, body = front(path)
        for k in ("title", "source", "url", "stage", "type", "level"):
            if not m.get(k):
                raise SystemExit(f"{path}: missing {k}")
        if m["stage"] not in ids:
            raise SystemExit(f"{path}: stage must be one of {', '.join(sorted(ids))}")
        if m["type"] not in TYPES or m["level"] not in LEVELS:
            raise SystemExit(f"{path}: type must be one of {', '.join(TYPES)}; level one of {', '.join(LEVELS)}")
        read = {"id": os.path.basename(path)[:-3], "title": m["title"], "source": m["source"], "url": m["url"],
                "stage": m["stage"], "type": m["type"], "level": m["level"], "why": body}
        if m.get("date"):
            read["date"] = m["date"]
        if m.get("pick"):
            if not m["pick"].isdecimal() or int(m["pick"]) < 1:
                raise SystemExit(f"{path}: pick must be a positive integer")
            read["pick"] = int(m["pick"])
        notes = ("question", "focus", "exercise")
        if any(m.get(k) for k in notes):
            if not all(m.get(k) for k in notes):
                raise SystemExit(f"{path}: provide question, focus and exercise together")
            read.update({k: m[k] for k in notes})
        reads.append(read)
    return stages, reads


CSS = r"""
:root{--paper:#F6F3EC;--card:#FFFDF8;--ink:#14213D;--soft:#45506A;--muted:#676e80;--line:#E2DCCF;--navy:#0F1B33;--gold:#F2B84B;color-scheme:light}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{max-width:1160px;margin:0 auto;padding:0 20px}
header.hero{background:var(--navy);color:#F4F1EA;padding:56px 0 40px;position:relative;overflow:hidden}
header.hero:after{content:"";position:absolute;inset:auto -120px -160px auto;width:420px;height:420px;border-radius:50%;border:1px dashed rgba(242,184,75,.35)}
.kicker{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);font-weight:700}
h1{font:700 clamp(32px,5.2vw,56px)/1.05 Georgia,'Times New Roman',serif;margin:12px 0 14px;letter-spacing:-.01em}
.lede{max-width:760px;font-size:clamp(16px,2vw,19px);color:#CFD6E4;margin:0}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.stat{border:1px solid rgba(255,255,255,.18);border-radius:999px;padding:6px 14px;font-size:14px;color:#E7EBF3}
.stat b{color:var(--gold)}
header.hero:after{pointer-events:none}
.shortcuts{display:flex;gap:10px 24px;flex-wrap:wrap;margin-top:18px}
.shortcuts a{color:var(--gold);text-underline-offset:4px;font-size:15px;font-weight:650}
section{padding:44px 0}
h2{font:700 clamp(24px,3.2vw,34px)/1.15 Georgia,serif;margin:0 0 8px}
.sub{color:var(--soft);margin:0 0 22px;max-width:760px}
.loopgrid{display:grid;grid-template-columns:minmax(300px,500px) 1fr;gap:28px;align-items:start}
@media (max-width:860px){.loopgrid{grid-template-columns:1fr}}
.ringbox{position:sticky;top:12px}
@media (max-width:860px){.ringbox{position:static;max-width:560px;margin:0 auto}}
svg.ring{width:100%;height:auto;display:block}
.node{cursor:pointer}
.node circle.dot{transition:r .2s}
.node:hover circle.dot,.node:focus circle.dot{r:31}
.node:focus{outline:none}
.node:focus-visible circle.halo{stroke:var(--ink);stroke-width:3}
.node text{pointer-events:none}
.hint{font-size:13px;color:var(--muted);text-align:center;margin:8px 0 0}
.panel{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:26px 26px 22px;box-shadow:0 1px 0 rgba(20,33,61,.04),0 12px 32px -18px rgba(20,33,61,.25);border-top:6px solid var(--hue,#2F6FED)}
.pstage{font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--hue)}
.pq{font:700 clamp(24px,3vw,32px)/1.15 Georgia,serif;margin:6px 0 10px}
.pintro{color:var(--soft);margin:0 0 18px}
h3{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:22px 0 10px}
ul.prac{list-style:none;padding:0;margin:0;display:grid;gap:8px}
ul.prac label{display:flex;gap:12px;align-items:flex-start;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:#fff;cursor:pointer;transition:background .15s,border-color .15s}
ul.prac input{appearance:none;flex:none;width:20px;height:20px;margin:2px 0 0;border:2px solid #B9B2A3;border-radius:6px;display:grid;place-content:center;cursor:pointer;background:#fff}
ul.prac input:checked{background:var(--hue);border-color:var(--hue)}
ul.prac input:checked:after{content:"";width:6px;height:10px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}
ul.prac input:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
ul.prac label.on{background:color-mix(in srgb,var(--hue) 7%,#fff);border-color:color-mix(in srgb,var(--hue) 35%,#fff)}
code{font:13px ui-monospace,SFMono-Regular,Menlo,monospace;background:#EFEBE1;padding:1px 5px;border-radius:5px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{font-size:13.5px;padding:5px 11px;border-radius:999px;background:#EFEBE1;color:var(--ink)}
.tryrow{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}
a.try{display:block;text-decoration:none;padding:12px 14px;border-radius:12px;background:var(--navy);color:#fff}
a.try b{display:block;font-size:15px}
a.try span{display:block;font-size:13px;color:#C9D1E0;margin-top:3px;line-height:1.4}
a.try:hover{background:#1C2C4F}
.reads{display:grid;gap:10px}
.panel,.entry,.reads,.libgrid{min-width:0}
.entry{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:14px;background:#fff;overflow-wrap:anywhere}
.entry:hover,.entry:focus-within{border-color:var(--hue)}
a.read{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 10px;text-decoration:none;padding:14px 15px;align-content:start;flex:1;border-radius:13px}
a.read:hover .t{text-decoration:underline;text-underline-offset:3px}
a.read .t{font-weight:650;line-height:1.3}
a.read .s{font-size:13px;color:var(--muted);grid-column:1}
a.read .w{font-size:14px;color:var(--soft);grid-column:1/-1;margin-top:2px}
a.read .lv{grid-row:1/3;grid-column:2;align-self:start;font-size:11.5px;font-weight:700;letter-spacing:.04em;padding:3px 8px;border-radius:999px;white-space:nowrap}
.lv-start{background:#DCF3E7;color:#0B6B47}.lv-practitioner{background:#E3EAFD;color:#1E4FB8}.lv-deep{background:#F6E3F0;color:#9A1F6B}
.navbtns{display:flex;justify-content:space-between;margin-top:20px;gap:10px}
button{font:inherit}
.btn{border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 16px;cursor:pointer;color:var(--ink);font-weight:600;font-size:14px}
.btn:hover{border-color:var(--ink)}
.btn:focus-visible,.fchip:focus-visible,a:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.score{display:grid;gap:10px;background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px}
.srow{display:grid;grid-template-columns:200px 1fr 48px;gap:12px;align-items:center;font-size:14.5px;cursor:pointer;background:none;border:0;padding:4px 0;text-align:left;color:var(--ink)}
.srow:hover .sname{text-decoration:underline}
.bar{height:12px;border-radius:999px;background:#ECE7DC;overflow:hidden}
.bar i{display:block;height:100%;border-radius:999px;transition:width .35s}
.snum{font-variant-numeric:tabular-nums;color:var(--muted);text-align:right}
.verdict{margin:6px 0 0;padding:14px 16px;border-radius:14px;background:#EFEBE1;font-size:15px}
@media (max-width:520px){.srow{grid-template-columns:110px 1fr 40px}}
.filters{display:grid;gap:10px;margin-bottom:18px}
.frow{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.flabel{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);width:68px;font-weight:700}
.fchip{border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;font-size:13.5px;cursor:pointer;color:var(--ink)}
.fchip[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
input.search{width:100%;max-width:420px;padding:10px 14px;border-radius:12px;border:1px solid var(--line);font:inherit;background:#fff}
.count{font-size:14px;color:var(--muted);margin:4px 0 12px}
.libgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}
.libgrid .entry{border-left:5px solid var(--hue)}
.pick{display:inline-block;color:#754600;font-weight:700;margin-right:6px}
summary{cursor:pointer;font-weight:650;line-height:1.45}
summary:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.notes{border-top:1px solid #ECE7DC;padding:0 15px;font-size:14px;color:var(--soft)}
.notes summary{color:var(--ink);padding:11px 0;font-size:13.5px}
.notes summary::marker,.more summary::marker{color:var(--hue)}
.notes p{margin:0 0 14px}
.notes b{display:block;color:var(--ink);font-size:13px;margin-bottom:2px}
.more>summary{padding:14px 3px 5px;font-size:15px}
.more[open]>summary{margin-bottom:10px}
@media(max-width:520px){
 .wrap{padding:0 14px}.panel{padding:18px 14px}.libgrid{grid-template-columns:minmax(0,1fr)}
 .navbtns{flex-wrap:wrap}.flabel{width:100%}.fchip{min-height:36px}
 a.read{grid-template-columns:minmax(0,1fr)}a.read .lv{grid-column:1;grid-row:1;justify-self:start}
 .shortcuts{gap:8px 16px}
}
.tag{font-size:12px;color:var(--muted)}
.grow{background:var(--navy);color:#E9EDF5;border-radius:22px;padding:28px}
.grow h2{color:#fff}
.grow ol{margin:10px 0 0;padding-left:20px}
.grow li{margin:6px 0}
.grow a{color:var(--gold)}
.grow code{background:#22314F;color:#F4F1EA}
.empty{color:var(--muted);font-style:italic}
@media (max-width:560px){svg[data-xp="1"]{min-width:451px!important;max-width:none!important}:has(>svg[data-xp="1"]){overflow-x:auto!important;overflow-y:hidden;-webkit-overflow-scrolling:touch}:has(>svg[data-xp="1"])>:is(p,figcaption,h2,h3,h4,ul,.deep-h){position:sticky;left:0}}nav.shortcuts a{display:inline-block;min-height:26px}@media (max-width:560px){.loopgrid{grid-template-columns:minmax(0,1fr)}.ringbox{min-width:0;max-width:100%}}
"""

JS = r"""
const S=DATA.stages, R=DATA.reads, LV=DATA.levels, TY=DATA.types;
const $=s=>document.querySelector(s), esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const md=t=>esc(t).replace(/`([^`]+)`/g,'<code>$1</code>');
let store={};try{store=JSON.parse(localStorage.getItem('pafg')||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem('pafg',JSON.stringify(store))}catch(e){}};
const done=id=>(store[id]||[]);
let cur=0;
function readCard(r,showStage){
 const st=S.find(s=>s.id===r.stage);
 const meta=[r.source,r.date,TY[r.type],showStage&&st.name].filter(Boolean).map(esc).join(' · ');
 const pick=r.pick?`<span class="pick">★ Pick ${r.pick}</span>`:'';
 const notes=r.exercise?`<details class="notes"><summary>${esc(r.question)}</summary>
   <p><b>Where to look</b>${esc(r.focus)}</p><p><b>Try it</b>${esc(r.exercise)}</p></details>`:'';
 return `<article class="entry" style="--hue:${st.hue}">
  <a class="read" href="${esc(r.url)}" target="_blank" rel="noopener">
  <span class="t">${esc(r.title)} <span aria-hidden="true">↗</span></span><span class="lv lv-${r.level}">${LV[r.level]}</span>
  <span class="s">${pick}${meta}</span><span class="w">${esc(r.why)}</span></a>${notes}</article>`;
}
const byLevel=(a,b)=>Object.keys(LV).indexOf(a.level)-Object.keys(LV).indexOf(b.level);
function stageReads(s){
 const rs=R.filter(r=>r.stage===s.id).sort((a,b)=>(a.pick||Infinity)-(b.pick||Infinity)||byLevel(a,b));
 const cards=rows=>`<div class="reads">${rows.map(r=>readCard(r)).join('')}</div>`;
 const first=rs.length>5?3:rs.length;
 const more=rs.length>first?`<details class="more"><summary>${rs.length-first} more reads in ${esc(s.name)}</summary>${cards(rs.slice(first))}</details>`:'';
 return `<h3>Read (${rs.length})</h3>${cards(rs.slice(0,first))}${more}`;
}
function ring(){const svg=$('#ring'),cx=260,cy=260,rad=140,n=8,OR=212,AA=-22.5;let h='';
 const pt=(a,r)=>[cx+r*Math.cos(a*Math.PI/180),cy+r*Math.sin(a*Math.PI/180)];
 h+=`<circle cx="${cx}" cy="${cy}" r="${rad}" fill="none" stroke="#D8D1C2" stroke-width="2"/>`;
 h+=`<circle cx="${cx}" cy="${cy}" r="${OR}" fill="none" stroke="${S[8].hue}" stroke-width="1.5" stroke-dasharray="4 6" opacity=".7"/>`;
 for(let i=0;i<n;i++){const [x1,y1]=pt(-90+i*45+11,rad),[x2,y2]=pt(-90+(i+1)*45-11,rad);
  h+=`<path d="M${x1},${y1} A${rad},${rad} 0 0 1 ${x2},${y2}" fill="none" stroke="#B9B09D" stroke-width="2" marker-end="url(#arr)"/>`}
 h+=`<text x="${cx}" y="${cy-6}" text-anchor="middle" font-family="Georgia,serif" font-size="20" font-weight="700" fill="#14213D">A better</text><text x="${cx}" y="${cy+18}" text-anchor="middle" font-family="Georgia,serif" font-size="20" font-weight="700" fill="#14213D">product decision</text>`;
 S.forEach((s,i)=>{let x,y,lx,ly,anc='middle';
  if(i<8){const a=-90+i*45;[x,y]=pt(a,rad);const c=Math.cos(a*Math.PI/180);[lx,ly]=pt(a,rad+48);ly+=5;
   if(c>0.3)anc='start';else if(c<-0.3)anc='end';if(Math.abs(c)<=0.3){ly+=(Math.sin(a*Math.PI/180)<0?-2:8)}}
  else{[x,y]=pt(AA,OR);lx=x+44;ly=y+5;anc="start"}
  const pct=s.practices.length?done(s.id).length/s.practices.length:0, C=2*Math.PI*34;
  h+=`<g class="node" tabindex="0" role="button" data-i="${i}" aria-label="Stage ${s.n}: ${esc(s.name)}. ${esc(s.q)}">`+
   `<circle class="halo" cx="${x}" cy="${y}" r="39" fill="#F6F3EC" stroke="#E2DCCF" stroke-width="1"/>`+
   `<circle cx="${x}" cy="${y}" r="34" fill="none" stroke="${s.hue}" stroke-opacity=".18" stroke-width="5"/>`+
   `<circle cx="${x}" cy="${y}" r="34" fill="none" stroke="${s.hue}" stroke-width="5" stroke-linecap="round" stroke-dasharray="${C*pct} ${C}" transform="rotate(-90 ${x} ${y})"/>`+
   `<circle class="dot" cx="${x}" cy="${y}" r="28" fill="${i===cur?s.hue:'#fff'}" stroke="${s.hue}" stroke-width="2"/>`+
   `<text x="${x}" y="${y+8}" text-anchor="middle" font-size="22">${s.icon}</text>`+
   `<text x="${lx}" y="${ly}" text-anchor="${anc}" font-size="15.5" font-weight="${i===cur?800:600}" fill="${i===cur?s.hue:'#14213D'}">${s.n}. ${esc(s.name)}</text></g>`;});
 svg.innerHTML=`<defs><marker id="arr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,1 L8,5 L0,9z" fill="#B9B09D"/></marker></defs>`+h;
 svg.querySelectorAll('.node').forEach(g=>{const go=()=>{show(+g.dataset.i,true)};g.addEventListener('click',go);g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})});}
function show(i,scroll,remember=true){cur=i;const s=S[i];const p=$('#panel');p.style.setProperty('--hue',s.hue);
 const d=done(s.id);
 p.innerHTML=`<div class="pstage">Stage ${s.n} of ${S.length} · ${esc(s.name)}${s.id==='ai'?' · runs through every stage':''}</div><div class="pq">${s.icon} ${esc(s.q)}</div><p class="pintro">${esc(s.intro)}</p>`+
 `<h3>Best practices <span style="text-transform:none;letter-spacing:0;font-weight:500">· tick what your team already does</span></h3><ul class="prac">${s.practices.map((t,k)=>`<li><label class="${d.includes(k)?'on':''}"><input type="checkbox" data-k="${k}" ${d.includes(k)?'checked':''}><span>${md(t)}</span></label></li>`).join('')}</ul>`+
 `<h3>Methods and tools</h3><div class="chips">${s.methods.map(m=>`<span class="chip">${esc(m)}</span>`).join('')}</div>`+
 (s.explainers.length?`<h3>Play with it on this site</h3><div class="tryrow">${s.explainers.map(e=>`<a class="try" href="../${e.slug}/"><b>${esc(e.title)} →</b><span>${esc(e.blurb)}</span></a>`).join('')}</div>`:'')+
 stageReads(s)+
 `<div class="navbtns"><button class="btn" id="prev">← ${esc(S[(i+S.length-1)%S.length].name)}</button><button class="btn" id="next">${esc(S[(i+1)%S.length].name)} →</button></div>`;
 p.querySelectorAll('input[type=checkbox]').forEach(c=>c.addEventListener('change',()=>{const k=+c.dataset.k;let a=done(s.id).filter(x=>x!==k);if(c.checked)a.push(k);store[s.id]=a;save();c.closest('label').classList.toggle('on',c.checked);ring();score()}));
 $('#prev').onclick=()=>show((i+S.length-1)%S.length,true);$('#next').onclick=()=>show((i+1)%S.length,true);
 ring();if(scroll&&(window.innerWidth<=860||p.getBoundingClientRect().top<0))p.scrollIntoView({behavior:'smooth',block:'start'});
 if(remember)try{history.replaceState(null,'','#'+s.id)}catch(e){}}
function score(){const tot=S.reduce((a,s)=>a+s.practices.length,0),got=S.reduce((a,s)=>a+done(s.id).length,0);
 let weakest=null;S.forEach(s=>{const f=done(s.id).length/s.practices.length;if(!weakest||f<weakest.f)weakest={s,f}});
 $('#score').innerHTML=S.map((s,i)=>{const n=done(s.id).length,m=s.practices.length;return `<button class="srow" data-i="${i}"><span class="sname">${s.icon} ${esc(s.name)}</span><span class="bar"><i style="width:${100*n/m}%;background:${s.hue}"></i></span><span class="snum">${n}/${m}</span></button>`}).join('')+
 `<p class="verdict">${got===0?'Tick the practices your team already follows in each stage above, and your profile builds here. Nothing leaves your browser.':`<b>${got} of ${tot}</b> practices in place. Your thinnest stage is <b>${esc(weakest.s.name)}</b>, so start the reading there: <a href="#${weakest.s.id}" data-go="${S.indexOf(weakest.s)}">open it →</a>`}</p>`+
 (got?`<div><button class="btn" id="reset">Clear my ticks</button></div>`:'');
 $('#score').querySelectorAll('.srow').forEach(b=>b.onclick=()=>{show(+b.dataset.i);$('#loop').scrollIntoView({behavior:'smooth'})});
 const g=$('#score [data-go]');if(g)g.onclick=e=>{e.preventDefault();show(+g.dataset.go);$('#loop').scrollIntoView({behavior:'smooth'})};
 const r=$('#reset');if(r)r.onclick=()=>{store={};save();show(cur);score()};}
const defaults={list:'all',stage:'all',level:'all',type:'all',q:''};
const F={...defaults};
function chips(el,key,opts){el.innerHTML=`<span class="flabel">${key}</span>`+[['all','All'],...opts].map(([v,l])=>`<button class="fchip" data-v="${v}" aria-pressed="${F[key]===v}">${esc(l)}</button>`).join('');
 el.querySelectorAll('.fchip').forEach(b=>b.onclick=()=>{
   F[key]=b.dataset.v;
   el.querySelectorAll('.fchip').forEach(c=>c.setAttribute('aria-pressed',String(c===b)));
   if(key==='list')try{history.replaceState(null,'','#'+(F.list==='all'?'library':F.list))}catch(e){}
   lib();
 })}
function lib(){
 const q=F.q.trim().toLowerCase();
 const rs=R.filter(r=>(F.list==='all'||(F.list==='picks'?r.pick:r.exercise))&&
   ['stage','level','type'].every(k=>F[k]==='all'||r[k]===F[k])&&
   (!q||[r.title,r.source,r.why,r.question,r.focus,r.exercise].join(' ').toLowerCase().includes(q)));
 rs.sort(F.list==='picks'?(a,b)=>a.pick-b.pick:
   (a,b)=>S.findIndex(s=>s.id===a.stage)-S.findIndex(s=>s.id===b.stage)||byLevel(a,b));
 $('#count').textContent=`${rs.length} of ${R.length} reads`;
 $('#lib').innerHTML=rs.map(r=>readCard(r,true)).join('')||'<p class="empty">No reads match. Try fewer filters.</p>'}
function filters(){
 chips($('#flist'),'list',[['picks','Editor’s picks'],['exercises','With exercises']]);
 chips($('#fstage'),'stage',S.map(s=>[s.id,s.icon+' '+s.name]));
 chips($('#flevel'),'level',Object.entries(LV));
 chips($('#ftype'),'type',Object.entries(TY));
 $('#q').value=F.q;
 lib();
}
$('#q').addEventListener('input',e=>{F.q=e.target.value;lib()});
function openList(id){
 Object.assign(F,defaults,{list:id==='library'?'all':id});
 filters();
 $('#library').focus({preventScroll:true});
 $('#library').scrollIntoView({block:'start'});
}
const hash=()=>location.hash.slice(1);
function route(){
 const id=hash(),index=S.findIndex(s=>s.id===id);
 if(['library','picks','exercises'].includes(id))openList(id);
 else if(index>=0&&index!==cur)show(index);
}
show(Math.max(0,S.findIndex(s=>s.id===hash())),false,false);score();filters();
window.addEventListener('hashchange',route);
document.querySelectorAll('.shortcuts a').forEach(a=>a.addEventListener('click',e=>{
 if(a.hash===location.hash){e.preventDefault();openList(hash())}
}));
if(['picks','exercises','library'].includes(hash()))route();
"""


def page(stages, reads):
    companies = sorted({r["source"].split(" ")[0].rstrip(",") for r in reads})
    picks = sum(bool(r.get("pick")) for r in reads)
    exercises = sum(bool(r.get("exercise")) for r in reads)
    data = {"stages": stages, "reads": reads, "levels": LEVELS, "types": TYPES}
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Product Analytics Field Guide</title>
<style>{CSS}</style></head>
<body>
<main id="xp-main" style="display:contents">
<header class="hero"><div class="wrap">
<div class="kicker">Product analytics · end to end</div>
<h1>The Product Analytics Field Guide</h1>
<p class="lede">Follow a click from the screen to a product decision. See why Uber changed how it counts impressions, how Skype lost low ratings and how Etsy measures a quarter’s worth of launches.</p>
<div class="stats"><span class="stat"><b>{len(stages)}</b> stages</span><span class="stat"><b>{sum(len(s['practices']) for s in stages)}</b> best practices</span><span class="stat"><b>{len(reads)}</b> reads</span><span class="stat"><b>{len(companies)}</b> sources</span></div>
<nav class="shortcuts" aria-label="Reading lists"><a href="#picks">{picks} editor’s picks →</a><a href="#exercises">{exercises} reads with exercises →</a><a href="#library">Full library →</a></nav>
</div></header>

<section id="loop"><div class="wrap">
<h2>The loop</h2>
<p class="sub">Product analytics is a cycle, not a pipeline. Each decision changes the product, and that creates new data to collect. Pick a stage to see its key question, what good teams do, the methods they use and what to read. AI now runs through every stage, so it sits on the outer ring.</p>
<div class="loopgrid">
<div class="ringbox"><svg data-xp="1" class="ring" id="ring" viewBox="-80 50 720 430" role="group" aria-label="The product analytics loop"></svg><p class="hint">Click or tab to a stage. The coloured arc fills as you tick practices.</p></div>
<div class="panel" id="panel" aria-live="polite"></div>
</div></div></section>

<section id="profile" style="padding-top:8px"><div class="wrap">
<h2>Where is your team?</h2>
<p class="sub">A quick self-check built from your ticks above. Use it to choose where to start: the weakest stage is usually where one good read pays off most.</p>
<div class="score" id="score"></div>
</div></section>

<section id="library" tabindex="-1" aria-labelledby="library-heading"><div class="wrap">
<h2 id="library-heading">The library</h2>
<p class="sub">Open a title for the original source. Expand a question for reading notes and a practical exercise. <b>Start here</b> assumes no background, <b>Practitioner</b> assumes hands-on experience and <b>Deep dive</b> explores the methods in detail.</p>
<div class="filters"><div class="frow" id="flist"></div><div class="frow" id="fstage"></div><div class="frow" id="flevel"></div><div class="frow" id="ftype"></div>
<input class="search" id="q" type="search" placeholder="Search titles, companies, ideas…" aria-label="Search the library"></div>
<div class="count" id="count" aria-live="polite"></div>
<div class="libgrid" id="lib"></div>
</div></section>

<section><div class="wrap"><div class="grow">
<h2>Grow this guide</h2>
<p>This guide is meant to be read together. Each month, choose one stage and read one <i>Start here</i> piece and one <i>Practitioner</i> piece together. Ask one person to bring a worked example from their product.</p>
<p>To suggest a read, add a short markdown file to <a href="{REPO}/library">the library folder</a> on GitHub. Include the title, source, link, stage, type and level. Explain in one or two sentences why it’s worth reading. Details are in <a href="{REPO}">the folder's README</a>.</p>
</div></div></section>
</main>
<script>const DATA={blob};</script>
<script>{JS}</script>
</body></html>
"""


def readme(stages, reads):
    out = [f"# 🧭 The Product Analytics Field Guide\n\n**Read it here: {SITE}**\n",
           "Follow a raw event through nine stages of product analytics. Explore the practices at each stage "
           f"and {len(reads)} hand-picked reads from teams that do product analytics well. On the page you can tick the practices your team "
           "already follows to see where to start, and filter by reading list, stage, level and type.\n",
           f"[Editor’s picks]({SITE}#picks) · [Reads with exercises]({SITE}#exercises) · [Full library]({SITE}#library)\n",
           "## The stages\n"]
    for s in stages:
        n = sum(1 for r in reads if r["stage"] == s["id"])
        out.append(f"{s['n']}. {s['icon']} **{s['name']}**: {s['q']} ({n} reads, [stage file](stages/{s['n']:02d}-{s['id']}.md))")
    out.append("\n## The library\n")
    for s in stages:
        out.append(f"### {s['icon']} {s['name']}\n")
        out.append("| Read | Source | Level | Why read it |\n|---|---|---|---|")
        for r in [r for r in reads if r["stage"] == s["id"]]:
            out.append(f"| [{r['title']}]({r['url']}) | {r['source']} | {LEVELS[r['level']]} | {r['why'].replace('|', '/')} |")
        out.append("")
    out.append("""## Add a read or change a stage

1. To add a read, create `library/NN-short-name.md`, where `NN` is the stage number. Start it with the front matter fields listed at the top of [`tools/pa_guide.py`](../tools/pa_guide.py), then write one or two sentences, in your own words, on why it is worth reading. Link to the original; don't copy its text.
   Optional fields include `date` for a publication or update label and `pick` for a positive reading-order number. Add `question`, `focus` and `exercise` together to give readers a question to expand, a passage to look for and a practical check to try.
2. To change a stage's practices, methods or the explainers it links to, edit its file in `stages/`.
3. From the repository root, run `python3 tools/pa_guide.py && python3 tools/build.py saved`.
4. Publish: `git push origin main main:gh-pages`.

This README is rewritten by `tools/pa_guide.py`, so edit the stage and library files rather than this list.
""")
    return "\n".join(out)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "saved")
    stages, reads = load()
    os.makedirs(os.path.join(out, SLUG), exist_ok=True)
    with open(os.path.join(out, SLUG, "index.html"), "w", encoding="utf8") as f:
        f.write(page(stages, reads))
    with open(os.path.join(DIR, "README.md"), "w", encoding="utf8") as f:
        f.write(readme(stages, reads))
    print(f"{len(stages)} stages, {len(reads)} reads -> {os.path.join(out, SLUG, 'index.html')}")


if __name__ == "__main__":
    main()
