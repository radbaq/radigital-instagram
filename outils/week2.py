# Semaine du 14 décembre 2026 — formats « signature » Radigital
# Exécuter depuis le dossier outils :  python week2.py
import weasyprint, subprocess, os
from gen import star, buddy, squiggle, dots

P='#18012b'; O='#f7931e'; Y='#f2d54a'; C='#fff6e9'; L='#efe6f8'

BASE = '''@page{size:1080px 1350px;margin:0}*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:Poppins,sans-serif;position:relative;overflow:hidden}
.hand{font-family:Caveat,cursive}.mono{font-family:'Space Mono',monospace}.anton{font-family:Anton,sans-serif}
.abs{position:absolute}
'''

def out(name, body, css='', bg=P, fg='#fff'):
    html = f'<html><head><meta charset="utf-8"><style>{BASE}body{{background:{bg};color:{fg}}}{css}</style></head><body>{body}</body></html>'
    weasyprint.HTML(string=html, base_url='.').write_pdf(f'{name}.pdf')
    subprocess.run(['pdftoppm','-r','96','-png','-singlefile',f'{name}.pdf',name],check=True)
    os.remove(f'{name}.pdf')

def foot(left, right, dark=True):
    c = '#b8a8cc' if dark else '#5b4a6e'
    return f'<div class="abs" style="left:80px;right:80px;bottom:64px;display:flex;justify-content:space-between;align-items:center;font-size:26px;color:{c}"><span>{left}</span>{right}</div>'

CTA  = lambda t: f'<span style="background:linear-gradient(90deg,{O},{Y});color:{P};font-weight:700;padding:16px 30px;border-radius:50px;font-size:26px">{t}</span>'
CTAD = lambda t: f'<span style="background:{P};color:#f7a823;font-weight:700;padding:16px 30px;border-radius:50px;font-size:26px">{t}</span>'

# ───────── 1. Lundi : écran verrouillé (notifications) ─────────
notifs = [('📞','Téléphone','Appel entrant · 514 ••• ••42','maintenant'),
          ('✉️','Formulaire du site','Nouvelle demande de soumission','il y a 4 min'),
          ('📅','Prise de rendez-vous','Rendez-vous réservé jeudi 10 h','il y a 18 min'),
          ('✉️','Formulaire du site','« Êtes-vous disponibles en janvier ? »','il y a 41 min')]
nh = ''.join(f'''<div style="background:rgba(255,255,255,.16);border-radius:34px;padding:26px 30px;margin-bottom:18px;display:flex;gap:22px;align-items:center">
<div style="flex:0 0 74px;height:74px;border-radius:18px;background:linear-gradient(135deg,{O},{Y});display:flex;align-items:center;justify-content:center;font-size:38px">{i}</div>
<div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:24px;color:#e9def5"><b style="font-weight:600">{a}</b><span>{t}</span></div>
<div style="font-size:30px;margin-top:4px;font-weight:500">{b}</div></div></div>''' for i,a,b,t in notifs)
out('lun-notifications', f'''
<div class="abs" style="inset:0;background:radial-gradient(circle at 80% 10%,rgba(247,147,30,.55),rgba(24,1,43,0) 55%),radial-gradient(circle at 10% 90%,rgba(242,213,74,.25),rgba(24,1,43,0) 50%)"></div>
<div class="abs" style="left:0;right:0;top:90px;text-align:center"><div style="font-size:30px;color:#e9def5">lundi 14 décembre</div>
<div style="font-size:190px;font-weight:300;line-height:1;letter-spacing:-4px">9:41</div></div>
<div class="abs" style="left:90px;right:90px;top:430px">{nh}</div>
<div class="abs" style="left:90px;right:90px;top:1000px"><div style="font-size:52px;font-weight:700;line-height:1.1">Le genre de notifications<br>qu'on aime <span style="color:#f7a823">vous faire recevoir.</span></div></div>
{foot('radigital.ca', CTA('Écrivez « NOTIF » en DM'))}''')

# ───────── 2. Mardi : carrousel lettre au Père Noël d'une dentiste ─────────
paper = f'background:{C};background-image:repeating-linear-gradient(0deg,transparent 0 63px,rgba(24,1,43,.08) 63px 65px);'
out('mar-dentiste-1', f'''{star(860,90,90,O,12)}{star(960,230,40,Y)}
<div class="abs" style="left:90px;top:80px;font-size:26px;font-weight:600;letter-spacing:4px;color:{O}">LETTRE AU PÈRE NOËL</div>
<div class="abs hand" style="left:90px;right:110px;top:170px;font-size:62px;line-height:65px;color:{P}">
Cher Père Noël,<br><br>Cette année, j'ai été une dentiste très sage.<br>Je voudrais seulement :<br>
<span style="color:#c0560a">• un agenda plein en janvier</span><br><span style="color:#c0560a">• moins de rendez-vous annulés</span><br>
<span style="color:#c0560a">• des patients qui me trouvent sur Google</span><br><br>Merci !<br>Une dentiste de Montréal 🦷</div>
<div class="abs" style="right:90px;bottom:150px;font-size:28px;font-weight:600;color:{O}">Glissez →</div>
<div class="abs" style="left:90px;bottom:150px"><img src="logo_dark.png" style="height:60px"></div>''', bg=C, fg=P, css='body{'+paper+'}')

out('mar-dentiste-2', f'''{star(880,110,80,O,10)}{squiggle(90,1120,240,O)}
<div class="abs" style="left:90px;right:90px;top:120px"><div class="anton" style="font-size:150px;line-height:.95;color:#f7a823">DÉCEMBRE</div>
<div style="font-size:52px;font-weight:700;margin-top:30px;line-height:1.15">Beaucoup de patients veulent utiliser leurs assurances avant le 31.</div>
<p style="font-size:32px;color:#d9cfe6;margin-top:30px;line-height:1.5;font-weight:300">Plusieurs régimes collectifs se renouvellent le 1<sup>er</sup> janvier. Ce qui n'est pas utilisé est souvent perdu. Beaucoup cherchent donc un rendez-vous rapidement.</p></div>
{foot('radigital.ca','<span style="color:#f7a823;font-weight:600">2/4 →</span>')}''')

out('mar-dentiste-3', f'''{star(880,110,80,P,10)}{buddy(760,900,220,P,'#f7a823','up')}
<div class="abs" style="left:90px;right:90px;top:120px"><div class="anton" style="font-size:170px;line-height:.95;color:#fff">JANVIER</div>
<div style="font-size:52px;font-weight:700;margin-top:30px;line-height:1.15;color:{P}">Les régimes repartent à zéro. Les résolutions aussi.</div>
<p style="font-size:32px;color:#3d2352;margin-top:30px;line-height:1.5;max-width:640px">Nettoyage, examen, blanchiment, orthodontie : c'est le moment où les gens prennent rendez-vous. Votre clinique doit être visible avant les autres.</p></div>
{foot('radigital.ca',f'<span style="color:{P};font-weight:600">3/4 →</span>',dark=False)}''', bg=f'linear-gradient(150deg,{O},#f5b33a 55%,{Y})', fg=P)

out('mar-dentiste-4', f'''{star(860,100,110,O,10)}{star(970,270,45,Y)}{dots(80,1000,'rgba(255,255,255,.1)')}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:76px"></div>
<div class="abs" style="left:90px;right:90px;top:280px"><div style="font-size:70px;font-weight:700;line-height:1.08">Dentistes, physios,<br>chiros, cliniques :<br><span style="color:#f7a823">on prépare votre janvier.</span></div>
<div style="margin-top:50px;font-size:32px;line-height:1.9;color:#e9def5">✦ Campagnes locales par spécialité<br>✦ Annonces conformes aux règles de la santé<br>✦ Suivi des appels et des rendez-vous<br>✦ Aucun contrat, dès 250 $/mois</div></div>
{foot('radigital.ca', CTA('Écrivez « CLINIQUE » en DM'))}''')

# ───────── 3. Mercredi : conversation texto ─────────
def bubble(t, me=False):
    if me:
        return f'<div style="display:flex;justify-content:flex-end;margin:14px 0"><div style="background:linear-gradient(135deg,{O},{Y});color:{P};padding:22px 30px;border-radius:38px 38px 10px 38px;font-size:31px;max-width:700px;font-weight:500">{t}</div></div>'
    return f'<div style="display:flex;margin:14px 0"><div style="background:#ffffff;color:{P};padding:22px 30px;border-radius:38px 38px 38px 10px;font-size:31px;max-width:700px;box-shadow:0 4px 14px rgba(24,1,43,.06)">{t}</div></div>'
chat = ''.join([
 bubble("Salut ! C'est combien pour gérer mes Google Ads ?"),
 bubble("Dès 250 $/mois. Frais de démarrage unique de 250 $.", True),
 bubble("Ok… et le contrat, c'est 12 mois ?"),
 bubble("Aucun contrat. Vous arrêtez quand vous voulez.", True),
 bubble("Attends. Et le compte, il m'appartient ?"),
 bubble("Oui, il est à votre nom. Toujours.", True),
 bubble("Pourquoi personne ne m'a dit ça avant 😳"),
])
out('mer-texto', f'''
<div class="abs" style="left:0;right:0;top:0;height:170px;background:#fff;border-bottom:2px solid rgba(24,1,43,.08);display:flex;align-items:center;gap:22px;padding:0 70px">
<div style="width:96px;height:96px;border-radius:50%;background:{P};display:flex;align-items:center;justify-content:center"><img src="logo_light.png" style="height:34px"></div>
<div><div style="font-size:32px;font-weight:600;color:{P}">Radigital Marketing</div><div style="font-size:22px;color:#16a34a">● En ligne</div></div></div>
<div class="abs" style="left:70px;right:70px;top:200px">{chat}</div>
<div class="abs" style="left:70px;right:70px;bottom:150px;font-size:44px;font-weight:700;color:{P};line-height:1.15">Simple, transparent, <span style="color:#e8790b">sans attache.</span></div>
{foot('radigital.ca', CTAD('Écrivez-nous en DM'), dark=False)}''', bg=L, fg=P)

# ───────── 4. Jeudi : carrousel « Google Ads expliqué avec l'hiver à Montréal » ─────────
snow = ''.join(f'<div class="abs" style="left:{(i*137)%1040}px;top:{(i*211)%1300}px;width:{6+(i%4)*3}px;height:{6+(i%4)*3}px;border-radius:50%;background:#fff;opacity:{.25+(i%3)*.2}"></div>' for i in range(70))
out('jeu-hiver-1', f'''{snow}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:72px"></div>
<div class="abs" style="left:90px;right:90px;top:300px"><div class="anton" style="font-size:140px;line-height:1.02;letter-spacing:1px">GOOGLE ADS<br><span style="color:#f7a823">EXPLIQUÉ</span><br>AVEC L'HIVER<br>À MONTRÉAL</div>
<div style="font-size:36px;margin-top:40px;color:#e9def5">❄️ 4 leçons que votre char vous a déjà apprises</div></div>
{foot('radigital.ca','<span style="color:#f7a823;font-weight:600">Glissez →</span>')}''')

lessons = [
 ('🚗','Réchauffer le char avant de partir','La phase d\'apprentissage','Une nouvelle campagne a besoin de quelques semaines pour que Google apprenne. Tout changer après 3 jours, c\'est partir avec le moteur froid.', C, P),
 ('🛞','Mettre ses pneus d\'hiver','Adapter les campagnes à la saison','Vos clients ne cherchent pas la même chose en décembre qu\'en juillet. Vos annonces non plus.', L, P),
 ('❄️','Déneiger son entrée','Les mots-clés négatifs','On enlève tout ce qui bloque le chemin : les recherches qui ne mènent jamais à un client.', C, P),
 ('🧂','Saler l\'entrée chaque matin','L\'optimisation hebdomadaire','Une fois ne suffit pas. Un compte rentable s\'entretient chaque semaine, sinon ça glisse.', L, P),
]
for k,(e,a,b,d,bg,fg) in enumerate(lessons):
    out(f'jeu-hiver-{k+2}', f'''{star(880,100,80,O,10)}{dots(80,1080,'rgba(24,1,43,.12)')}
<div class="abs" style="left:90px;right:90px;top:110px"><div style="font-size:120px">{e}</div>
<div style="font-size:26px;font-weight:600;letter-spacing:4px;color:#8a7a9e;margin-top:30px">EN HIVER</div>
<div style="font-size:56px;font-weight:700;line-height:1.1;margin-top:8px">{a}</div>
<div style="font-size:60px;color:{O};margin:24px 0;font-weight:700">=</div>
<div style="font-size:26px;font-weight:600;letter-spacing:4px;color:{O}">DANS GOOGLE ADS</div>
<div style="font-size:56px;font-weight:700;line-height:1.1;margin-top:8px;color:#e8790b">{b}</div>
<p style="font-size:30px;line-height:1.5;color:#5b4a6e;margin-top:30px">{d}</p></div>
{foot('radigital.ca',f'<span style="color:#e8790b;font-weight:600">{k+2}/6 →</span>',dark=False)}''', bg=bg, fg=fg)

out('jeu-hiver-6', f'''{snow}{buddy(700,790,300,O,P,'up')}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:72px"></div>
<div class="abs" style="left:90px;right:90px;top:290px"><div style="font-size:74px;font-weight:700;line-height:1.08">Vous, gérez<br>votre entreprise.<br><span style="color:#f7a823">On s'occupe<br>du déneigement.</span></div>
<p style="font-size:32px;color:#e9def5;margin-top:36px;max-width:560px;line-height:1.5">Gestion Google Ads dès 250 $/mois, sans contrat.</p></div>
{foot('radigital.ca', CTA('Écrivez « HIVER » en DM'))}''')

# ───────── 5. Vendredi : reçu de fin d'année (humoristique, fictif) ─────────
lines = [('Clics de gens qui cherchaient un emploi','✓'),('Annonces affichées à Vancouver','✓'),('Clics le dimanche à 3 h du matin','✓'),
         ('Formulaires jamais suivis','✓'),('Mot-clé « gratuit » non exclu','✓'),('Campagne lancée en 2023, jamais retouchée','✓')]
rows = ''.join(f'<div style="display:flex;justify-content:space-between;font-size:27px;padding:9px 0"><span>{a}</span><span>{b}</span></div>' for a,b in lines)
out('ven-recu', f'''{star(80,90,70,O,10)}{star(960,1160,60,Y)}
<div class="abs" style="left:150px;right:150px;top:70px;background:#fff;color:{P};padding:46px 56px 56px;box-shadow:0 30px 60px rgba(0,0,0,.35);transform:rotate(-2deg)">
<div class="mono" style="text-align:center;font-size:34px;font-weight:700">REÇU DE FIN D'ANNÉE</div>
<div class="mono" style="text-align:center;font-size:22px;color:#6e6680;margin-top:6px">Votre compte Google Ads · 2026</div>
<div class="mono" style="border-top:3px dashed {P};margin:30px 0 18px"></div>
<div class="mono">{rows}</div>
<div class="mono" style="border-top:3px dashed {P};margin:18px 0"></div>
<div class="mono" style="display:flex;justify-content:space-between;font-size:38px;font-weight:700"><span>TOTAL</span><span style="color:#d9480f">TROP CHER</span></div>
<div class="mono" style="text-align:center;font-size:22px;color:#6e6680;margin-top:26px">* Reçu humoristique. Toute ressemblance<br>avec votre compte n'est peut-être pas une coïncidence.</div>
<div class="hand" style="position:absolute;right:-40px;top:-34px;transform:rotate(8deg);border:5px solid #e8790b;color:#e8790b;font-size:52px;padding:4px 24px;border-radius:14px;background:rgba(255,255,255,.9)">On peut arranger ça</div></div>
<div class="abs" style="left:90px;right:90px;top:1040px;font-size:46px;font-weight:700;line-height:1.15">Commencez 2027 avec un <span style="color:#f7a823">bilan gratuit</span> de votre compte.</div>
{foot('radigital.ca', CTA('Écrivez « BILAN » en DM'))}''')
print('ok')
