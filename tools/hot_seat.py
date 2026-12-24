#!/usr/bin/env python3
"""Build "The Hot Seat" page from its question files.

usage: python3 tools/hot_seat.py [saved-folder]   (default: saved)

Each question lives in the-hot-seat/takes/NN-short-name.md: a small front matter block, then
(for answered questions) the take in markdown. Fields:

  number   order on the page
  theme    people | work | learning | society | personal
  question the question, one line
  nudge    optional second line under the question
  spice    1 to 5, how contested it is
  status   open | answered
  asked    optional date the take was written
  verdict  answered questions only: the one-line call shown big when the card flips

The script writes the page to <saved-folder>/the-hot-seat/index.html and rewrites
the-hot-seat/README.md (the list GitHub shows for the folder). Then run
`python3 tools/build.py saved` as for any other page.
"""
import glob
import html
import json
import os
import sys

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "the-hot-seat")
SITE = "https://anilkumaroleti.github.io/Explainers/the-hot-seat/"
THEMES = {
    "people": ("People & traits", "🧠"),
    "work": ("Work & careers", "💼"),
    "learning": ("Learning & thinking", "📚"),
    "society": ("Society & value", "🌍"),
    "personal": ("Just for you", "🪞"),
}


def load():
    qs = []
    for path in sorted(glob.glob(os.path.join(DIR, "takes", "*.md"))):
        text = open(path, encoding="utf8").read()
        if not text.startswith("---\n"):
            raise SystemExit(f"{path}: no front matter")
        head, body = text[4:].split("\n---\n", 1)
        q = {}
        for line in head.splitlines():
            if line.strip():
                k, _, v = line.partition(":")
                q[k.strip()] = v.strip()
        for k in ("number", "theme", "question", "spice", "status"):
            if not q.get(k):
                raise SystemExit(f"{path}: missing {k}")
        if q["theme"] not in THEMES:
            raise SystemExit(f"{path}: theme must be one of {', '.join(THEMES)}")
        if q["status"] == "answered" and not (q.get("verdict") and body.strip()):
            raise SystemExit(f"{path}: an answered question needs a verdict and a take")
        q["number"], q["spice"] = int(q["number"]), max(1, min(5, int(q["spice"])))
        q["file"] = os.path.basename(path)
        q["html"] = markdown.markdown(body, extensions=["tables", "sane_lists"]) if body.strip() else ""
        qs.append(q)
    qs.sort(key=lambda q: q["number"])
    return qs


CSS = r"""
:root{--bg:#15110E;--bg2:#1F1914;--line:#3A2F26;--ink:#F6EEE3;--soft:#CBBFB0;--muted:#A3968A;--paper:#FBF4E6;--paper-ink:#2A211B;--hot:#d42d08;--hot2:#FF7A55;--gold:#FFC24B;color-scheme:dark}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:radial-gradient(1200px 600px at 80% -10%,#3A1E12 0,transparent 60%),var(--bg);color:var(--ink);font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;line-height:1.55;-webkit-font-smoothing:antialiased;min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding:0 clamp(16px,4vw,36px)}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:8px}
header{padding:clamp(36px,7vw,80px) 0 28px}
.kick{font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
h1{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:clamp(2.8rem,8vw,5.6rem);line-height:.95;margin:.25em 0 .2em;letter-spacing:-.02em}
h1 .flame{display:inline-block;animation:flick 1.6s ease-in-out infinite;transform-origin:50% 90%}
@keyframes flick{0%,100%{transform:rotate(-4deg) scale(1)}50%{transform:rotate(4deg) scale(1.08)}}
h1 em{color:var(--hot);font-style:italic}
.lede{font-size:clamp(1.05rem,2vw,1.25rem);color:var(--soft);max-width:44ch;margin:0}
.rules{display:flex;flex-wrap:wrap;gap:10px 26px;margin:26px 0 0;padding:0;list-style:none;color:var(--soft);font-size:.95rem}
.rules b{color:var(--gold);font-family:Fraunces,Georgia,serif;font-size:1.15rem;margin-right:6px}
.meter{margin:30px 0 0;display:flex;align-items:center;gap:14px;flex-wrap:wrap;font-size:.92rem;color:var(--soft)}
.meter .track{flex:0 1 260px;height:10px;border-radius:99px;background:var(--line);overflow:hidden}
.meter .fill{height:100%;background:linear-gradient(90deg,var(--gold),var(--hot));border-radius:99px}
.bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:18px 0 26px;position:sticky;top:0;z-index:5;background:linear-gradient(var(--bg) 70%,transparent)}
.chip,.btn{font:inherit;font-size:.9rem;padding:9px 15px;border-radius:99px;cursor:pointer;border:1px solid var(--line);background:var(--bg2);color:var(--ink);transition:background .2s,border-color .2s,transform .15s}
.chip:hover{border-color:var(--muted)}
.chip[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.btn{background:var(--hot);border-color:var(--hot);color:#fff;font-weight:600}
.btn:hover{background:var(--hot2);transform:translateY(-1px)}
.btn.ghost{background:transparent;color:var(--ink);border-color:var(--muted)}
.spacer{flex:1}
.grid{list-style:none;margin:0;padding:0 0 40px;display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}
.card{position:relative;width:100%;height:100%;min-height:230px;text-align:left;font:inherit;color:var(--paper-ink);background:var(--paper);border:0;border-radius:18px;padding:20px 20px 18px;cursor:pointer;display:flex;flex-direction:column;gap:10px;box-shadow:0 1px 0 rgba(255,255,255,.4) inset,0 10px 30px rgba(0,0,0,.35);transition:transform .25s,box-shadow .25s;transform:rotate(var(--tilt))}
.card:hover{transform:rotate(0) translateY(-4px) scale(1.015);box-shadow:0 18px 40px rgba(0,0,0,.5)}
.card.open{background:#EFE6D6}
.card .top{display:flex;justify-content:space-between;align-items:center;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:#7A6B5E}
.card .no{font-family:Fraunces,Georgia,serif;font-size:1.5rem;font-weight:600;color:var(--hot);letter-spacing:0}
.card h2{font-family:Fraunces,Georgia,serif;font-weight:500;font-size:1.28rem;line-height:1.22;margin:0;flex:1}
.card .foot{display:flex;justify-content:space-between;align-items:center;font-size:.82rem;color:#7A6B5E;gap:8px}
.tag{display:inline-block;padding:3px 9px;border-radius:99px;font-weight:600;font-size:.74rem;letter-spacing:.04em;text-transform:uppercase}
.tag.ans{background:var(--hot);color:#fff}
.tag.opn{background:transparent;border:1.5px dashed #A89584;color:#7A6B5E}
.tag.mine{background:#2A211B;color:var(--gold)}
.spice{letter-spacing:1px;white-space:nowrap}
.spice span{opacity:.18;filter:grayscale(1)}
.spice span.on{opacity:1;filter:none}
.empty{color:var(--muted);padding:30px 0 60px;text-align:center}
dialog{width:min(760px,94vw);max-height:92vh;padding:0;border:0;border-radius:22px;background:var(--paper);color:var(--paper-ink);box-shadow:0 30px 80px rgba(0,0,0,.6)}
dialog::backdrop{background:rgba(10,7,5,.78);backdrop-filter:blur(3px)}
.dl{padding:clamp(22px,4vw,40px)}
.dl .top{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;color:#7A6B5E}
.x{font:inherit;font-size:1.5rem;line-height:1;background:none;border:0;color:#7A6B5E;cursor:pointer;padding:4px 8px;border-radius:8px}
.dl h3{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:clamp(1.5rem,3.4vw,2.1rem);line-height:1.15;margin:12px 0 6px}
.dl .nudge{margin:0 0 20px;color:#6B5D51;font-size:1.02rem}
.call label{display:block;font-weight:600;font-size:.9rem;margin-bottom:6px}
.call textarea{width:100%;min-height:84px;font:inherit;font-size:1rem;padding:12px 14px;border-radius:12px;border:1.5px solid #D9CCB8;background:#fff;color:var(--paper-ink);resize:vertical}
.call small{display:block;color:#8A7B6E;margin-top:6px;font-size:.8rem}
.row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:16px}
.dl .btn.ghost{color:var(--paper-ink);border-color:#B9A996}
.link{font:inherit;font-size:.88rem;background:none;border:0;color:#7A6B5E;text-decoration:underline;cursor:pointer;padding:6px}
.verdict{margin:26px 0 0;padding:20px 22px;border-radius:16px;background:#2A211B;color:var(--paper);font-family:Fraunces,Georgia,serif;font-size:clamp(1.2rem,2.6vw,1.5rem);line-height:1.3;animation:pop .45s cubic-bezier(.2,1.4,.4,1)}
.verdict small{display:block;font-family:Inter,sans-serif;font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin-bottom:8px}
@keyframes pop{from{transform:scale(.92) rotate(-1deg);opacity:0}to{transform:none;opacity:1}}
.take{margin-top:8px;font-size:1rem;animation:fade .5s ease .1s both}
@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.take h3{font-family:Fraunces,Georgia,serif;font-size:1.25rem;font-weight:600;margin:1.5em 0 .4em}
.take table{width:100%;border-collapse:collapse;font-size:.92rem;margin:12px 0;display:block;overflow-x:auto}
.take th,.take td{text-align:left;padding:8px 10px;border-bottom:1px solid #E2D5C2;vertical-align:top}
.take th{background:#F1E6D3}
.take blockquote{margin:24px 0 4px;padding:14px 18px;border-left:4px solid var(--hot);background:#F4E9D7;border-radius:0 12px 12px 0;font-family:Fraunces,Georgia,serif;font-size:1.08rem}
.take blockquote p{margin:0}
.take li{margin:4px 0}
.openbox{margin-top:24px;padding:18px 20px;border-radius:14px;border:2px dashed #C9B8A2}
.openbox p{margin:0 0 4px}
.nav{display:flex;justify-content:space-between;margin-top:28px;padding-top:16px;border-top:1px solid #E2D5C2}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:10px 18px;border-radius:99px;font-weight:600;font-size:.9rem;opacity:0;transition:opacity .25s;pointer-events:none;z-index:50}
.toast.on{opacity:1}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (max-width:700px){.bar{position:static;background:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.card{transform:none}}
"""

JS = r"""
const Q = JSON.parse(document.getElementById('qdata').textContent);
const T = JSON.parse(document.getElementById('tdata').textContent);
const store = {
  get(k){ try { return localStorage.getItem('hotseat:'+k) || ''; } catch(e){ return ''; } },
  set(k,v){ try { v ? localStorage.setItem('hotseat:'+k, v) : localStorage.removeItem('hotseat:'+k); } catch(e){} }
};
let theme = 'all', onlyAns = false, cur = null, shown = [];
const grid = document.getElementById('grid'), dlg = document.getElementById('dlg'), body = document.getElementById('dlbody');
const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const peppers = n => '<span class="spice" title="Spice level '+n+' of 5" aria-label="Spice level '+n+' of 5">' +
  [1,2,3,4,5].map(i => '<span class="'+(i<=n?'on':'')+'">🌶️</span>').join('') + '</span>';

function render(){
  shown = Q.filter(q => (theme==='all' || q.theme===theme) && (!onlyAns || q.status==='answered'));
  grid.innerHTML = shown.map((q,i) => {
    const t = T[q.theme], mine = store.get(q.number);
    const tilt = ((q.number*37)%7 - 3) * .35;
    return '<li><button class="card'+(q.status==='open'?' open':'')+'" style="--tilt:'+tilt+'deg" data-n="'+q.number+'">' +
      '<span class="top"><span class="no">#'+q.number+'</span><span>'+t[1]+' '+esc(t[0])+'</span></span>' +
      '<h2>'+esc(q.question)+'</h2>' +
      '<span class="foot">'+peppers(q.spice)+'<span>' +
      (mine ? '<span class="tag mine">your call ✓</span> ' : '') +
      (q.status==='answered' ? '<span class="tag ans">take in</span>' : '<span class="tag opn">open</span>') +
      '</span></span></button></li>';
  }).join('');
  document.getElementById('empty').hidden = shown.length > 0;
}

function open(n){
  const q = Q.find(x => x.number===n); cur = q;
  const t = T[q.theme], mine = store.get(n);
  let h = '<div class="top"><span>#'+q.number+' · '+t[1]+' '+esc(t[0])+' · '+peppers(q.spice)+'</span>' +
    '<button class="x" id="close" aria-label="Close">×</button></div>' +
    '<h3 id="dlq">'+esc(q.question)+'</h3>' + (q.nudge ? '<p class="nudge">'+esc(q.nudge)+'</p>' : '') +
    '<div class="call"><label for="mycall">Your call first. One line is enough.</label>' +
    '<textarea id="mycall" placeholder="I think…">'+esc(mine)+'</textarea>' +
    '<small>Kept only in this browser. Making a call before you read a take is how you stay sharp (see #11).</small></div>';
  if (q.status==='answered'){
    h += '<div class="row" id="revealrow"><button class="btn" id="reveal">'+(mine?'Flip the card 🔥':'Lock it in and flip 🔥')+'</button>' +
         (mine ? '' : '<button class="link" id="peek">skip, just show me</button>') + '</div><div id="out"></div>';
  } else {
    h += '<div class="openbox"><p><b>No take yet. The seat is empty.</b></p>' +
         '<p>Argue it with a friend, or paste it into your AI of choice and push back on whatever it says.</p>' +
         '<div class="row"><button class="btn ghost" id="copy">Copy as a prompt</button></div></div>';
  }
  const i = shown.findIndex(x => x.number===n);
  h += '<div class="nav"><button class="link" id="prev"'+(i>0?'':' hidden')+'>← previous</button>' +
       '<button class="link" id="next"'+(i>-1 && i<shown.length-1?'':' hidden')+'>next →</button></div>';
  body.innerHTML = h;
  if (!dlg.open) dlg.showModal();
  body.scrollTop = 0; dlg.scrollTop = 0;
  const ta = document.getElementById('mycall');
  ta.addEventListener('input', () => { store.set(n, ta.value.trim()); });
  document.getElementById('close').onclick = () => dlg.close();
  const rv = document.getElementById('reveal');
  if (rv){ rv.onclick = reveal; const pk = document.getElementById('peek'); if (pk) pk.onclick = reveal; }
  const cp = document.getElementById('copy');
  if (cp) cp.onclick = () => {
    const txt = 'Take a clear position on this and defend it, then give me the strongest counterargument:\n\n' + q.question + (q.nudge ? ' ' + q.nudge : '');
    (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(() => toast('Copied. Now go argue.'), () => toast('Copy did not work here'));
  };
  document.getElementById('prev').onclick = () => open(shown[i-1].number);
  document.getElementById('next').onclick = () => open(shown[i+1].number);
}

function reveal(){
  const q = cur;
  document.getElementById('revealrow').remove();
  document.getElementById('out').innerHTML = '<div class="verdict"><small>The take</small>'+esc(q.verdict)+'</div><div class="take">'+q.html+'</div>';
  render();
}

function toast(m){ const t = document.getElementById('toast'); t.textContent = m; t.classList.add('on'); setTimeout(() => t.classList.remove('on'), 1800); }

document.querySelectorAll('[data-theme]').forEach(b => b.onclick = () => {
  theme = b.dataset.theme;
  document.querySelectorAll('[data-theme]').forEach(x => x.setAttribute('aria-pressed', x===b));
  render();
});
document.getElementById('onlyans').onclick = e => { onlyAns = !onlyAns; e.currentTarget.setAttribute('aria-pressed', onlyAns); render(); };
document.getElementById('deal').onclick = () => { const pool = shown.length ? shown : Q; open(pool[Math.floor(Math.random()*pool.length)].number); };
grid.addEventListener('click', e => { const c = e.target.closest('.card'); if (c) open(+c.dataset.n); });
dlg.addEventListener('click', e => { if (e.target===dlg) dlg.close(); });
dlg.addEventListener('close', render);
dlg.addEventListener('keydown', e => {
  if (e.target.tagName==='TEXTAREA') return;
  if (e.key==='ArrowRight'){ const b = document.getElementById('next'); if (b && !b.hidden) b.click(); }
  if (e.key==='ArrowLeft'){ const b = document.getElementById('prev'); if (b && !b.hidden) b.click(); }
});
render();
"""


def page(qs):
    e = lambda t: html.escape(t, quote=True)
    n_ans = sum(q["status"] == "answered" for q in qs)
    data = json.dumps([{k: q.get(k, "") for k in ("number", "theme", "question", "nudge", "spice", "status", "verdict", "html")}
                       for q in qs], ensure_ascii=False).replace("</", "<\\/")
    chips = "".join(f'<button class="chip" data-theme="{k}" aria-pressed="false">{v[1]} {e(v[0])}</button>' for k, v in THEMES.items())
    pct = round(100 * n_ans / len(qs))
    left = len(qs) - n_ans
    status_line = (f"<b>All {len(qs)}</b> takes in. Every seat is hot. Disagree with one? Good, that's the point."
                   if not left else f"<b>{n_ans}</b> of {len(qs)} takes in · {left} seats still empty")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Hot Seat</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..700&family=Inter:wght@400;500;600&display=swap">
<style>{CSS}</style>
</head>
<body>
<div role="main" class="wrap">
<header>
<div class="kick">A question deck for the AI age</div>
<h1>The Hot <em>Seat</em> <span class="flame" aria-hidden="true">🔥</span></h1>
<p class="lede">Big, arguable questions about who wins, who loses and who we become as AI gets good. No hedging allowed: every take makes a call. These are opinions, not findings.</p>
<ol class="rules"><li><b>1</b>Pick a card</li><li><b>2</b>Make your call first</li><li><b>3</b>Flip it and argue back</li></ol>
<div class="meter"><div class="track" aria-hidden="true"><div class="fill" style="width:{pct}%"></div></div><span>{status_line}</span></div>
</header>
<nav class="bar" aria-label="Filter questions">
<button class="chip" data-theme="all" aria-pressed="true">All</button>{chips}
<button class="chip" id="onlyans" aria-pressed="false">🔥 Takes only</button>
<span class="spacer"></span>
<button class="btn" id="deal">Deal me one 🎲</button>
</nav>
<ul class="grid" id="grid"></ul>
<p class="empty" id="empty" hidden>No takes in this pile yet. Pick another theme.</p>
</div>
<dialog id="dlg" aria-labelledby="dlq"><div class="dl" id="dlbody"></div></dialog>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script type="application/json" id="qdata">{data}</script>
<script type="application/json" id="tdata">{json.dumps(THEMES, ensure_ascii=False)}</script>
<script>{JS}</script>
</body>
</html>
"""


def readme(qs):
    n_ans = sum(q["status"] == "answered" for q in qs)
    rows = []
    for q in qs:
        name, icon = THEMES[q["theme"]]
        status = "🔥 **" + q["verdict"] + "**" if q["status"] == "answered" else "_open_"
        rows.append(f"| {q['number']} | {icon} | [{q['question']}](takes/{q['file']}) | {'🌶️' * q['spice']} | {status} |")
    return f"""# 🔥 The Hot Seat

**Play it here: {SITE}**

A deck of big, arguable questions about life and work as AI gets good. Each answered card makes a clear call. No "it depends" without saying what it depends on.

On the page you pick a card, write your own call first, then flip it to see the take. Open cards are an invitation to argue.

**{n_ans} of {len(qs)} takes in.**

| # | | Question | Spice | The take |
|---|---|---|---|---|
{chr(10).join(rows)}

## Add a question or a take

1. Add or edit a file in `takes/`, named `NN-short-name.md`. Start it with the front matter fields listed at the top of [`tools/hot_seat.py`](../tools/hot_seat.py). To answer an open question, set `status: answered`, add a `verdict:` line and write the take under the front matter.
2. From the repository root, run `python3 tools/hot_seat.py && python3 tools/build.py saved`.
3. Publish: `git push origin main main:gh-pages`.

This README is rewritten by `tools/hot_seat.py`, so edit the question files rather than this list.
"""


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "saved")
    qs = load()
    nums = [q["number"] for q in qs]
    if len(set(nums)) != len(nums):
        raise SystemExit(f"two question files share a number: {sorted(n for n in set(nums) if nums.count(n) > 1)}")
    os.makedirs(os.path.join(out, "the-hot-seat"), exist_ok=True)
    with open(os.path.join(out, "the-hot-seat", "index.html"), "w", encoding="utf8") as f:
        f.write(page(qs))
    with open(os.path.join(DIR, "README.md"), "w", encoding="utf8") as f:
        f.write(readme(qs))
    print(f"the-hot-seat: {len(qs)} questions, {sum(q['status'] == 'answered' for q in qs)} answered")


if __name__ == "__main__":
    main()
