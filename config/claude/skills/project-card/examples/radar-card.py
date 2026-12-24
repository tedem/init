# Draws the card: python3 -I card.py out.svg
import math,sys
W,H=1280,640; cx,cy,R=948,320,236; M=96
beam,span,n=38,120,120
def pt(d,r): return cx+r*math.cos(math.radians(d)),cy-r*math.sin(math.radians(d))
F="font-family=\"Inter, 'Helvetica Neue', Arial, sans-serif\""
o=[]; a=o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a(f'''  <defs>
    <linearGradient id="disc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c6b41"/><stop offset="1" stop-color="#07281a"/></linearGradient>
    <linearGradient id="rim" x1=".15" y1="0" x2=".85" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".45" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#fff" stop-opacity=".35"/></linearGradient>
    <linearGradient id="step" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset="1" stop-color="#fff" stop-opacity=".03"/></linearGradient>
    <linearGradient id="chip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".26"/><stop offset="1" stop-color="#fff" stop-opacity=".14"/></linearGradient>
    <clipPath id="round"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
    <filter id="smooth" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="1.2"/></filter>''')
bx,by=pt(76,132); w,h=270,76; x0,y0=cx-w/2,cy+42
a(f'    <clipPath id="under"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{h/2}"/></clipPath>\n  </defs>')
a(f'  <rect width="{W}" height="{H}" fill="#000"/>')
a('  <g id="radar">')
a(f'    <circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#disc)"/>')
for r in (R*.7,R*.38): a(f'    <circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="url(#step)"/>')
a('    <g clip-path="url(#round)" filter="url(#smooth)">')
for i in reversed(range(n)):
    k=.78*(1-i/n)**1.7
    x1,y1=pt(beam+span*i/n,R+12); x2,y2=pt(beam+span*(i+1)/n,R+12)
    a(f'      <path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{R+12} {R+12} 0 0 0 {x2:.1f} {y2:.1f}Z" fill="#30d158" fill-opacity="{k:.3f}"/>')
a('    </g>')
x,y=pt(beam,R+10); a(f'    <path d="M{cx} {cy}L{x:.1f} {y:.1f}" stroke="#d6ffe2" stroke-width="6" clip-path="url(#round)"/>')
a(f'    <circle cx="{cx}" cy="{cy}" r="11" fill="#fff"/>')
a(f'    <circle cx="{cx}" cy="{cy}" r="{R-1.5}" fill="none" stroke="url(#rim)" stroke-width="3"/>\n  </g>')
a(f'  <circle cx="{bx:.1f}" cy="{by:.1f}" r="30" fill="#ff9f0a" opacity=".75" filter="url(#soft)"/><circle cx="{bx:.1f}" cy="{by:.1f}" r="17" fill="#ffb340" stroke="#fff" stroke-width="5"/>')
# The one label, on a blurred copy of what lies under it.
a(f'  <rect x="{x0}" y="{y0+12}" width="{w}" height="{h}" rx="{h/2}" fill="#000" opacity=".45" filter="url(#soft)"/>')
a(f'  <g clip-path="url(#under)"><use href="#radar" filter="url(#soft)"/><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#04140c" opacity=".45"/></g>')
a(f'  <rect x="{x0+1}" y="{y0+1}" width="{w-2}" height="{h-2}" rx="{h/2-1}" fill="url(#chip)" stroke="url(#rim)" stroke-width="2"/>')
b=y0+h/2+12
a(f'  <text x="{cx}" y="{b}" font-size="34" text-anchor="middle" xml:space="preserve" {F}><tspan font-weight="500" fill="#ffc56b">fixed</tspan><tspan font-weight="500" fill="#fff" fill-opacity=".7">  →  </tspan><tspan font-weight="600" fill="#fff">fix</tspan></text>')
a(f'  <text x="{M-9}" y="322" font-size="164" font-weight="600" letter-spacing="-5" fill="#fff" {F}>radar</text>')
for i,l in enumerate(('Catches what is off','in a commit message.')): a(f'  <text x="{M}" y="{392+i*48}" font-size="36" font-weight="500" letter-spacing="-.6" fill="#a1a1a6" {F}>{l}</text>')
a('</svg>')
open(sys.argv[1],'w').write('\n'.join(o)+'\n')
