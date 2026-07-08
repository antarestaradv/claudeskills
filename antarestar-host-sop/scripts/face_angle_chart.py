#!/usr/bin/env python3
# Multi-angle makeup face chart for Antarestar SOP
import cairosvg

PANEL_W, PANEL_H = 360, 560
GAP = 16
N = 5
TOTAL_W = N*PANEL_W + (N-1)*GAP
TOTAL_H = PANEL_H

C = {
 'base':'#0E9A8C','alis':'#A06A35','mata':'#8E63C9',
 'pipi':'#E85D9B','hidung':'#E8893B','bibir':'#C0392B'
}
SKIN='#F0D6BE'; SKIN_SH='#E3C0A2'; HAIR='#6E4A2B'; HAIR_SH='#5A3A21'
OUTLINE='#C9A98E'; DARK='#1F2A37'; MUT='#7C8794'; LINE='#E2DCD5'

def pin(cx,cy,num,color,r=15):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r+3}" fill="#fff" opacity="0.95"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'
            f'<text x="{cx}" y="{cy+5}" font-family="Arial" font-size="16" font-weight="700" '
            f'fill="#fff" text-anchor="middle">{num}</text>')

def shade(color,op):  # translucent makeup wash
    return color, op

# ---------- FRONT ----------
def front(ox):
    cx = ox + PANEL_W/2
    g = [f'<g transform="translate({ox},0)">']
    # hair back
    g.append(f'<path d="M80,150 C70,60 290,60 280,150 C300,250 300,360 250,400 '
             f'C300,300 295,160 180,150 C65,160 60,300 110,400 C60,360 60,250 80,150 Z" fill="{HAIR}"/>')
    # neck + shoulders
    g.append(f'<path d="M150,360 L150,420 C150,450 210,450 210,420 L210,360 Z" fill="{SKIN_SH}"/>')
    g.append(f'<path d="M70,520 C70,440 130,415 180,415 C230,415 290,440 290,520 Z" fill="#E8C4A8"/>')
    # face
    face=('M180,95 C246,95 284,150 284,206 C284,272 250,346 180,378 '
          'C110,346 76,272 76,206 C76,150 114,95 180,95 Z')
    g.append(f'<path d="{face}" fill="{SKIN}" stroke="{OUTLINE}" stroke-width="1.5"/>')
    # cheek shadow hint
    # hair front frame
    g.append(f'<path d="M180,95 C120,95 86,140 80,200 C70,150 95,70 180,72 C265,70 290,150 280,200 C274,140 240,95 180,95 Z" fill="{HAIR}"/>')
    # ---- makeup washes ----
    # blush
    g.append(f'<ellipse cx="128" cy="258" rx="28" ry="20" fill="{C["pipi"]}" opacity="0.30"/>')
    g.append(f'<ellipse cx="232" cy="258" rx="28" ry="20" fill="{C["pipi"]}" opacity="0.30"/>')
    # eyeshadow
    g.append(f'<ellipse cx="138" cy="208" rx="24" ry="12" fill="{C["mata"]}" opacity="0.28"/>')
    g.append(f'<ellipse cx="222" cy="208" rx="24" ry="12" fill="{C["mata"]}" opacity="0.28"/>')
    # ---- features ----
    # brows
    g.append(f'<path d="M112,188 Q138,176 166,186" stroke="{C["alis"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="M194,186 Q222,176 248,188" stroke="{C["alis"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # eyes
    for ex in (138,222):
        g.append(f'<path d="M{ex-22},210 Q{ex},198 {ex+22},210 Q{ex},220 {ex-22},210 Z" fill="#fff" stroke="{DARK}" stroke-width="1.5"/>')
        g.append(f'<circle cx="{ex}" cy="209" r="7" fill="#5A4632"/>')
        g.append(f'<path d="M{ex-22},210 Q{ex},196 {ex+22},210" stroke="{DARK}" stroke-width="2.2" fill="none"/>')
    # nose
    g.append(f'<path d="M180,212 L176,256 Q180,264 188,258" stroke="{SKIN_SH}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    # lips
    g.append(f'<path d="M156,300 Q180,292 204,300 Q180,316 156,300 Z" fill="{C["bibir"]}" opacity="0.85"/>')
    g.append(f'<path d="M156,300 Q180,303 204,300" stroke="#8a2820" stroke-width="1.3" fill="none"/>')
    # ---- pins ----
    g.append(pin(180,150,'1',C['base']))      # base forehead
    g.append(pin(258,176,'2',C['alis']))       # alis
    g.append(pin(258,210,'3',C['mata']))       # mata
    g.append(pin(108,258,'4',C['pipi']))       # pipi
    g.append(pin(180,238,'5',C['hidung']))     # hidung
    g.append(pin(180,330,'6',C['bibir']))      # bibir
    g.append('</g>')
    return ''.join(g)

# ---------- THREE-QUARTER (param: mirror) ----------
def three_quarter(ox, mirror=False):
    g=[f'<g transform="translate({ox},0)">']
    inner=[]
    # draw facing-left base; mirror via transform if needed
    HAIR_BACK=(f'<path d="M95,150 C80,60 300,55 290,170 C310,280 300,380 250,410 '
               f'C300,300 300,170 200,150 C120,150 95,260 120,400 C70,360 70,250 95,150 Z" fill="{HAIR}"/>')
    inner.append(HAIR_BACK)
    inner.append(f'<path d="M150,360 L150,420 C150,452 215,452 218,420 L210,360 Z" fill="{SKIN_SH}"/>')
    inner.append(f'<path d="M60,520 C70,440 130,415 185,415 C240,415 295,445 300,520 Z" fill="#E8C4A8"/>')
    # face turned ~30deg to left: nose toward left
    face=('M165,92 C235,90 268,150 266,210 C264,278 232,352 162,372 '
          'C112,360 92,300 96,235 C100,150 110,95 165,92 Z')
    inner.append(f'<path d="{face}" fill="{SKIN}" stroke="{OUTLINE}" stroke-width="1.5"/>')
    # hair front frame (right/far side fuller)
    inner.append(f'<path d="M165,92 C120,95 100,150 96,235 C84,160 110,68 175,72 C255,72 280,150 268,210 C262,150 230,95 165,92 Z" fill="{HAIR}"/>')
    # makeup
    inner.append(f'<ellipse cx="135" cy="262" rx="30" ry="21" fill="{C["pipi"]}" opacity="0.34" transform="rotate(-12 135 262)"/>')  # near cheek prominent
    inner.append(f'<ellipse cx="216" cy="252" rx="18" ry="15" fill="{C["pipi"]}" opacity="0.20"/>')  # far cheek faint
    inner.append(f'<ellipse cx="135" cy="206" rx="22" ry="11" fill="{C["mata"]}" opacity="0.28" transform="rotate(-8 135 206)"/>')
    inner.append(f'<ellipse cx="214" cy="200" rx="15" ry="9" fill="{C["mata"]}" opacity="0.20"/>')
    # brows
    inner.append(f'<path d="M108,190 Q132,178 160,188" stroke="{C["alis"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    inner.append(f'<path d="M196,184 Q218,176 236,186" stroke="{C["alis"]}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # eyes
    inner.append(f'<path d="M114,210 Q135,200 156,210 Q135,219 114,210 Z" fill="#fff" stroke="{DARK}" stroke-width="1.4"/>')
    inner.append(f'<circle cx="133" cy="209" r="7" fill="#5A4632"/>')
    inner.append(f'<path d="M114,210 Q135,198 156,210" stroke="{DARK}" stroke-width="2.2" fill="none"/>')
    inner.append(f'<path d="M198,204 Q214,196 230,204 Q214,212 198,204 Z" fill="#fff" stroke="{DARK}" stroke-width="1.3"/>')
    inner.append(f'<circle cx="214" cy="203" r="6" fill="#5A4632"/>')
    # nose (protruding left)
    inner.append(f'<path d="M150,205 C138,228 128,248 140,258 Q150,262 156,256" stroke="{SKIN_SH}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    # lips
    inner.append(f'<path d="M138,302 Q166,294 192,300 Q166,316 140,308 Z" fill="{C["bibir"]}" opacity="0.85"/>')
    inner.append(f'<path d="M138,302 Q166,304 192,300" stroke="#8a2820" stroke-width="1.2" fill="none"/>')
    # pins
    inner.append(pin(175,150,'1',C['base']))
    inner.append(pin(238,172,'2',C['alis']))
    inner.append(pin(214,182,'3',C['mata']))
    inner.append(pin(112,266,'4',C['pipi']))
    inner.append(pin(142,238,'5',C['hidung']))
    inner.append(pin(166,332,'6',C['bibir']))
    body=''.join(inner)
    if mirror:
        g.append(f'<g transform="translate({PANEL_W},0) scale(-1,1)">{body}</g>')
        # un-mirror pin numbers (text would be flipped) -> redraw pins on top normally
    else:
        g.append(body)
    g.append('</g>')
    return ''.join(g), (mirror)

# ---------- PROFILE (facing left) ----------
def profile(ox, mirror=False):
    g=[f'<g transform="translate({ox},0)">']
    inner=[]
    # hair (back/right + top)
    inner.append(f'<path d="M150,80 C250,55 300,140 300,230 C300,330 270,400 235,415 '
                 f'C275,330 285,200 220,150 C200,110 175,90 150,80 Z" fill="{HAIR}"/>')
    # neck
    inner.append(f'<path d="M205,350 C210,390 215,410 215,420 L255,420 L250,350 Z" fill="{SKIN_SH}"/>')
    inner.append(f'<path d="M150,520 C150,450 200,420 255,418 C300,440 305,470 305,520 Z" fill="#E8C4A8"/>')
    # profile silhouette (front contour on left)
    prof=('M150,82 '
          'C120,92 104,140 102,178 '          # forehead
          'C101,190 100,196 96,202 '          # brow ridge
          'C88,210 78,224 74,238 '            # nose bridge->tip
          'C72,244 78,250 90,250 '            # nose tip/base
          'C100,250 104,256 100,264 '         # under nose / philtrum
          'C96,272 100,278 110,279 '          # upper lip
          'C104,286 104,294 112,298 '         # lower lip
          'C118,302 122,312 122,322 '         # chin
          'C124,336 138,346 162,348 '         # chin bottom -> jaw
          'C200,350 230,330 235,290 '         # jaw to back
          'C245,230 240,150 200,115 '         # up back of face into hair
          'C185,98 168,86 150,82 Z')
    inner.append(f'<path d="{prof}" fill="{SKIN}" stroke="{OUTLINE}" stroke-width="1.6"/>')
    # ear
    inner.append(f'<path d="M190,210 C175,205 172,235 188,238 C200,236 200,214 190,210 Z" fill="{SKIN_SH}" stroke="{OUTLINE}" stroke-width="1"/>')
    # hair front edge over forehead
    inner.append(f'<path d="M150,82 C120,92 106,135 104,176 C98,150 110,92 165,84 C195,90 215,120 215,150 C205,118 180,90 150,82 Z" fill="{HAIR}"/>')
    # makeup: blush on cheek (visible from side), contour under cheekbone
    inner.append(f'<ellipse cx="150" cy="262" rx="30" ry="22" fill="{C["pipi"]}" opacity="0.30" transform="rotate(-18 150 262)"/>')
    inner.append(f'<path d="M165,300 Q190,288 215,300" stroke="{C["hidung"]}" stroke-width="10" opacity="0.18" fill="none" stroke-linecap="round"/>') # contour jaw hint
    # eyeshadow (side)
    inner.append(f'<ellipse cx="120" cy="200" rx="16" ry="9" fill="{C["mata"]}" opacity="0.26" transform="rotate(-10 120 200)"/>')
    # brow
    inner.append(f'<path d="M104,186 Q120,178 140,184" stroke="{C["alis"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # eye (side - almond)
    inner.append(f'<path d="M110,202 Q124,196 138,202 Q126,209 110,202 Z" fill="#fff" stroke="{DARK}" stroke-width="1.3"/>')
    inner.append(f'<circle cx="120" cy="201" r="5.5" fill="#5A4632"/>')
    inner.append(f'<path d="M110,202 Q124,194 138,202" stroke="{DARK}" stroke-width="2" fill="none"/>')
    # lips (side)
    inner.append(f'<path d="M96,272 Q108,270 112,278 Q108,284 98,282 Q94,277 96,272 Z" fill="{C["bibir"]}" opacity="0.85"/>')
    # pins
    inner.append(pin(150,140,'1',C['base']))
    inner.append(pin(130,168,'2',C['alis']))
    inner.append(pin(108,196,'3',C['mata']))
    inner.append(pin(160,268,'4',C['pipi']))
    inner.append(pin(86,242,'5',C['hidung']))
    inner.append(pin(96,300,'6',C['bibir']))
    body=''.join(inner)
    if mirror:
        g.append(f'<g transform="translate({PANEL_W},0) scale(-1,1)">{body}</g>')
    else:
        g.append(body)
    g.append('</g>')
    return ''.join(g)

# ---- compose ----
def panel_bg(ox):
    return f'<rect x="{ox}" y="0" width="{PANEL_W}" height="{PANEL_H}" fill="#FBFAF8"/>'

def caption(ox, label):
    return (f'<rect x="{ox}" y="{PANEL_H-58}" width="{PANEL_W}" height="58" fill="#F2EEE8"/>'
            f'<rect x="{ox}" y="{PANEL_H-58}" width="{PANEL_W}" height="3" fill="{C["pipi"]}" opacity="0.0"/>'
            f'<text x="{ox+PANEL_W/2}" y="{PANEL_H-22}" font-family="Arial" font-size="17" font-weight="700" fill="{DARK}" text-anchor="middle">{label}</text>')

labels=['PROFIL KIRI','TIGA-PEREMPAT KIRI','DEPAN','TIGA-PEREMPAT KANAN','PROFIL KANAN']
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{TOTAL_W}" height="{TOTAL_H}" viewBox="0 0 {TOTAL_W} {TOTAL_H}">',
       f'<rect width="{TOTAL_W}" height="{TOTAL_H}" fill="#fff"/>']

xs=[i*(PANEL_W+GAP) for i in range(N)]
# 1) backgrounds
for i,ox in enumerate(xs):
    parts.append(panel_bg(ox))
# 2) faces
parts.append(profile(xs[0], mirror=False))            # profil kiri (menghadap kiri)
tq_l,_=three_quarter(xs[1], mirror=False)
parts.append(tq_l)                                    # 3/4 kiri
parts.append(front(xs[2]))                            # depan
tq_r,_=three_quarter(xs[3], mirror=True)
parts.append(tq_r)                                    # 3/4 kanan (mirror)
parts.append(profile(xs[4], mirror=True))             # profil kanan (mirror)

# Because mirrored panels flip the pin numbers, redraw pins upright on mirrored ones:
def mx(x): return PANEL_W - x
for (ox, fn) in [(xs[3],'tq'),(xs[4],'pf')]:
    if fn=='tq':
        pts=[(175,150,'1','base'),(238,172,'2','alis'),(214,182,'3','mata'),(112,266,'4','pipi'),(142,238,'5','hidung'),(166,332,'6','bibir')]
    else:
        pts=[(150,140,'1','base'),(130,168,'2','alis'),(108,196,'3','mata'),(160,268,'4','pipi'),(86,242,'5','hidung'),(96,300,'6','bibir')]
    for (px,py,nm,zk) in pts:
        parts.append(pin(ox+mx(px),py,nm,C[zk]))

# 3) captions on top (so labels not covered by shoulders)
for i,ox in enumerate(xs):
    parts.append(caption(ox, labels[i]))

parts.append('</svg>')
svg=''.join(parts)
open('face_angles.svg','w').write(svg)
cairosvg.svg2png(bytestring=svg.encode(), write_to='face_angles.png', scale=2.0)
print('rendered face_angles.png')
