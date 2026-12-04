import sys, json
tpl = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{margin:0;background:#0b0a24}
#c{width:1600px;height:900px;position:relative;overflow:hidden;font-family:'Poppins',sans-serif;
 background:radial-gradient(ellipse at 85% 30%,rgba(107,43,214,.55),transparent 55%),radial-gradient(ellipse at 0% 100%,rgba(248,98,149,.30),transparent 45%),linear-gradient(120deg,#0a0920,#16103d 55%,#2b1462)}
svg{position:absolute;inset:0}
.col{position:absolute;left:110px;top:100px;width:940px;display:flex;flex-direction:column}.tag{display:flex;gap:14px;align-items:center}
.pill{font-family:'Inter';font-weight:600;font-size:24px;letter-spacing:3px;color:#fff;background:rgba(248,98,149,.18);border:2px solid #f86295;border-radius:40px;padding:10px 26px}
.date{font-family:'Inter';font-size:24px;color:#b9b3d9;letter-spacing:2px}
.h1{margin-top:44px;font-weight:600;font-size:74px;line-height:88px;color:#fff;letter-spacing:-1px}
.h1 span{background:linear-gradient(90deg,#c58cff,#f86295);-webkit-background-clip:text;background-clip:text;color:transparent}
.pts{margin-top:44px;font-family:'Inter';font-size:32px;line-height:46px;color:#e6e1ff}
.pts div{display:flex;gap:18px;margin-bottom:18px}.pts b{color:#f86295;font-weight:700}
.foot{position:absolute;left:110px;bottom:60px;font-family:'Inter';font-size:20px;color:#8e88b8;letter-spacing:1px}
.sig{position:absolute;right:90px;bottom:56px;font-family:'Poppins';font-weight:600;font-size:26px;color:#fff;opacity:.9}
</style></head><body><div id="c">
<svg width="1600" height="900" viewBox="0 0 1600 900">{ART}</svg>
<div class="col"><div class="tag"><div class="pill">{TAG}</div><div class="date">{DATE}</div></div>
<div class="h1">{H1}</div>
<div class="pts">{PTS}</div></div>
<div class="foot">Market notes, not financial advice. CFDs are high risk.</div>
<div class="sig">@ardenxqg ☀️</div>
</div></body></html>'''
d = json.load(open(sys.argv[1]))
pts = "".join(f"<div><b>→</b><span>{p}</span></div>" for p in d["pts"])
html = tpl.replace("{TAG}",d["tag"]).replace("{DATE}",d["date"]).replace("{H1}",d["h1"]).replace("{PTS}",pts).replace("{ART}",d["art"]).replace("{PTOP}",str(d.get("ptop",440)))
open(sys.argv[2],"w").write(html)
