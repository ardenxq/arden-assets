"""Arden cards, yellow/black system. Usage: python3 make.py note.json out.html
layout "poster": kicker, sep (default →, use "vs" for actual-vs-forecast), date, big, a, a_label, b, b_label, line, time
layout "chart":  kicker, h1, bars:[{v, n(number), label, kind: ghost|solid|outline}], time
"""
import sys, json, html
d = json.load(open(sys.argv[1])); e = lambda s: html.escape(str(s))
Y = "#FFD43B"
base = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{{margin:0}}#c{{width:1080px;height:1350px;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.k{{position:absolute;left:80px;top:80px;font-size:28px;font-weight:700;letter-spacing:3px}}
.d{{position:absolute;right:80px;top:80px;font-size:28px;font-weight:700;letter-spacing:3px}}
</style></head><body>"""
if d["layout"] == "poster":
    ns = min(150, int(150*8/max(8, len(d["a"])+len(d["b"])))); sep = e(d.get("sep","→"))
    big = e(d["big"]); size = 330 if len(d["big"]) <= 4 else int(330*4/len(d["big"]))
    body = f"""<div id="c" style="background:{Y};color:#111">
<div class="k">{e(d['kicker'])}</div><div class="d">{e(d['date'])}</div>
<div style="position:absolute;left:62px;top:150px;font-size:{size}px;line-height:300px;font-weight:900;letter-spacing:-{size//18}px">{big}</div>
<div style="position:absolute;left:80px;top:560px;display:flex;align-items:baseline;gap:34px">
 <div style="font-size:{ns}px;font-weight:800;letter-spacing:-6px">{e(d['a'])}</div><div style="font-size:{int(ns*0.6)}px;font-weight:300">{sep}</div>
 <div style="font-size:{ns}px;font-weight:800;letter-spacing:-6px;-webkit-text-stroke:5px #111;color:transparent">{e(d['b'])}</div></div>
<div style="position:absolute;left:84px;top:740px;width:920px;display:flex;font-size:30px;font-weight:600"><div style="width:{d.get('label_gap',430)}px">{e(d['a_label'])}</div><div>{e(d['b_label'])}</div></div>
<div style="position:absolute;left:80px;top:880px;font-size:62px;line-height:72px;font-weight:800;letter-spacing:-2px;width:900px">{e(d['line'])}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:#111;color:{Y};display:flex;align-items:center;justify-content:space-between;padding:0 80px;font-size:40px;font-weight:800">{e(d['time'])}<span style="font-size:24px;color:#bbb;font-weight:500">Not advice · CFDs high risk · @ardenxqg</span></div>
</div>"""
else:
    bars = d["bars"]; mx = max(b["n"] for b in bars); out = ""
    for i, b in enumerate(bars):
        h = max(40, int(380*b["n"]/mx)); left = 80 + i*320
        st = {"ghost": "border:4px dashed #555;border-bottom:none", "solid": f"background:{Y}", "outline": f"border:5px solid {Y};border-bottom:none"}[b["kind"]]
        col = {"ghost": "#777", "solid": "#fff", "outline": Y}[b["kind"]]
        out += f"""<div style="position:absolute;left:{left}px;bottom:370px;width:250px"><div style="font-size:64px;font-weight:900;letter-spacing:-2px;margin-bottom:16px;color:{col}">{e(b['v'])}</div><div style="{st};border-radius:14px 14px 0 0;height:{h}px"></div></div>
<div style="position:absolute;left:{left}px;top:1000px;font-size:28px;font-weight:600;color:{'#aaa' if b['kind']=='ghost' else col}">{e(b['label'])}</div>"""
    body = f"""<div id="c" style="background:#0E0E0E;color:#fff">
<div class="k" style="color:{Y}">{e(d['kicker'])}</div>
<div style="position:absolute;left:80px;top:130px;font-size:96px;line-height:100px;font-weight:900;letter-spacing:-4px">{d['h1']}</div>
<div style="position:absolute;left:80px;top:977px;width:920px;border-bottom:3px solid #333"></div>{out}
<div style="position:absolute;left:80px;bottom:150px;font-size:46px;font-weight:800">{e(d['time'])}</div>
<div style="position:absolute;left:80px;bottom:80px;font-size:24px;color:#666">Not financial advice · CFDs are high risk</div>
<div style="position:absolute;right:80px;bottom:80px;font-size:26px;font-weight:700">@ardenxqg ☀️</div></div>"""
open(sys.argv[2], "w").write(base + body + "</body></html>")
