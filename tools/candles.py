# Generate an illustrative terminal-style (dark) candlestick chart as inline SVG.
# Not real market data. Usage: from candles import svg_chart
import random

def series(n_up=16, n_down=16, start=3640.0, seed=7, step=6.0):
    random.seed(seed)
    out, p = [], start
    for i in range(n_up + n_down):
        drift = step if i < n_up else -step
        o = p
        c = o + drift + random.uniform(-step * 1.3, step * 1.3)
        h = max(o, c) + random.uniform(1, step * 0.9)
        l = min(o, c) - random.uniform(1, step * 0.9)
        out.append((o, h, l, c)); p = c
    return out

def svg_chart(data, w=920, h=520, pad_r=110, symbol="XAUUSD, H1", note="Ilustrasi, bukan data asli",
              up="#3CF07A", down="#FF4D4D", marks=None, lo_pad=6):
    hi = max(d[1] for d in data) + 6; lo = min(d[2] for d in data) - lo_pad
    plot_w = w - pad_r - 20; top, bot = 70, h - 30
    y = lambda v: top + (hi - v) / (hi - lo) * (bot - top)
    cw = plot_w / len(data)
    s = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">',
         f'<rect width="{w}" height="{h}" fill="#000"/>']
    # grid + price scale
    import math
    stepv = 20
    v = math.ceil(lo / stepv) * stepv
    lc_y = y(data[-1][3])
    while v < hi:
        yy = y(v)
        if abs(yy - lc_y) < 30:
            v += stepv; continue
        s.append(f'<line x1="10" x2="{w-pad_r}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="#2a2a2a" stroke-dasharray="2 5"/>')
        s.append(f'<text x="{w-pad_r+12}" y="{yy+8:.1f}" fill="#9a9a9a" font-family="DejaVu Sans Mono" font-size="22">{v:,.0f}</text>')
        v += stepv
    s.append(f'<line x1="{w-pad_r}" x2="{w-pad_r}" y1="0" y2="{h}" stroke="#555"/>')
    for i, (o, hh, l, c) in enumerate(data):
        x = 20 + i * cw + cw / 2
        col = up if c >= o else down
        s.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y(hh):.1f}" y2="{y(l):.1f}" stroke="{col}" stroke-width="2.5"/>')
        bt, bb = y(max(o, c)), y(min(o, c))
        s.append(f'<rect x="{x-cw*0.32:.1f}" y="{bt:.1f}" width="{cw*0.64:.1f}" height="{max(bb-bt,3):.1f}" fill="{col if c>=o else "#000"}" stroke="{col}" stroke-width="2.5"/>')
    # last price line
    lc = data[-1][3]
    s.append(f'<line x1="10" x2="{w-pad_r}" y1="{y(lc):.1f}" y2="{y(lc):.1f}" stroke="#777" stroke-dasharray="6 4"/>')
    s.append(f'<rect x="{w-pad_r}" y="{y(lc)-16:.1f}" width="{pad_r}" height="32" fill="#777"/>')
    s.append(f'<text x="{w-pad_r+12}" y="{y(lc)+8:.1f}" fill="#000" font-family="DejaVu Sans Mono" font-size="22">{lc:,.0f}</text>')
    s.append(f'<text x="22" y="40" fill="#e6e6e6" font-family="DejaVu Sans Mono" font-size="24">{symbol}</text>')
    s.append(f'<text x="22" y="{h-22}" fill="#8a8a8a" font-family="DejaVu Sans Mono" font-size="20">{note}</text>')
    for (i, which, label, col) in (marks or []):
        o, hh, l, c = data[i]
        x = 20 + i * cw + cw / 2
        if which == "low":
            yy = y(l) + 18
            s.append(f'<path d="M{x:.1f} {yy:.1f} l-14 24 h28 z" fill="{col}"/>')
            s.append(f'<text x="{x:.1f}" y="{yy+58:.1f}" fill="{col}" text-anchor="middle" font-family="Brico" font-weight="800" font-size="28">{label}</text>')
        else:
            yy = y(hh) - 18
            s.append(f'<path d="M{x:.1f} {yy:.1f} l-14 -24 h28 z" fill="{col}"/>')
            s.append(f'<text x="{x:.1f}" y="{yy-36:.1f}" fill="{col}" text-anchor="middle" font-family="Brico" font-weight="800" font-size="28">{label}</text>')
    s.append('</svg>')
    return "\n".join(s)
