# Draws the examples: python3 -I rules.py out.svg
import sys
W,H=1280,816; L,RR=96,1184; top,rh=196,108; X1,X2,XA,X3=136,458,772,816
INK,DIM,BAD,OK='#fff','#a1a1a6','#ffb340','#30d158'
F="font-family=\"Inter, 'Helvetica Neue', Arial, sans-serif\""
# feature, why, type, then the message in parts: (text, marked)
rows=[
 ('Type fits files','app/Post.php is code, not docs',[('docs',1),(': add post drafts',0)],[('feat',1),(': add post drafts',0)]),
 ('Verb comes first','In the imperative, as Git does',[('feat: ',0),('added',1),(' dark theme',0)],[('feat: ',0),('add',1),(' dark theme',0)]),
 ('Names spelled right','The way their makers do',[('feat: add ',0),('github',1),(' login',0)],[('feat: add ',0),('GitHub',1),(' login',0)]),
 ('Code in backticks','And files by their whole name',[('docs: update ',0),('readme',1)],[('docs: update ',0),('`README.md`',1)]),
 ('American English','Like the code around it',[('fix: use ring ',0),('colour',1)],[('fix: use ring ',0),('color',1)]),
]
o=[]; a=o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a(f'  <rect width="{W}" height="{H}" fill="#000"/>')
a(f'  <text x="{L-3}" y="132" font-size="58" font-weight="600" letter-spacing="-1.8" fill="{INK}" {F}>It reads the words. And the files.</text>')
a(f'  <rect x="{L}" y="{top}" width="{RR-L}" height="{rh*len(rows)}" rx="32" fill="#1c1c1e"/>')
def msg(x,y,parts,color,under):
    s=''.join(f'<tspan fill="{color}" font-weight="600"{under}>{t}</tspan>' if m else f'<tspan>{t}</tspan>' for t,m in parts)
    a(f'  <text x="{x}" y="{y}" font-size="26" font-weight="500" letter-spacing="-.3" fill="{DIM if under else INK}" xml:space="preserve" {F}>{s}</text>')
for i,(t,why,bad,good) in enumerate(rows):
    y=top+i*rh; m=y+rh/2
    if i: a(f'  <path d="M{X1} {y}H{RR}" stroke="#38383a" stroke-width="1.5"/>')
    a(f'  <text x="{X1}" y="{m-5}" font-size="27" font-weight="600" letter-spacing="-.4" fill="{INK}" {F}>{t}</text>')
    a(f'  <text x="{X1}" y="{m+26}" font-size="20" font-weight="500" fill="{DIM}" {F}>{why}</text>')
    msg(X2,m+9,bad,BAD,' text-decoration="underline"')
    a(f'  <path d="M{XA-10} {m}h19m-8 -8l8 8l-8 8" fill="none" stroke="{DIM}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    msg(X3,m+9,good,OK,'')
a('</svg>')
open(sys.argv[1],'w').write('\n'.join(o)+'\n')
