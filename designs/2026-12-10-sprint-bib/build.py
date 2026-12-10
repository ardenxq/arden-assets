T = {
 "id": dict(h1="Pistol start<br>sudah bunyi.", sub="Hari 1 dari 15 · 10–24 Desember", band="CHRISTMAS GOLD SPRINT", top="TOP",
            race="Lomba profit % trading emas", p=["iPhone Duo 1TB","iPhone 18 Pro Max 1TB","iPhone Air 512GB","Apple Watch Ultra 4"],
            pl=["Juara 1","Juara 2","Juara 3","Peringkat 4–10"], how="Cara ikutnya ada lengkap di Telegram aku.", how2="Link di bio",
            tip="Ranking pakai %, bukan nominal. Lari stabil, jangan lot nekat.",
            disc="Syarat &amp; ketentuan berlaku. Trading CFD berisiko tinggi, kamu bisa kehilangan modal."),
 "en": dict(h1="The starting gun<br>just went off.", sub="Day 1 of 15 · 10–24 December", band="CHRISTMAS GOLD SPRINT", top="TOP",
            race="A % profit race on gold", p=["iPhone Duo 1TB","iPhone 18 Pro Max 1TB","iPhone Air 512GB","Apple Watch Ultra 4"],
            pl=["1st","2nd","3rd","4th–10th"], how="How to join: it's all in my Telegram.", how2="Link in bio",
            tip="Ranked by %, not dollars. Pace yourself, don't oversize.",
            disc="T&amp;C apply. CFDs are high risk and you can lose your capital."),
}
PIN = '''<svg class="pin" style="{pos}" width="74" height="30" viewBox="0 0 74 30"><path d="M8 15 C8 5, 20 5, 24 15 L66 9 C71 8, 72 14, 67 15 L24 19 C20 26, 8 25, 8 15 Z" fill="none" stroke="#9AA3B2" stroke-width="3.5"/><circle cx="14" cy="15" r="5" fill="#C9CFD9" stroke="#7D8696" stroke-width="2"/><rect x="58" y="7" width="13" height="10" rx="3" fill="#B8C0CC" stroke="#7D8696" stroke-width="2"/></svg>'''
CSS = '''
@font-face{font-family:Dela;src:url(../../fonts/dela-gothic-one-latin-400-normal.woff2)}
@font-face{font-family:SG;src:url(../../fonts/space-grotesk-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:SG;src:url(../../fonts/space-grotesk-latin-700-normal.woff2);font-weight:700}
body{margin:0;background:#444;padding:40px;display:flex;flex-direction:column;gap:40px}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:SG;color:#15171C;background:#2459B3}
.track{position:absolute;inset:0}
h1{position:absolute;left:70px;top:64px;margin:0;font-family:Dela;font-weight:400;font-size:82px;line-height:1.05;color:#F4F7FF;letter-spacing:-.01em}
.sub{position:absolute;left:72px;top:262px;font-size:32px;font-weight:700;color:#2459B3;background:#F4F7FF;padding:8px 18px;border-radius:6px}
.bib{position:absolute;left:150px;top:372px;width:780px;height:600px;background:#fff;border-radius:22px;transform:rotate(-2.5deg);box-shadow:0 18px 0 rgba(10,30,80,.35);overflow:visible}
.band{height:92px;background:#0E6B4E;border-radius:22px 22px 0 0;color:#fff;font-family:Dela;font-size:38px;display:flex;align-items:center;justify-content:center;letter-spacing:.02em}
.num{display:flex;align-items:flex-end;justify-content:center;gap:18px;margin-top:16px;height:250px}
.num .t{font-family:Dela;font-size:64px;color:#15171C;margin-bottom:46px}
.num .n{font-family:Dela;font-size:260px;line-height:1;color:#E0303A;letter-spacing:-.04em}
.race{text-align:center;font-size:30px;font-weight:700;margin-top:4px}
.perf{margin:22px 34px 0;border-top:4px dashed #B9C2D3}
.pr{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:18px 30px 0;text-align:center}
.pr div{font-size:23px;line-height:1.22;font-weight:700}
.pr small{display:block;font-size:17px;font-weight:400;color:#4A5262;margin-bottom:6px}
.pr .r{display:inline-block;width:16px;height:16px;border-radius:50%;margin-right:6px;vertical-align:1px}
.pin{position:absolute}
.photo{position:absolute;left:70px;top:1048px;width:330px;height:210px;border-radius:18px;overflow:hidden;border:5px solid #F4F7FF;background:#111 url(prizes.png) center 42%/cover}
.how{position:absolute;left:430px;top:1050px;right:70px;color:#F4F7FF}
.how b{display:block;font-size:34px;line-height:1.2}
.how .ln{display:inline-block;margin-top:14px;font-size:28px;font-weight:700;background:#E0303A;color:#fff;padding:8px 18px;border-radius:30px}
.how p{margin:16px 0 0;font-size:23px;line-height:1.3;opacity:.92}
.foot{position:absolute;left:70px;right:70px;bottom:34px;display:flex;justify-content:space-between;gap:30px;font-size:19px;color:#DCE6FB}
'''
def track():
    # lane lines converging slightly toward the top, lane numbers near the bottom
    s = '<svg class="track" width="1080" height="1350" viewBox="0 0 1080 1350">'
    s += '<rect width="1080" height="1350" fill="#2459B3"/>'
    for i, xb in enumerate([-80,180,440,700,960,1220]):
        xt = 540 + (xb-540)*0.55
        y0,y1=332,1020; xa=xt+(xb-xt)*y0/1350; xc=xt+(xb-xt)*y1/1350
        s += f'<line x1="{xa}" y1="{y0}" x2="{xc}" y2="{y1}" stroke="#F4F7FF" stroke-opacity=".5" stroke-width="6"/>'
    s += '<rect x="0" y="318" width="1080" height="14" fill="#F4F7FF" opacity=".9"/>'  # start line
    s += '<rect x="0" y="1020" width="1080" height="330" fill="#1A3F86"/><rect x="0" y="1020" width="1080" height="8" fill="#F4F7FF" opacity=".9"/>'
    s += '</svg>'
    return s
def slide(t):
    colors = ["#E9B824","#C9CFD9","#D58C5C","#0E6B4E"]
    pr = "".join(f'<div><small><span class="r" style="background:{c}"></span>{l}</small>{p}</div>' for c,l,p in zip(colors,t["pl"],t["p"]))
    pins = "".join(PIN.format(pos=p) for p in ["left:-18px;top:-10px","right:-18px;top:-10px;transform:scaleX(-1)","left:-18px;bottom:6px","right:-18px;bottom:6px;transform:scaleX(-1)"])
    return f'''<section class="slide">{track()}
<h1>{t["h1"]}</h1><div class="sub">{t["sub"]}</div>
<div class="bib"><div class="band">{t["band"]}</div>
<div class="num"><span class="t">{t["top"]}</span><span class="n">10</span></div>
<div class="race">{t["race"]}</div><div class="perf"></div><div class="pr">{pr}</div>{pins}</div>
<div class="photo"></div>
<div class="how"><b>{t["how"]}</b><span class="ln">{t["how2"]} · @ardenxqg</span><p>{t["tip"]}</p></div>
<div class="foot"><span>{t["disc"]}</span></div></section>'''
html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{slide(T["id"])}{slide(T["en"])}</body></html>'
open("index.html","w").write(html)
