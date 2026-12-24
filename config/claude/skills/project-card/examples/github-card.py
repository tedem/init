# Draws the .github card: python3 -I gh.py out.svg
import math,sys
W,H=1280,640; cx,cy,R=948,320,236; M=96
def pt(d,r): return cx+r*math.cos(math.radians(d)),cy-r*math.sin(math.radians(d))
F="font-family=\"Inter, 'Helvetica Neue', Arial, sans-serif\""
w,h=312,72; x0,y0=cx-w/2,cy+104
o=[]; a=o.append
a(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="disc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f5fae"/><stop offset="1" stop-color="#0a1f3f"/></linearGradient>
    <linearGradient id="rim" x1=".15" y1="0" x2=".85" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".45" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#fff" stop-opacity=".35"/></linearGradient>
    <linearGradient id="step" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset="1" stop-color="#fff" stop-opacity=".03"/></linearGradient>
    <linearGradient id="tile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8cc4ff"/><stop offset="1" stop-color="#3d8ff2"/></linearGradient>
    <linearGradient id="chip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".26"/><stop offset="1" stop-color="#fff" stop-opacity=".14"/></linearGradient>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
    <clipPath id="under"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{h/2}"/></clipPath>
  </defs>
  <rect width="{W}" height="{H}" fill="#000"/>
  <g id="screen">
    <circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#disc)"/>''')
for r in (R*.7,R*.38): a(f'    <circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="url(#step)"/>')
spots=[pt(d,R*.7) for d in (90,38,142,-14,194)]
for x,y in spots: a(f'    <path d="M{cx} {cy}L{x:.1f} {y:.1f}" stroke="#9fceff" stroke-opacity=".55" stroke-width="5"/>')
for x,y in spots: a(f'    <rect x="{x-25:.1f}" y="{y-25:.1f}" width="50" height="50" rx="14" fill="url(#tile)"/>')
a(f'    <circle cx="{cx}" cy="{cy}" r="{R-1.5}" fill="none" stroke="url(#rim)" stroke-width="3"/>\n  </g>')
# The one file, with a folded corner and three lines of text.
dw,dh,f=100,126,30; dx,dy=cx-dw/2,cy-dh/2
a(f'  <rect x="{dx}" y="{dy+10}" width="{dw}" height="{dh}" rx="16" fill="#000" opacity=".5" filter="url(#soft)"/>')
a(f'  <path d="M{dx+16} {dy}H{dx+dw-f}L{dx+dw} {dy+f}V{dy+dh-16}a16 16 0 0 1 -16 16H{dx+16}a16 16 0 0 1 -16 -16V{dy+16}a16 16 0 0 1 16 -16Z" fill="#fff"/>')
a(f'  <path d="M{dx+dw-f} {dy}V{dy+f-10}a10 10 0 0 0 10 10H{dx+dw}Z" fill="#b9d6f7"/>')
for i,l in enumerate((56,56,36)): a(f'  <path d="M{dx+22} {dy+54+i*21}h{l}" stroke="#2f6fbd" stroke-width="8" stroke-linecap="round"/>')
a(f'  <rect x="{x0}" y="{y0+12}" width="{w}" height="{h}" rx="{h/2}" fill="#000" opacity=".45" filter="url(#soft)"/>')
a(f'  <g clip-path="url(#under)"><use href="#screen" filter="url(#soft)"/><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#050f1f" opacity=".45"/></g>')
a(f'  <rect x="{x0+1}" y="{y0+1}" width="{w-2}" height="{h-2}" rx="{h/2-1}" fill="url(#chip)" stroke="url(#rim)" stroke-width="2"/>')
a(f'  <text x="{cx}" y="{y0+h/2+10}" font-size="28" font-weight="600" text-anchor="middle" fill="#fff" {F}>CONTRIBUTING.md</text>')
a(f'  <text x="{M-9}" y="300" font-size="140" font-weight="600" letter-spacing="-5" fill="#fff" {F}>.github</text>')
for i,l in enumerate(('One set of rules','for all my projects.')): a(f'  <text x="{M}" y="{402+i*48}" font-size="36" font-weight="500" letter-spacing="-.6" fill="#a1a1a6" {F}>{l}</text>')
a('</svg>')
open(sys.argv[1],'w').write('\n'.join(o)+'\n')
