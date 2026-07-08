#!/usr/bin/env python3
import cairosvg
DARK='#1F2A37'; MUT='#6B7682'; ORANGE='#E8622A'; LINE='#E3DED7'; CARD='#FBFAF8'
# zone colors
Zc={'outer':'#16607A','vest':'#E8622A','inner':'#475569','bottom':'#8B5A2B','acc':'#7B4FB5'}

def tee(fill):
    return f'<path d="M40,24 L25,40 L34,49 L41,44 L41,94 L79,94 L79,44 L86,49 L95,40 L80,24 Q60,36 40,24 Z" fill="{fill}"/>'
def jacket(fill):
    return (f'<path d="M40,26 L24,42 L33,52 L40,47 L40,96 L80,96 L80,47 L87,52 L96,42 L80,26 L63,31 L60,26 L57,31 Z" fill="{fill}"/>'
            f'<rect x="58.5" y="31" width="3" height="65" fill="#ffffff" opacity="0.55"/>'
            f'<path d="M57,31 L60,40 L63,31 Z" fill="#ffffff" opacity="0.5"/>')
def vest(fill):
    return (f'<path d="M45,28 L38,35 L38,96 L82,96 L82,35 L75,28 L63,33 L60,28 L57,33 Z" fill="{fill}"/>'
            f'<rect x="58.5" y="33" width="3" height="63" fill="#ffffff" opacity="0.55"/>'
            f'<rect x="44" y="66" width="13" height="16" rx="2" fill="#ffffff" opacity="0.35"/>'
            f'<rect x="63" y="66" width="13" height="16" rx="2" fill="#ffffff" opacity="0.35"/>')
def pants(fill):
    return (f'<path d="M38,26 H82 L80,98 H64 L60,54 H58 L54,98 H40 Z" fill="{fill}"/>'
            f'<rect x="38" y="26" width="44" height="7" fill="#ffffff" opacity="0.3"/>')
def glasses(fill):
    return (f'<rect x="20" y="44" width="30" height="22" rx="9" fill="{fill}"/>'
            f'<rect x="70" y="44" width="30" height="22" rx="9" fill="{fill}"/>'
            f'<rect x="50" y="50" width="20" height="6" fill="{fill}"/>'
            f'<rect x="10" y="46" width="12" height="5" rx="2" fill="{fill}"/>'
            f'<rect x="98" y="46" width="12" height="5" rx="2" fill="{fill}"/>')

ICON={'tee':tee,'jacket':jacket,'vest':vest,'pants':pants,'glasses':glasses}

def card(x,y,w,h,num,color,icon,title,examples):
    s=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>']
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="3" fill="{color}"/>')
    # number badge
    s.append(f'<circle cx="{x+26}" cy="{y+30}" r="15" fill="{color}"/>')
    s.append(f'<text x="{x+26}" y="{y+36}" font-family="Arial" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">{num}</text>')
    s.append(f'<text x="{x+50}" y="{y+36}" font-family="Arial" font-size="16" font-weight="700" fill="{DARK}">{title}</text>')
    # icon
    s.append(f'<g transform="translate({x+w/2-60},{y+46}) scale(1.0)">{ICON[icon](color)}</g>')
    # examples
    yy=y+h-len(examples)*17-12
    for ex in examples:
        s.append(f'<text x="{x+16}" y="{yy}" font-family="Arial" font-size="12.5" fill="{MUT}">{ex}</text>'); yy+=17
    return ''.join(s)

# ============ GRAPHIC 1: LAYERING SYSTEM + FORMULA ============
W1,H1=1560,640
g=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W1}" height="{H1}" viewBox="0 0 {W1} {H1}">',
   f'<rect width="{W1}" height="{H1}" fill="#fff"/>']
g.append(f'<text x="40" y="46" font-family="Arial" font-size="26" font-weight="800" fill="{DARK}">Sistem Layering Outfit Host</text>')
g.append(f'<text x="40" y="72" font-family="Arial" font-size="15" fill="{MUT}">Bangun outfit dari 5 lapisan. Pilih item per lapisan, lalu kombinasikan dengan rumus di bawah.</text>')
cards=[
 ('1',Zc['inner'],'tee','INNER / Atasan Dasar',['Kaos, polo, longsleeve','Warna: hitam, putih, netral','Fungsi: dasar layering']),
 ('2',Zc['outer'],'jacket','OUTER / Jaket',['Technical jacket (khaki/hitam)','Puffer, windbreaker reflektif','Hero produk Antarestar']),
 ('3',Zc['vest'],'vest','VEST / Layer (STATEMENT)',['Utility/tactical, hydration vest','1 warna pop: merah/maroon/biru','Di-layer DI ATAS jaket']),
 ('4',Zc['bottom'],'pants','BAWAHAN',['Denim, cargo, jogger','Cream/khaki netral','Fit pas, tidak kebesaran']),
 ('5',Zc['acc'],'glasses','AKSESORIS',['Kacamata sport (signature)','Topi, tas/backpack','Pelengkap, jangan berlebih']),
]
cw=288; ch=300; gap=(W1-80-cw*5)/4; x0=40; cy=100
for i,c in enumerate(cards):
    g.append(card(x0+i*(cw+gap),cy,cw,ch,*c))
# formula band
fy=430; g.append(f'<rect x="40" y="{fy}" width="{W1-80}" height="170" rx="16" fill="#FDEEE7"/>')
g.append(f'<rect x="40" y="{fy}" width="8" height="170" rx="4" fill="{ORANGE}"/>')
g.append(f'<text x="70" y="{fy+40}" font-family="Arial" font-size="20" font-weight="800" fill="{ORANGE}">RUMUS MIX &amp; MATCH</text>')
# blocks
def fb(x,txt,col,w=300):
    return (f'<rect x="{x}" y="{fy+60}" width="{w}" height="56" rx="10" fill="#fff" stroke="{col}" stroke-width="2"/>'
            f'<text x="{x+w/2}" y="{fy+94}" font-family="Arial" font-size="16" font-weight="700" fill="{col}" text-anchor="middle">{txt}</text>')
g.append(fb(70,'80% NETRAL (base)','#475569',360))
g.append(f'<text x="450" y="{fy+96}" font-family="Arial" font-size="30" font-weight="800" fill="{MUT}" text-anchor="middle">+</text>')
g.append(fb(480,'1 STATEMENT (vest/warna)',ORANGE,420))
g.append(f'<text x="920" y="{fy+96}" font-family="Arial" font-size="30" font-weight="800" fill="{MUT}" text-anchor="middle">+</text>')
g.append(fb(950,'AKSESORIS',Zc['acc'],260))
g.append(f'<text x="70" y="{fy+150}" font-family="Arial" font-size="15" font-weight="700" fill="{DARK}">Aturan emas: maksimal 1 warna statement. Jangan dua warna mencolok bertabrakan dalam satu look.</text>')
g.append('</svg>')
open('mix1.svg','w').write(''.join(g))
cairosvg.svg2png(bytestring=''.join(g).encode(),write_to='mix_layering.png',scale=2.0)

# ============ GRAPHIC 2: COLOR PALETTE GUIDE ============
W2,H2=1560,680
p=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}">',
   f'<rect width="{W2}" height="{H2}" fill="#fff"/>']
p.append(f'<text x="40" y="46" font-family="Arial" font-size="26" font-weight="800" fill="{DARK}">Panduan Warna Outfit</text>')
p.append(f'<text x="40" y="72" font-family="Arial" font-size="15" fill="{MUT}">Netral sebagai dasar, statement maksimal 1, dan hindari warna yang bermasalah di kamera.</text>')

def sw(x,y,col,name,dark=False,size=92):
    s=[f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="12" fill="{col}" stroke="{LINE}" stroke-width="1.5"/>']
    s.append(f'<text x="{x+size/2}" y="{y+size+20}" font-family="Arial" font-size="13" fill="{DARK}" text-anchor="middle">{name}</text>')
    return ''.join(s)

def rowlabel(x,y,txt,col,sub):
    return (f'<rect x="{x}" y="{y-26}" width="270" height="40" rx="8" fill="{col}"/>'
            f'<text x="{x+16}" y="{y}" font-family="Arial" font-size="17" font-weight="800" fill="#fff">{txt}</text>'
            f'<text x="{x+300}" y="{y-2}" font-family="Arial" font-size="13.5" fill="{MUT}">{sub}</text>')

# NETRAL
y1=150; p.append(rowlabel(40,y1,'BOLEH — NETRAL (Base)','#0E9A8C','Pakai sebagai dasar 80% outfit'))
neut=[('#C2A878','Khaki/Tan'),('#1F2A37','Hitam'),('#ECE3D4','Cream'),('#46627A','Denim'),('#6E6A45','Olive'),('#3A4654','Charcoal')]
for i,(c,n) in enumerate(neut): p.append(sw(40+i*150,y1+24,c,n))
# STATEMENT
y2=340; p.append(rowlabel(40,y2,'STATEMENT (Maks 1)',ORANGE,'Lewat vest / 1 item \u2014 jadi titik fokus'))
stm=[('#C0392B','Merah'),('#7B2D2B','Maroon'),('#2E9BD6','Biru'),('#E8622A','Oranye')]
for i,(c,n) in enumerate(stm): p.append(sw(40+i*150,y2+24,c,n))
# AVOID
y3=520; p.append(rowlabel(40,y3,'HINDARI','#C0392B','Bermasalah saat kena lighting / kamera'))
av=[('#C8FF2E','Neon'),('#FFFFFF','Putih full')]
for i,(c,n) in enumerate(av):
    x=40+i*150; p.append(sw(x,y3+24,c,n))
    p.append(f'<line x1="{x}" y1="{y3+24}" x2="{x+92}" y2="{y3+24+92}" stroke="#C0392B" stroke-width="4"/>')
    p.append(f'<line x1="{x+92}" y1="{y3+24}" x2="{x}" y2="{y3+24+92}" stroke="#C0392B" stroke-width="4"/>')
# pattern swatch (busy stripes) avoid
xp=40+2*150
p.append(f'<defs><pattern id="st" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#fff"/><rect width="5" height="10" fill="#222"/></pattern></defs>')
p.append(f'<rect x="{xp}" y="{y3+24}" width="92" height="92" rx="12" fill="url(#st)" stroke="{LINE}" stroke-width="1.5"/>')
p.append(f'<text x="{xp+46}" y="{y3+24+92+20}" font-family="Arial" font-size="13" fill="{DARK}" text-anchor="middle">Motif rapat</text>')
p.append(f'<line x1="{xp}" y1="{y3+24}" x2="{xp+92}" y2="{y3+24+92}" stroke="#C0392B" stroke-width="4"/>')
p.append(f'<line x1="{xp+92}" y1="{y3+24}" x2="{xp}" y2="{y3+24+92}" stroke="#C0392B" stroke-width="4"/>')
p.append('</svg>')
open('mix2.svg','w').write(''.join(p))
cairosvg.svg2png(bytestring=''.join(p).encode(),write_to='mix_palette.png',scale=2.0)
print('rendered mix_layering.png & mix_palette.png')
