"""Aquakart hair & hard-water reel (Telugu) -- deterministic CPU renderer.

Layers per frame (bottom -> top):
  scene (cairo vectors + Pillow/raqm-shaped text)  -> swoosh transition compositor
  -> caption card (outside transition container)  -> Aquakart logo chip (top-level, every frame)
Motion values come from the hub's effect-presets.mjs evaluators (exported to effects.json).
"""
import json, math, os, sys, hashlib, subprocess, time
from functools import lru_cache
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

R = __import__('os').path.expanduser('~/work/aquakart-reel-v2/')
W, H, FPS = 1080, 1920, 30
TL = json.load(open(R + 'src/timeline.json'))
DUR = TL['duration']
NFRAMES = int(math.ceil(DUR * FPS))
EFX = json.load(open(R + 'src/effects.json'))
EN, ETAB = EFX['N'], EFX['effects']
SCENES = TL['scenes']

FONT_TE = R + 'fonts/NotoSansTelugu.ttf'
FONT_SERIF = R + 'fonts/DMSerifDisplay.ttf'
FONT_SANS = R + 'fonts/Inter.ttf'

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

INK = '#0B1B2E'; CREAM = '#F4EEE4'; CORAL = '#E8664A'; MG = '#8E63DB'; NA = '#2FB8A9'
BRAND = '#1559B7'; BRAND_D = '#0A3577'; MINT = '#E3F3EF'; SLATE = '#0F2730'; SAND = '#F2E2C2'
RESIN = '#D8A245'; WATER = '#5FB7E8'; WHITE = '#FFFFFF'; GREEN = '#2E9E6A'

# ----------------------------------------------------------------- effects adapter
def E(eid, p):
    """Linear-interpolated sample of the hub effect evaluator `eid` at progress p."""
    p = min(1.0, max(0.0, p)); tab = ETAB[eid]
    x = p * EN; i = int(x); f = x - i
    a = tab[i]; b = tab[min(i + 1, EN)]
    out = {}
    for k, v in a.items():
        w = b.get(k, v)
        if isinstance(v, list): out[k] = [va + (wb - va) * f for va, wb in zip(v, w)]
        else: out[k] = v + (w - v) * f
    return out

def prog(t, start, dur):
    return min(1.0, max(0.0, (t - start) / dur)) if dur > 0 else float(t >= start)

def stagger(t, start, i, dur, delay):
    return prog(t, start + i * delay, dur)

def ease(p):  # used only for geometry where no preset maps (path along tank etc.)
    p = min(1, max(0, p)); return p * p * (3 - 2 * p)

# ----------------------------------------------------------------- text (Pillow + raqm shaping)
@lru_cache(maxsize=None)
def pil_font(path, size, wght):
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    try:
        axes = f.get_variation_axes()
        vals = []
        for ax in axes:
            n = ax.get('name', b'')
            n = n.decode() if isinstance(n, bytes) else str(n)
            if 'eight' in n or n.lower().startswith('wght'): vals.append(wght)
            elif 'idth' in n: vals.append(100)
            elif 'ptical' in n or 'opsz' in n.lower(): vals.append(min(32, max(14, size)))
            else: vals.append(ax.get('default', 0))
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f

def _to_surface(img):
    a = np.array(img, dtype=np.uint8)  # RGBA
    h, w = a.shape[:2]
    alpha = a[..., 3:4].astype(np.uint16)
    rgb = (a[..., :3].astype(np.uint16) * alpha // 255).astype(np.uint8)
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = np.zeros((h, stride // 4, 4), np.uint8)
    buf[:, :w, 0] = rgb[..., 2]; buf[:, :w, 1] = rgb[..., 1]; buf[:, :w, 2] = rgb[..., 0]; buf[:, :w, 3] = a[..., 3]
    data = bytearray(buf.tobytes())
    s = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, w, h, stride)
    s._keep = data
    return s

PAD = 14
@lru_cache(maxsize=None)
def text_surf(txt, font='te', size=52, color=WHITE, wght=700, track=0):
    path = {'te': FONT_TE, 'serif': FONT_SERIF, 'sans': FONT_SANS}[font]
    f = pil_font(path, size, wght)
    asc, desc = f.getmetrics()
    if track:  # Latin-only letter spacing (never used for Telugu)
        widths = [f.getlength(c) for c in txt]; tw = sum(widths) + track * (len(txt) - 1)
    else:
        tw = f.getlength(txt)
    w = int(math.ceil(tw)) + 2 * PAD; h = asc + desc + 2 * PAD
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    col = tuple(int(c * 255) for c in hexc(color)[:3]) + (255,)
    if track:
        x = PAD
        for c, cw in zip(txt, widths):
            d.text((x, PAD), c, font=f, fill=col, anchor='la'); x += cw + track
    else:
        d.text((PAD, PAD), txt, font=f, fill=col, anchor='la')
    s = _to_surface(img)
    return s, w - 2 * PAD, asc, desc

def draw_text(ctx, txt, x, y, font='te', size=52, color=WHITE, wght=700, alpha=1.0, align='l',
              tx=0, ty=0, scale=1.0, track=0, clip=None):
    """y = top of ascender box. clip=(top%,right%,bottom%,left%) inset like CSS."""
    if alpha <= 0.002: return 0
    s, tw, asc, desc = text_surf(txt, font, size, color, wght, track)
    if align == 'c': x -= tw / 2
    elif align == 'r': x -= tw
    ctx.save()
    hh = asc + desc
    if clip:
        t_, r_, b_, l_ = clip
        ctx.rectangle(x + tx + tw * l_ / 100 - 4, y + ty + hh * t_ / 100 - 6 - (0 if t_ > 0 else 30),
                      tw * (1 - (l_ + r_) / 100) + 8, hh * (1 - (t_ + b_) / 100) + 50)
        ctx.clip()
    cx, cy = x + tw / 2, y + hh / 2
    ctx.translate(cx + tx, cy + ty); ctx.scale(scale, scale); ctx.translate(-cx, -cy)
    ctx.set_source_surface(s, x - PAD, y - PAD)
    ctx.paint_with_alpha(alpha)
    ctx.restore()
    return tw

def text_w(txt, font='te', size=52, wght=700, track=0):
    return text_surf(txt, font, size, WHITE, wght, track)[1]

def wrap(txt, font, size, wght, maxw):
    words = txt.split(' '); lines = []; cur = ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if text_w(t, font, size, wght) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

# ----------------------------------------------------------------- vector helpers
def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

def fill(ctx, col, a=None):
    c = hexc(col) if isinstance(col, str) else col
    if a is not None: c = c[:3] + (a,)
    ctx.set_source_rgba(*c); ctx.fill()

def stroke(ctx, col, w, a=1.0, cap=cairo.LINE_CAP_ROUND):
    ctx.set_source_rgba(*hexc(col, a)); ctx.set_line_width(w); ctx.set_line_cap(cap)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def bg(ctx, c1, c2=None):
    if c2:
        g = cairo.LinearGradient(0, 0, W * 0.3, H); g.add_color_stop_rgba(0, *hexc(c1)); g.add_color_stop_rgba(1, *hexc(c2))
        ctx.set_source(g)
    else:
        ctx.set_source_rgba(*hexc(c1))
    ctx.paint()

def polyline_partial(ctx, pts, p):
    """Path through pts, drawn up to fraction p of total length. Returns end point."""
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    L = sum(segs) * max(0, min(1, p)); ctx.move_to(*pts[0]); end = pts[0]
    for i, s in enumerate(segs):
        if L <= 0: break
        if L >= s: ctx.line_to(*pts[i + 1]); end = pts[i + 1]; L -= s
        else:
            f = L / s; end = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
            ctx.line_to(*end); L = 0
    return end

def point_on(pts, p):
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    L = sum(segs) * (p % 1.0)
    for i, s in enumerate(segs):
        if L <= s:
            f = L / s if s else 0
            return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
        L -= s
    return pts[-1]

def ion(ctx, x, y, r, col, label, alpha=1.0, scale=1.0):
    if alpha <= 0.01: return
    r *= scale
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    c = hexc(col); g.add_color_stop_rgba(0, min(1, c[0] + .25), min(1, c[1] + .25), min(1, c[2] + .25), alpha)
    g.add_color_stop_rgba(1, c[0] * .85, c[1] * .85, c[2] * .85, alpha)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    if label and r > 16:
        sz = int(r * 0.78)
        tw = text_w(label, 'sans', sz, 700)
        draw_text(ctx, label, x, y - sz * 0.62, 'sans', sz, WHITE, 700, alpha, 'c')

def kicker(ctx, num, label, dark, t):
    col = WHITE if dark else INK
    p = E('letter-spacing-settle', prog(t, 0.05, 0.5))
    draw_text(ctx, num, 262, 104, 'serif', 46, CORAL if not dark else '#7FD3FF', 400, p['opacity'])
    draw_text(ctx, label, 330, 116, 'sans', 24, col, 650, p['opacity'], track=4 + p.get('letterSpacing', 0))
    ctx.move_to(262, 176); ctx.line_to(262 + 760 * E('underline-draw', prog(t, 0.15, 0.6))['pathProgress'], 176)
    stroke(ctx, col, 2, 0.25)

def ghost_number(ctx, num, dark, t, dx=0):
    a = 0.06 if dark else 0.07
    draw_text(ctx, num, W - 40 + dx, 1050, 'serif', 520, WHITE if dark else INK, 400, a, 'r')

def tag(ctx, txt, x, y, dark, alpha=1.0, align='l'):
    draw_text(ctx, txt, x, y, 'sans', 22, WHITE if dark else INK, 500, 0.55 * alpha, align)

# ----------------------------------------------------------------- deterministic noise grain
_rng = np.random.default_rng(7)
def _grain():
    n = (_rng.random((H // 2, W // 2)) * 255).astype(np.uint8)
    img = Image.fromarray(n, 'L').resize((W, H), Image.BILINEAR)
    rgba = Image.merge('RGBA', (img, img, img, Image.new('L', (W, H), 10)))
    return _to_surface(rgba)
GRAIN = None

def tank(ctx, x, y, w, h, col_shell='#FFFFFF', alpha=1.0):
    rrect(ctx, x, y, w, h, w / 2); fill(ctx, col_shell, 0.9 * alpha)
    rrect(ctx, x, y, w, h, w / 2); stroke(ctx, '#2C4A5A', 4, 0.8 * alpha)

# ======================================================================= SCENES (hair & hard water reel)
ROSE = '#C2546B'

def lt(s, i):  # local start time of line i
    return s['lines'][i]['start'] - s['start'] if i < len(s['lines']) else 999

def hair_path(ctx, pts):
    ctx.move_to(*pts[0]); ctx.curve_to(*pts[1], *pts[2], *pts[3])

def bezier_pt(p, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p; u = 1 - t
    return (u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3, u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3)

def sc_hook(ctx, t, s):
    bg(ctx, '#F8EAE5', '#EFD3CC')
    ghost_number(ctx, '01', False, t)
    kicker(ctx, '01', 'HAIR & WATER', False, t)
    for i, wd in enumerate(('జుట్టు', 'రాలుతోందా?')):
        e = E('masked-line-rise', stagger(t, 0.0, i, 0.3, 0.08))
        draw_text(ctx, wd, 92, 236 + i * 148, 'te', 120, INK, 800, 1, ty=e['ty'] * 4, clip=e['inset'])
    e = E('headline-sweep', prog(t, 0.3, 0.6))
    draw_text(ctx, 'Hard water & your hair', 96, 548, 'serif', 52, '#6B3A44', 400, 1, tx=e['tx'], clip=e['inset'])
    # shower head (top right) with streams
    ap = E('card-pop', prog(t, 0.1, 0.5))
    ctx.save(); ctx.translate(780, 720); ctx.scale(ap['sx'], ap['sx']); ctx.translate(-780, -720)
    ctx.move_to(1080, 660); ctx.curve_to(960, 660, 900, 640, 860, 700); stroke(ctx, '#9AA4AE', 22, ap['opacity'])
    g = cairo.LinearGradient(700, 690, 860, 760)
    for o, c in ((0, '#F3F5F7'), (.5, '#B7C0C9'), (1, '#8A949E')): g.add_color_stop_rgba(o, *hexc(c, ap['opacity']))
    ctx.save(); ctx.translate(780, 730); ctx.rotate(-0.35); ctx.scale(1, 0.42); ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.restore()
    ctx.set_source(g); ctx.fill()
    ctx.restore()
    for j in range(9):   # falling water streams (deterministic dash flow)
        x0 = 700 + j * 20; y0 = 790 + j * 7
        ctx.move_to(x0, y0); ctx.line_to(x0 - 60 - j * 6, 1290)
        ctx.set_dash([26, 22], -(t * 420 + j * 13) % 48); stroke(ctx, WATER, 5, 0.75 * ap['opacity']); ctx.set_dash([])
    # comb with fallen strands (bottom left)
    ce = E('card-slide', prog(t, 0.45, 0.5))
    ctx.save(); ctx.translate(ce['tx'] * 3, 0)
    rrect(ctx, 96, 1080, 420, 58, 22); fill(ctx, ROSE, ce['opacity'])
    for k in range(17):
        rrect(ctx, 112 + k * 23.5, 1130, 12, 92, 6); fill(ctx, ROSE, ce['opacity'])
    strands = [((130, 1060), (220, 960), (330, 1180), (460, 1010)), ((170, 1250), (260, 1180), (360, 1320), (520, 1230)),
               ((90, 1190), (180, 1120), (240, 1300), (360, 1270))]
    for k, sp in enumerate(strands):
        p = E('diagram-stroke', stagger(t, 0.8, k, 0.7, 0.2))['pathProgress']
        pts = [bezier_pt(sp, q / 30) for q in range(31)]
        polyline_partial(ctx, pts, p); stroke(ctx, '#3B2A22', 3.5, 0.9 * ce['opacity'])
    ctx.restore()
    # line 2: lens on the bath water
    e = E('callout-reveal', prog(t, lt(s, 1), 0.5)); kp = E('soft-glow-pulse', prog(t, lt(s, 1) + 0.4, 1.4))
    if e['opacity'] > 0:
        cx, cy = 690 + e['tx'] * 4, 1080
        ctx.arc(cx, cy, 120, 0, 2 * math.pi); fill(ctx, '#FFFFFF', 0.35 * e['opacity'])
        ctx.arc(cx, cy, 120, 0, 2 * math.pi); stroke(ctx, INK, 10, e['opacity'])
        ctx.move_to(cx + 85, cy + 85); ctx.line_to(cx + 170, cy + 170); stroke(ctx, INK, 22, e['opacity'])
        ctx.save(); ctx.translate(cx, cy + 10); ctx.move_to(0, -62); ctx.curve_to(40, -10, 44, 14, 44, 24)
        ctx.arc(0, 24, 44, 0, math.pi); ctx.curve_to(-44, 14, -40, -10, 0, -62); ctx.restore()
        fill(ctx, WATER, e['opacity'])
        draw_text(ctx, 'BATH WATER', cx, cy + 135, 'sans', 24, INK, 700, e['opacity'], 'c', track=2)

def sc_minerals(ctx, t, s):
    bg(ctx, '#0B1B2E', '#13304F')
    ghost_number(ctx, '02', True, t)
    kicker(ctx, '02', 'HARD WATER', True, t)
    # legend
    for i, (col, sym, te, en) in enumerate(((CORAL, 'Ca²⁺', 'కాల్షియం', 'Calcium'), (MG, 'Mg²⁺', 'మెగ్నీషియం', 'Magnesium'))):
        e = E('card-slide', stagger(t, 0.15, i, 0.45, 0.15))
        if e['opacity'] <= 0: continue
        x = 96 + i * 470
        ctx.save(); ctx.translate(e['tx'] * 3, 0)
        ion(ctx, x + 46, 300, 44, col, sym, e['opacity'])
        draw_text(ctx, te, x + 110, 250, 'te', 46, WHITE, 700, e['opacity'])
        draw_text(ctx, en, x + 112, 322, 'sans', 26, '#9FB6CE', 500, e['opacity'])
        ctx.restore()
    # macro hair strand
    sp = ((-40, 1060), (300, 820), (700, 1180), (1120, 860))
    p = E('diagram-stroke', prog(t, 0.2, 0.9))['pathProgress']
    pts = [bezier_pt(sp, q / 60) for q in range(61)]
    for wdt, col, a in ((96, '#2A1A14', 1), (80, '#5A3A2A', 1), (30, '#8A5E44', 0.6)):
        polyline_partial(ctx, pts, p); stroke(ctx, col, wdt, a, cap=cairo.LINE_CAP_BUTT)
    for q in range(4, 60, 4):   # cuticle scale marks
        if q / 60 > p: break
        x, y = pts[q]; x2, y2 = pts[q + 1]; ang = math.atan2(y2 - y, x2 - x) + math.pi / 2
        ctx.move_to(x + 30 * math.cos(ang), y + 30 * math.sin(ang)); ctx.line_to(x - 10 * math.cos(ang) + 14, y - 10 * math.sin(ang))
        stroke(ctx, '#A57655', 3, 0.5)
    draw_text(ctx, 'HAIR STRAND · conceptual, magnified', 96, 1250, 'sans', 22, WHITE, 600, 0.55 * p, track=1)
    # ions drift down and settle on the strand surface; build-up grows during line 2
    rnd = np.random.default_rng(21); t2 = lt(s, 1)
    for i in range(26):
        u = 0.05 + 0.9 * rnd.random(); tx_, ty_ = bezier_pt(sp, u); ty_ -= 46 + rnd.random() * 8
        t0 = 0.6 + i * 0.22
        fp = E('flow-particle', prog(t, t0, 1.1))['particleProgress']
        if fp <= 0: continue
        sx_ = tx_ + (rnd.random() - 0.5) * 160 * (1 - fp); sy_ = 430 + (ty_ - 430) * ease(fp)
        col = CORAL if i % 2 == 0 else MG
        ion(ctx, sx_, sy_, 18 if fp < 1 else 15, col, None, 0.95)
    bu = E('water-rise', prog(t, t2, 2.0))['fillProgress']
    if bu > 0:   # whitish mineral film along the upper surface
        ctx.save(); polyline_partial(ctx, [(x, y - 40) for x, y in pts], 1)
        stroke(ctx, '#EDE7DA', 4 + 14 * bu, 0.75 * bu); ctx.restore()
        e = E('callout-reveal', prog(t, t2 + 0.3, 0.5))
        rrect(ctx, 560 + e['tx'], 640, 420, 84, 42); fill(ctx, '#EDE7DA', e['opacity'])
        draw_text(ctx, 'mineral build-up', 770 + e['tx'], 660, 'sans', 32, INK, 700, e['opacity'], 'c')

def sc_softener(ctx, t, s):
    bg(ctx, '#E6F5F1', '#D3ECE6')
    ghost_number(ctx, '03', False, t)
    kicker(ctx, '03', 'HOW A SOFTENER WORKS', False, t)
    t2, t3 = lt(s, 1), lt(s, 2)
    e = E('title-spring', prog(t, 0.1, 0.6))
    draw_text(ctx, 'వాటర్ సాఫ్టనర్', 92, 220, 'te', 84, INK, 800, e['opacity'], scale=e['sx'])
    tx0, ty0, tw, th = 100, 560, 330, 740
    ap = E('diagram-stroke', prog(t, 0.0, 0.8))['pathProgress']
    ctx.save(); ctx.translate(0, (1 - ap) * 30)
    tank(ctx, tx0, ty0, tw, th, '#FFFFFF', ap)
    ctx.save(); rrect(ctx, tx0 + 8, ty0 + 8, tw - 16, th - 16, (tw - 16) / 2); ctx.clip()
    bed_top = ty0 + 240; ctx.rectangle(tx0, bed_top, tw, th); fill(ctx, '#F3E2BE', ap)
    rnd = np.random.default_rng(5)
    for i in range(240):
        bx = tx0 + 18 + rnd.random() * (tw - 36); byy = bed_top + 14 + rnd.random() * (th - 270)
        if abs(bx - (tx0 + tw / 2)) < 22: continue
        pe = E('stacked-grid-cell', prog(t, 0.3 + (byy - bed_top) / 2400, 0.3))
        ctx.arc(bx, byy, (8 + rnd.random() * 3) * pe['sx'], 0, 2 * math.pi); fill(ctx, RESIN, 0.85 * pe['opacity'])
    ctx.restore()
    cx = tx0 + tw / 2
    rrect(ctx, cx - 12, ty0 - 40, 24, th, 12); fill(ctx, '#9DB8C4', ap)
    ctx.restore()
    inlet = [(20, ty0 - 75), (tx0 + 30, ty0 - 75)]
    up = [(cx, ty0 + th - 30), (cx, ty0 - 75), (tx0 + tw - 30, ty0 - 75), (560, ty0 - 75)]
    for pts, col in ((inlet, '#C04E35'), (up, '#1E8E82')):
        ctx.set_dash([2, 18]); polyline_partial(ctx, pts, ap); stroke(ctx, col, 6, 0.8); ctx.set_dash([])
    ctx.save(); rrect(ctx, tx0 + 8, ty0 + 8, tw - 16, th - 16, (tw - 16) / 2); ctx.clip()
    for i in range(14):
        fp = E('flow-particle', (t * 0.22 + i / 14) % 1.0)['particleProgress']
        x = tx0 + 50 + (i * 37) % (tw / 2 - 70); y = ty0 + 70 + fp * (th - 200)
        a = max(0, 1 - max(0, (fp - 0.25)) / 0.3) * ap
        ion(ctx, x, y, 14, CORAL if i % 2 else MG, None, a)
    ctx.restore()
    for i in range(6):
        x, y = point_on(up, E('flow-particle', (t * 0.25 + i / 6) % 1.0)['particleProgress'])
        ion(ctx, x, y, 12, NA, None, ap)
    rrect(ctx, tx0 + 30, ty0 - 110, tw - 60, 70, 18); fill(ctx, '#2C4A5A', ap)
    draw_text(ctx, 'RESIN TANK', cx, ty0 - 100, 'sans', 24, WHITE, 700, ap, 'c', track=2)
    draw_text(ctx, 'HARD IN', 24, ty0 - 140, 'sans', 24, '#C04E35', 700, ap, track=2)
    se = E('keyword-pulse', prog(t, t3, 0.8))
    draw_text(ctx, 'SOFT OUT', 440, ty0 - 140, 'sans', 24 * (se['sx'] if t > t3 else 1), '#1E8E82', 700, ap, track=2)
    # macro bead: Ca2+ and Mg2+ captured, Na+ released
    mx, my, mr = 760, 850, 250
    ci = E('callout-reveal', prog(t, 0.6, 0.6))
    ctx.move_to(tx0 + tw - 30, 900); ctx.line_to(mx - mr, my); stroke(ctx, '#2C4A5A', 2, 0.5 * ci['opacity'])
    if ci['opacity'] > 0:
        ctx.save()
        ctx.arc(mx, my, mr, 0, 2 * math.pi); fill(ctx, '#FFFFFF', ci['opacity'])
        ctx.arc(mx, my, mr, 0, 2 * math.pi); stroke(ctx, '#2C4A5A', 3, 0.7 * ci['opacity'])
        ctx.arc(mx, my, mr - 4, 0, 2 * math.pi); ctx.clip()
        g = cairo.RadialGradient(mx - 40, my - 50, 10, mx, my, 120)
        g.add_color_stop_rgba(0, *hexc('#F5D489', ci['opacity'])); g.add_color_stop_rgba(1, *hexc('#C68A2E', ci['opacity']))
        ctx.arc(mx, my, 112, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
        for k in range(8):
            a_ = k * math.pi / 4 + 0.2
            draw_text(ctx, '–', mx + 88 * math.cos(a_), my + 88 * math.sin(a_) - 22, 'sans', 30, '#6B4510', 800, ci['opacity'], 'c')
        for j, (col, lab, dang, sx0, sy0) in enumerate(((CORAL, 'Ca²⁺', -0.8, mx + 40, my - 260), (MG, 'Mg²⁺', 2.3, mx - 260, my + 60))):
            cap = prog(t, t2 + 0.1 + j * 0.5, 1.2)
            dock = (mx + 152 * math.cos(dang), my + 152 * math.sin(dang))
            ion(ctx, sx0 + (dock[0] - sx0) * ease(cap), sy0 + (dock[1] - sy0) * ease(cap), 40, col, lab, ci['opacity'] * min(1, cap * 4))
            rel = prog(t, t2 + 0.7 + j * 0.5, 1.4); d = ease(rel)
            for q, (a0, tgt) in enumerate(((dang - 0.35, (mx + 170, my + 150)), (dang + 0.35, (mx - 60, my + 200)))):
                tgt = tgt if j == 0 else (mx + 40 - q * 150, my - 190)
                b0 = (mx + 148 * math.cos(a0), my + 148 * math.sin(a0))
                ion(ctx, b0[0] + (tgt[0] - b0[0]) * d, b0[1] + (tgt[1] - b0[1]) * d, 28, NA, 'Na⁺', ci['opacity'])
        ctx.restore()
        draw_text(ctx, 'RESIN BEAD · conceptual', mx, my - mr - 46, 'sans', 22, INK, 600, 0.6 * ci['opacity'], 'c', track=1)
    eq = E('check-reveal', prog(t, t3, 0.6))
    if eq['opacity'] > 0:
        rrect(ctx, 520, 1140, 480, 120, 30); fill(ctx, INK, eq['opacity'])
        ctx.arc(590, 1200, 32, 0, 2 * math.pi); fill(ctx, GREEN, eq['opacity'])
        polyline_partial(ctx, [(574, 1201), (586, 1213), (607, 1188)], eq['pathProgress']); stroke(ctx, WHITE, 7, eq['opacity'])
        draw_text(ctx, 'Soft water', 640, 1152, 'sans', 44, WHITE, 700, eq['opacity'])
        draw_text(ctx, 'Ca²⁺ · Mg²⁺ held on the resin', 642, 1210, 'sans', 22, '#9EE6DC', 500, eq['opacity'])

def sc_lather(ctx, t, s):
    bg(ctx, '#EEE9F8', '#DCD3F0')
    kicker(ctx, '04', 'LATHER', False, t)
    e = E('title-spring', prog(t, 0.05, 0.5))
    draw_text(ctx, 'సబ్బు నురగ', 92, 220, 'te', 96, '#2B2147', 800, e['opacity'], scale=e['sx'])
    dv = E('comparison-split', prog(t, 0.1, 0.7))['dividerProgress']
    top, bot = 420, 1320
    for side in (0, 1):
        x0 = 64 if side == 0 else 552; w = 464
        a = min(1, dv * 1.4) if side == 0 else max(0, min(1, (dv - 0.3) * 1.6))
        if a <= 0: continue
        rrect(ctx, x0, top, w, bot - top, 40); fill(ctx, '#C9C6CF' if side == 0 else '#FFFFFF', 0.9 * a)
        # water basin
        ctx.save(); rrect(ctx, x0, top, w, bot - top, 40); ctx.clip()
        ctx.rectangle(x0, 1020, w, 400); fill(ctx, '#B8B2A6' if side == 0 else '#9FD3F2', 0.8 * a)
        rnd = np.random.default_rng(30 + side)
        n = 9 if side == 0 else 60
        for i in range(n):
            bx = x0 + 30 + rnd.random() * (w - 60); r = (6 + rnd.random() * 10) if side == 0 else (10 + rnd.random() * 26)
            if side == 0:
                by = 1000 - rnd.random() * 40
            else:
                br = E('bubble-rise', ((t * 0.35 + rnd.random()) % 1.0))
                by = max(top + 150, 1010 - rnd.random() * 330 + br['ty'] * 2)
            st = E('card-pop', stagger(t, 0.4, i % 20, 0.3, 0.03))
            ctx.arc(bx, by, r * st['sx'], 0, 2 * math.pi); fill(ctx, '#FFFFFF', 0.85 * a * st['opacity'])
            ctx.arc(bx, by, r * st['sx'], 0, 2 * math.pi); stroke(ctx, '#7E8FB8' if side else '#8F8A80', 2, 0.6 * a * st['opacity'])
        ctx.restore()
        rrect(ctx, x0 + w / 2 - 80, 1060, 160, 80, 24); fill(ctx, '#F2B6C6' if side else '#D9C9B8', a)   # soap bar
        draw_text(ctx, 'HARD WATER' if side == 0 else 'SOFT WATER', x0 + w / 2, top + 36, 'sans', 28, '#2B2147', 750, a, 'c', track=2)
        draw_text(ctx, 'less lather' if side == 0 else 'more lather', x0 + w / 2, top + 84, 'sans', 26, '#5C5478', 500, a, 'c')
        draw_text(ctx, 'హార్డ్ వాటర్' if side == 0 else 'సాఫ్ట్ వాటర్', x0 + w / 2, bot - 100, 'te', 40, '#2B2147', 700, a, 'c')

def sc_caution(ctx, t, s):
    bg(ctx, '#F5E6C8', '#EBD3A8')
    ghost_number(ctx, '05', False, t)
    kicker(ctx, '05', 'GOOD TO KNOW', False, t)
    for i, (txt, col) in enumerate((('Soft water is', INK), ('not a hair-fall', '#B2452E'), ('treatment.', '#B2452E'))):
        e = E('headline-sweep', prog(t, 0.05 + i * 0.12, 0.6))
        draw_text(ctx, txt, 92, 230 + i * 118, 'serif', 106, col, 400, 1, tx=e['tx'], clip=e['inset'])
    c = E('card-lift', prog(t, lt(s, 1) - 0.1, 0.5))
    if c['opacity'] > 0:
        ctx.save(); ctx.translate(0, c['ty'] * 3)
        rrect(ctx, 64, 760, 952, 460, 40); fill(ctx, '#FFFFFF', c['opacity'])
        # stethoscope line icon
        sp = E('diagram-stroke', prog(t, lt(s, 1) + 0.2, 0.9))['pathProgress']
        pts = [(200, 850), (200, 960), (236, 1010), (290, 1010), (326, 960), (326, 850)]
        polyline_partial(ctx, pts, sp); stroke(ctx, '#2C6E7A', 10, c['opacity'])
        tube = [(263, 1010), (263, 1080), (300, 1130), (380, 1120), (400, 1060)]
        polyline_partial(ctx, tube, max(0, sp * 1.4 - 0.4)); stroke(ctx, '#2C6E7A', 10, c['opacity'])
        if sp > 0.9:
            ctx.arc(400, 1040, 26, 0, 2 * math.pi); fill(ctx, '#2C6E7A', c['opacity'])
        draw_text(ctx, 'Hair fall continuing?', 470, 860, 'sans', 40, INK, 750, c['opacity'])
        draw_text(ctx, 'Consult a doctor.', 470, 920, 'sans', 40, '#2C6E7A', 750, c['opacity'])
        draw_text(ctx, 'Hair fall has many possible', 472, 1010, 'sans', 26, '#6E6152', 500, c['opacity'])
        draw_text(ctx, 'causes. Water is just one', 472, 1046, 'sans', 26, '#6E6152', 500, c['opacity'])
        draw_text(ctx, 'thing worth checking.', 472, 1082, 'sans', 26, '#6E6152', 500, c['opacity'])
        ctx.restore()

def sc_cta(ctx, t, s):
    bg(ctx, '#1559B7', '#0A2F6E')
    for k in range(3):
        e = E('ripple-expand', ((t * 0.22 + k / 3) % 1.0))
        ctx.arc(W * 0.78, 520, 80 + 520 * e['radiusProgress'], 0, 2 * math.pi); stroke(ctx, WHITE, 2, 0.12 * e['opacity'])
    kicker(ctx, '06', 'NEXT STEP', True, t)
    c = E('card-pop', prog(t, 0.05, 0.45))
    if c['opacity'] > 0:
        y = 300
        ctx.save(); ctx.translate(540, y + 150); ctx.scale(c['sx'], c['sx']); ctx.translate(-540, -(y + 150))
        rrect(ctx, 64, y, 952, 300, 40); fill(ctx, '#FFFFFF', 0.10 * c['opacity'])
        rrect(ctx, 64, y, 952, 300, 40); stroke(ctx, WHITE, 1.5, 0.3 * c['opacity'])
        # test tube icon with water level
        rrect(ctx, 130, y + 50, 70, 200, 35); stroke(ctx, WHITE, 6, c['opacity'])
        lv = E('water-rise', prog(t, 0.4, 0.9))['fillProgress']
        ctx.save(); rrect(ctx, 130, y + 50, 70, 200, 35); ctx.clip()
        ctx.rectangle(130, y + 250 - 140 * lv, 70, 200); fill(ctx, '#7FD3FF', c['opacity']); ctx.restore()
        draw_text(ctx, 'వాటర్ టెస్ట్', 260, y + 66, 'te', 60, WHITE, 800, c['opacity'])
        draw_text(ctx, 'Test your home water', 262, y + 160, 'sans', 34, '#CFE3FF', 500, c['opacity'])
        ctx.restore()
    t2 = lt(s, 1)
    e = E('title-spring', prog(t, t2 - 0.1, 0.6)); ce = E('cta-emphasis', prog(t, t2 + 0.8, 0.9))
    if e['opacity'] > 0:
        sc = e['sx'] * ce['sx']
        rrect(ctx, 64, 700, 952, 330, 44); fill(ctx, '#FFFFFF', e['opacity'])
        draw_text(ctx, 'aquakart.co.in', 540, 760, 'serif', 124, BRAND_D, 400, e['opacity'], 'c', scale=sc)
        ul = E('underline-draw', prog(t, t2 + 0.25, 0.6))['pathProgress']
        uw = text_w('aquakart.co.in', 'serif', 124, 400)
        ctx.move_to(540 - uw / 2, 940); ctx.line_to(540 - uw / 2 + uw * ul, 940); stroke(ctx, CORAL, 8, e['opacity'])
        draw_text(ctx, 'Water softeners & water testing', 540, 966, 'sans', 26, '#4B5B6A', 500, e['opacity'], 'c')

SCENE_FN = {'hook': sc_hook, 'minerals': sc_minerals, 'softener': sc_softener, 'lather': sc_lather, 'caution': sc_caution, 'cta': sc_cta}
SWOOSH_COLORS = [('#C2546B', '#7FD3FF'), ('#2FB8A9', '#E8664A'), ('#8E63DB', '#F5D489'), ('#E8664A', '#F5E6C8'), ('#1559B7', '#FFFFFF')]
TRANS = 0.6

def caption_layer(ctx, T):
    """Word-level karaoke from the provider's timestamps; Telugu words are never split."""
    for si, s in enumerate(SCENES):
        L = s['lines']
        for j, l in enumerate(L):
            nxt = L[j + 1]['start'] if j + 1 < len(L) else None
            hold_end = nxt if nxt else min(l['end'] + 0.25, s['end'] - TRANS / 2)
            if s['id'] == 'cta' and j == len(L) - 1: hold_end = SCENES[-1]['end']
            if not (l['start'] - 0.08 <= T < hold_end): continue
            if l.get('url'): return l          # the on-screen URL card is the caption for this beat
            pin = E('masked-line-rise', prog(T, l['start'] - 0.08, 0.22))
            pout = 1 - prog(T, hold_end - 0.12, 0.12) if not nxt else 1
            if nxt and L[j + 1].get('url'): pout = 1 - prog(T, nxt - 0.2, 0.2)       # fade before the URL card takes over
            if j == 0: pout *= E('focus-reveal', prog(T, l['start'] - 0.08, 0.2))['opacity']   # card fades in, no pop
            SZ, GAPW, MAXW = 54, 16, 880
            lines = [[]]; cur = 0
            for wd in l['words']:
                ww = text_w(wd[0], 'te', SZ, 750)
                if cur and cur + GAPW + ww > MAXW: lines.append([]); cur = 0
                lines[-1].append((wd, ww)); cur += (GAPW if cur else 0) + ww
            hh = 30 + len(lines) * 84 + 56 + 26
            y0 = 1640 - hh
            rrect(ctx, 56, y0, 968, hh, 30); ctx.set_source_rgba(*hexc('#0B1B2E', 0.86 * pout)); ctx.fill()
            rrect(ctx, 56, y0 + 26, 8, hh - 52, 4); ctx.set_source_rgba(*hexc('#7FD3FF', pout)); ctx.fill()
            for k, ln in enumerate(lines):
                x = 96
                for (wd, ww) in ln:
                    spoken = T >= wd[1]; active = wd[1] <= T < wd[2] + 0.08
                    col = '#FFD27A' if active else WHITE
                    a = (1.0 if spoken else 0.5) * pout
                    kp = E('keyword-pulse', prog(T, wd[1], max(0.2, wd[2] - wd[1]))) if active else {'sx': 1}
                    draw_text(ctx, wd[0], x, y0 + 22 + k * 84, 'te', SZ, col, 750, a, ty=pin['ty'] * 3, clip=pin['inset'],
                              scale=1 + (kp['sx'] - 1) * 0.5)
                    x += ww + GAPW
            draw_text(ctx, l['en'], 98, y0 + 30 + len(lines) * 84, 'sans', 32, '#BFD4EA', 500, pout * pin.get('opacity', 1))
            return l
    return None

# ----------------------------------------------------------------- compositor
def scene_at(T):
    for i, s in enumerate(SCENES):
        if T < s['end'] or i == len(SCENES) - 1: return i
    return len(SCENES) - 1

def render_scene(i, T):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    s = SCENES[i]; SCENE_FN[s['id']](ctx, T - s['start'], s)
    ctx.set_source_surface(GRAIN, 0, 0); ctx.paint()
    return surf

def swoosh(ctx, A, B, p, colors):
    """Curved diagonal swoosh: B revealed behind a two-tone ribbon sweeping bottom-left -> top-right."""
    th = math.radians(58); ax, ay = math.cos(th), -math.sin(th); bx, by = -ay, ax
    corners = [(0, 0), (W, 0), (0, H), (W, H)]
    us = [x * ax + y * ay for x, y in corners]; vs = [x * bx + y * by for x, y in corners]
    umin, umax, vmin, vmax = min(us), max(us), min(vs) - 50, max(vs) + 50
    amp, w1, w2 = 140, 150, 70
    u0 = (umin - amp - w1 - w2) + (umax + amp - (umin - amp - w1 - w2)) * p
    def edge(v, off):
        return u0 + off + amp * math.sin(math.pi * (v - vmin) / (vmax - vmin))
    def xy(u, v): return (u * ax + v * bx, u * ay + v * by)
    vsamp = [vmin + (vmax - vmin) * k / 40 for k in range(41)]
    ctx.set_source_surface(A, 0, 0); ctx.paint()
    def region(o1, o2):
        ctx.new_path(); pts = [xy(edge(v, o1), v) for v in vsamp] + [xy(edge(v, o2), v) for v in reversed(vsamp)]
        ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path()
    region(-5000, w2); ctx.save(); ctx.clip(); ctx.set_source_surface(B, 0, 0); ctx.paint(); ctx.restore()
    region(w2 - 2, w2 + w1)
    g = cairo.LinearGradient(*xy(u0, 0), *xy(u0 + w1 + w2 + 2 * amp, 0))
    g.add_color_stop_rgba(0, *hexc(colors[0])); g.add_color_stop_rgba(1, *hexc(colors[0], 0.92)); ctx.set_source(g); ctx.fill()
    region(0, w2); ctx.set_source_rgba(*hexc(colors[1], 0.95)); ctx.fill()
    region(w2 + w1 - 2, w2 + w1 + 10); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()

LOGO_SURF = None; CHIP = (52, 60, 168, 168)
def logo_overlay(ctx):
    x, y, w, h = CHIP
    rrect(ctx, x + 2, y + 6, w, h, 40); ctx.set_source_rgba(0, 0, 0, 0.14); ctx.fill()
    rrect(ctx, x, y, w, h, 40); ctx.set_source_rgba(1, 1, 1, 1.0); ctx.fill()
    ctx.set_source_surface(LOGO_SURF, x + (w - LOGO_SURF.get_width()) / 2, y + (h - LOGO_SURF.get_height()) / 2)
    ctx.paint()

def render_frame(f):
    T = f / FPS
    i = scene_at(T)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(out)
    trans = None
    for k in range(1, len(SCENES)):
        b = SCENES[k]['start']
        if b - TRANS / 2 <= T < b + TRANS / 2: trans = k
    if trans:
        b = SCENES[trans]['start']; p = (T - (b - TRANS / 2)) / TRANS
        rp = 1 - E('wipe-left', p)['inset'][1] / 100     # eased reveal from the hub preset
        A = render_scene(trans - 1, min(T, SCENES[trans - 1]['end'] - 1e-3))
        Bs = render_scene(trans, max(T, b))
        swoosh(ctx, A, Bs, rp, SWOOSH_COLORS[trans - 1])
    else:
        ctx.set_source_surface(render_scene(i, T), 0, 0); ctx.paint()
    if not trans: caption_layer(ctx, T)
    logo_overlay(ctx)
    out.flush()
    a = np.frombuffer(out.get_data(), np.uint8).reshape(H, out.get_stride() // 4, 4)[:, :W, :]
    x, y, w, h = CHIP
    chip = a[y + 16:y + h - 16, x + 16:x + w - 16, :3].astype(np.int16)
    diff = float(np.abs(chip - REF_CHIP).max()) if REF_CHIP is not None else -1
    return a.tobytes(), diff

REF_CHIP = None
def init():
    global GRAIN, LOGO_SURF, REF_CHIP
    GRAIN = _grain()
    logo = Image.open(R + 'assets/logo-original.png').convert('RGBA')
    bbox = logo.getchannel('A').getbbox()          # aspect-preserving scale of the untouched file
    s = 110 / (bbox[3] - bbox[1])
    logo = logo.resize((round(logo.width * s), round(logo.height * s)), Image.LANCZOS)
    LOGO_SURF = _to_surface(logo)
    # reference chip rendered on black and on white: chip interior must be identical on every frame
    ref = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(ref); c.set_source_rgb(0, 0, 0); c.paint(); logo_overlay(c)
    ref.flush(); a = np.frombuffer(ref.get_data(), np.uint8).reshape(H, ref.get_stride() // 4, 4)[:, :W, :]
    x, y, w, h = CHIP
    REF_CHIP = a[y + 16:y + h - 16, x + 16:x + w - 16, :3].astype(np.int16)

if __name__ == '__main__':
    import multiprocessing as mp
    mode = sys.argv[1] if len(sys.argv) > 1 else 'video'
    if mode == 'stills':
        init(); times = [float(x) for x in sys.argv[2].split(',')]
        for T in times:
            buf, d = render_frame(int(round(T * FPS)))
            a = np.frombuffer(buf, np.uint8).reshape(H, W, 4)
            Image.fromarray(a[..., [2, 1, 0]]).save(R + f'frames/still_{T:05.2f}.png'); print(T, 'logo diff', d)
        sys.exit()
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe(); outp = R + 'out/aquakart-hair-hardwater-telugu.mp4'
    cmd = [ff, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', R + 'audio/master.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
           '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
           '-t', f'{NFRAMES / FPS:.3f}', '-movflags', '+faststart', outp]
    t0 = time.time(); proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    diffs = []
    with mp.Pool(4, initializer=init) as pool:
        for k, (buf, d) in enumerate(pool.imap(render_frame, range(NFRAMES), chunksize=6)):
            proc.stdin.write(buf); diffs.append(d)
            if k % 150 == 0: print(f'frame {k}/{NFRAMES}  {time.time() - t0:.1f}s', flush=True)
    proc.stdin.close(); proc.wait()
    el = time.time() - t0
    json.dump({'frames': NFRAMES, 'render_seconds': round(el, 1), 'logo_chip_max_diff_per_frame': diffs,
               'frames_logo_exact': sum(1 for d in diffs if d <= 2), 'ffmpeg_exit': proc.returncode},
              open(R + 'out/render-log.json', 'w'))
    print(f'done {NFRAMES} frames in {el:.1f}s; logo exact on {sum(1 for d in diffs if d <= 2)}/{NFRAMES}; ffmpeg={proc.returncode}')
