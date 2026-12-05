import weasyprint, subprocess, os, sys

THEMES = {
 'dark':   dict(bg='#18012b', fg='#ffffff', sub='#d9cfe6', acc='#f7a823', card='rgba(255,255,255,.06)', line='rgba(255,255,255,.14)', logo='<img class="logo" src="logo_light.png">', pill_bg='linear-gradient(90deg,#f7931e,#f2d54a)', pill_fg='#18012b'),
 'cream':  dict(bg='#fff6e9', fg='#18012b', sub='#5b4a6e', acc='#e8790b', card='#ffffff', line='rgba(24,1,43,.12)', logo='<img class="logo" src="logo_dark.png">', pill_bg='#18012b', pill_fg='#f7a823'),
 'orange': dict(bg='linear-gradient(150deg,#f7931e 0%,#f5b33a 55%,#f2d54a 100%)', fg='#18012b', sub='#3d2352', acc='#ffffff', card='rgba(255,255,255,.35)', line='rgba(24,1,43,.18)', logo='<span class="lgbox"><img class="logo" src="logo_light.png" style="height:62px"></span>', pill_bg='#18012b', pill_fg='#f7a823'),
 'lilac':  dict(bg='#efe6f8', fg='#18012b', sub='#5b4a6e', acc='#e8790b', card='#ffffff', line='rgba(24,1,43,.12)', logo='<img class="logo" src="logo_dark.png">', pill_bg='linear-gradient(90deg,#f7931e,#f2d54a)', pill_fg='#18012b'),
}

def star(x, y, s, color, rot=0):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg)" width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M50 0 C55 35 65 45 100 50 C65 55 55 65 50 100 C45 65 35 55 0 50 C35 45 45 35 50 0Z" fill="{color}"/></svg>'

def buddy(x, y, s, body='#f7931e', face='#18012b', arm='up'):
    # friendly blob character
    arms = ('<path d="M22 112 Q2 80 14 58" stroke="%s" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M178 112 Q198 80 186 58" stroke="%s" stroke-width="9" fill="none" stroke-linecap="round"/>' % (body, body)) if arm=='up' else \
           ('<path d="M24 130 Q4 150 18 170" stroke="%s" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M176 120 Q205 100 196 70" stroke="%s" stroke-width="9" fill="none" stroke-linecap="round"/>' % (body, body))
    return f'''<svg style="position:absolute;left:{x}px;top:{y}px" width="{s}" height="{s*1.1}" viewBox="0 0 200 220">{arms}
<path d="M40 190 C10 150 20 60 100 52 C180 60 190 150 160 190 Z" fill="{body}"/>
<circle cx="78" cy="118" r="9" fill="{face}"/><circle cx="122" cy="118" r="9" fill="{face}"/>
<path d="M80 145 Q100 165 120 145" stroke="{face}" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M70 190 L66 212 M130 190 L134 212" stroke="{body}" stroke-width="10" stroke-linecap="round"/></svg>'''

def squiggle(x, y, w, color):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{w}" height="40" viewBox="0 0 200 40"><path d="M2 20 Q27 2 52 20 T102 20 T152 20 T198 20" stroke="{color}" stroke-width="6" fill="none" stroke-linecap="round"/></svg>'

def dots(x, y, color):
    s = ''.join(f'<circle cx="{10+i*28}" cy="{10+j*28}" r="5" fill="{color}"/>' for i in range(5) for j in range(4))
    return f'<svg style="position:absolute;left:{x}px;top:{y}px" width="140" height="112">{s}</svg>'

CSS = '''@page{size:1080px 1350px;margin:0}*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:%(bg)s;color:%(fg)s;font-family:Poppins,sans-serif;position:relative;overflow:hidden}
.wrap{position:absolute;inset:0;padding:86px 90px}
.logo{height:80px;display:block}
.lgbox{display:inline-block;background:#18012b;border-radius:18px;padding:10px 16px}
.pill{display:inline-block;font-size:25px;font-weight:600;letter-spacing:4px;text-transform:uppercase;background:%(pill_bg)s;color:%(pill_fg)s;padding:10px 24px;border-radius:40px}
h1{font-weight:700;line-height:1.06}
h1 em{font-style:normal;color:%(acc)s}
.sub{color:%(sub)s;font-weight:300;line-height:1.45}
.card{background:%(card)s;border:2px solid %(line)s;border-radius:28px}
.foot{position:absolute;left:90px;right:90px;bottom:76px;display:flex;justify-content:space-between;align-items:center;font-size:27px;color:%(sub)s;border-top:2px solid %(line)s;padding-top:32px}
.cta{background:linear-gradient(90deg,#f7931e,#f2d54a);color:#18012b;font-weight:700;padding:18px 34px;border-radius:50px;font-size:27px}
.ctad{background:#18012b;color:#f7a823;font-weight:700;padding:18px 34px;border-radius:50px;font-size:27px}
.swipe{font-weight:600;color:%(acc)s}
.num{font-size:200px;font-weight:700;line-height:.9;color:%(acc)s}
.badge{display:inline-block;font-size:27px;padding:13px 26px;border-radius:40px;border:2px solid %(line)s;margin:0 12px 14px 0;font-weight:500}
'''

def render(name, theme, inner, foot=None):
    t = THEMES[theme]
    html = f'<html><head><meta charset="utf-8"><style>{CSS % t}</style></head><body>{inner}'
    if foot is not None:
        html += f'<div class="foot">{foot}</div>'
    html += '</body></html>'
    weasyprint.HTML(string=html, base_url='.').write_pdf(f'{name}.pdf')
    subprocess.run(['pdftoppm', '-r', '96', '-png', '-singlefile', f'{name}.pdf', name], check=True)
    os.remove(f'{name}.pdf')
    return t
