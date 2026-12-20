# Semaine du 21 décembre 2026 — formats « signature » Radigital
# Exécuter depuis le dossier outils :  python week3.py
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

# ───────── 1. Lundi : page de résultats de recherche (santé, urgences des fêtes) ─────────
def result(title, url, desc, faded=False):
    op = '.38' if faded else '1'
    return f'''<div style="opacity:{op};padding:24px 0;border-bottom:2px solid rgba(24,1,43,.07)">
<div style="font-size:22px;color:#5b4a6e">{url}</div>
<div style="font-size:33px;color:#3b2a9e;font-weight:500;margin-top:4px">{title}</div>
<div style="font-size:24px;color:#5b4a6e;margin-top:6px">{desc}</div></div>'''

ad = f'''<div style="border:4px solid {O};border-radius:26px;padding:26px 30px;background:#fffaf2;position:relative">
<div style="font-size:22px;font-weight:700;color:{P}">Commandité</div>
<div style="font-size:22px;color:#5b4a6e;margin-top:6px">votreclinique.ca</div>
<div style="font-size:36px;color:#3b2a9e;font-weight:600;margin-top:4px">Urgence dentaire · Ouvert pendant les fêtes</div>
<div style="font-size:25px;color:#3d2352;margin-top:8px">Rendez-vous le jour même. Réservez en ligne ou appelez-nous.</div>
<div style="display:flex;gap:14px;margin-top:18px"><span style="background:{P};color:#fff;font-size:23px;font-weight:600;padding:10px 22px;border-radius:30px">Appeler</span><span style="border:2px solid {P};color:{P};font-size:23px;font-weight:600;padding:8px 22px;border-radius:30px">Réserver</span></div>
<div class="hand" style="position:absolute;right:-26px;bottom:-30px;transform:rotate(-5deg);background:{Y};color:{P};font-size:44px;padding:2px 22px;border-radius:12px">Votre clinique ici</div></div>'''

out('lun-recherche', f'''{star(950,40,70,O,12)}{star(60,1150,46,O)}
<div class="abs" style="left:80px;right:80px;top:70px">
<div class="anton" style="font-size:84px;line-height:1.02;color:{P}">26 DÉCEMBRE, 8 H 12.<br><span style="color:#e8790b">UNE DENT CASSÉE.</span></div></div>
<div class="abs" style="left:70px;right:70px;top:270px;background:#fff;border-radius:34px;padding:30px 40px 10px;box-shadow:0 26px 60px rgba(24,1,43,.16)">
<div style="display:flex;align-items:center;gap:18px;border:2px solid rgba(24,1,43,.14);border-radius:50px;padding:18px 28px;font-size:30px;color:{P}"><span>🔍</span><span>dentiste urgence ouvert près de moi</span></div>
<div style="margin-top:28px;margin-bottom:20px">{ad}</div>
{result('Clinique dentaire · Horaire des fêtes','clinique-a.ca','Fermé du 24 décembre au 4 janvier.', True)}
</div>
<div class="abs" style="left:80px;right:80px;top:1050px;font-size:40px;font-weight:700;line-height:1.2;color:{P}">Votre clinique est ouverte pendant les fêtes ?<br><span style="color:#e8790b">Dites-le aux gens qui cherchent.</span></div>
{foot('radigital.ca · scène fictive', CTAD('Écrivez « SANTÉ » en DM'), dark=False)}''', bg=L, fg=P)

# ───────── 2. Mardi : carrousel calendrier des fêtes (6 slides) ─────────
def page(day, month, wd, rot=-3, w=520):
    return f'''<div style="width:{w}px;background:#fff;border-radius:26px;overflow:hidden;border:5px solid {P};transform:rotate({rot}deg);text-align:center">
<div style="background:#d9480f;color:#fff;font-size:40px;font-weight:700;letter-spacing:6px;padding:20px 0;position:relative">{month}</div>
<div class="anton" style="font-size:{int(w*0.52)}px;line-height:1.05;color:{P};padding-top:18px">{day}</div>
<div style="font-size:34px;font-weight:600;color:#8a7a9e;padding:0 0 30px;letter-spacing:3px">{wd}</div></div>'''

grad = f'linear-gradient(150deg,{O} 0%,#f5b33a 55%,{Y} 100%)'
out('mar-calendrier-1', f'''{star(860,80,110,'#fff',12)}{star(980,260,44,P)}{dots(840,1060,'rgba(24,1,43,.18)')}
<div class="abs" style="left:90px;top:80px"><span style="background:{P};border-radius:18px;padding:10px 16px;display:inline-block"><img src="logo_light.png" style="height:56px"></span></div>
<div class="abs" style="left:560px;top:250px">{page('24','DÉC.','JEUDI',6,380)}</div>
<div class="abs" style="left:90px;right:90px;top:760px"><div class="anton" style="font-size:112px;line-height:1.12;color:{P}">LE CALENDRIER<br>DES FÊTES DE VOTRE<br><span style="color:#fff">GOOGLE ADS</span></div>
<div style="font-size:34px;margin-top:26px;color:#3d2352;font-weight:500">4 dates, 4 réglages à faire avant 2027.</div></div>
{foot('radigital.ca',f'<span style="color:{P};font-weight:700">Glissez →</span>',dark=False)}''', bg=grad, fg=P)

cal = [
 ('22','DÉC.','MARDI','Réglez l\'horaire de vos annonces','Vous fermez le 25 ou le 1<sup>er</sup> ? Programmez la diffusion en conséquence. Inutile de payer des clics qui mènent à un téléphone qui ne répond pas.', C),
 ('24','DÉC.','JEUDI','Affichez vos heures des fêtes','Mettez à jour vos heures spéciales dans votre profil d\'entreprise Google. Vos annonces locales et vos clients voient la même information.', L),
 ('26','DÉC.','SAMEDI','Boxing Day : annoncez votre offre','Commerce ? Ajoutez un élément de promotion à vos annonces (rabais, dates) et retirez-le dès que l\'offre se termine.', C),
 ('31','DÉC.','JEUDI','Préparez les annonces de janvier','Résolutions, nouveaux régimes d\'assurance, retour au bureau : écrivez vos annonces maintenant pour qu\'elles soient prêtes au retour.', L),
]
for k,(d,m,wd,t,desc,bg) in enumerate(cal):
    out(f'mar-calendrier-{k+2}', f'''{star(900,90,70,O,10)}{squiggle(600,560,220,O)}
<div class="abs" style="left:90px;top:110px">{page(d,m,wd,-4 if k%2==0 else 4,420)}</div>
<div class="abs" style="left:590px;top:170px;font-size:26px;font-weight:600;letter-spacing:4px;color:#e8790b">RÉGLAGE {k+1}/4</div>
<div class="abs" style="left:90px;right:90px;top:720px"><div style="font-size:66px;font-weight:700;line-height:1.08;color:{P}">{t}</div>
<p style="font-size:36px;line-height:1.5;color:#5b4a6e;margin-top:30px">{desc}</p></div>
{foot('radigital.ca',f'<span style="color:#e8790b;font-weight:600">{k+2}/6 →</span>',dark=False)}''', bg=bg, fg=P)

out('mar-calendrier-6', f'''{star(860,100,110,O,10)}{star(970,270,45,Y)}{buddy(700,760,300,O,P,'up')}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:72px"></div>
<div class="abs" style="left:90px;right:90px;top:290px"><div style="font-size:72px;font-weight:700;line-height:1.08">Vous fêtez.<br><span style="color:#f7a823">On règle<br>le calendrier.</span></div>
<p style="font-size:32px;color:#e9def5;margin-top:36px;max-width:560px;line-height:1.5">Gestion Google Ads dès 250 $/mois, aucun contrat. Ajustements chaque semaine, même pendant les fêtes.</p></div>
{foot('radigital.ca', CTA('Écrivez « CALENDRIER » en DM'))}''')

# ───────── 3. Mercredi : menu de restaurant (forfaits) ─────────
def item(name, price, desc):
    return f'''<div style="margin:16px 0 0"><div style="display:flex;align-items:baseline;gap:14px;font-size:38px;font-weight:700">
<span>{name}</span><span style="flex:1"></span><span style="color:#d9480f">{price}</span></div>
<div style="font-size:24px;color:#5b4a6e;font-style:italic;margin-top:2px">{desc}</div></div>'''
sec = lambda t: f'<div class="anton" style="text-align:center;font-size:40px;letter-spacing:6px;color:#e8790b;margin-top:24px">— {t} —</div>'
out('mer-menu', f'''{star(60,60,70,O,10)}{star(980,110,50,Y)}
<div class="abs" style="left:110px;right:110px;top:56px;bottom:215px;background:{C};color:{P};border-radius:12px;padding:36px 60px;border:3px double rgba(24,1,43,.25)">
<div style="text-align:center"><img src="logo_dark.png" style="height:52px"></div>
<div class="hand" style="text-align:center;font-size:62px;line-height:1;margin-top:10px">Table d'hôte Google Ads</div>
{sec('ENTRÉE')}
{item('Démarrage', '250 $', 'Configuration du compte et du suivi · paiement unique')}
{sec('PLATS · PAR MOIS')}
{item('Essentiel', '250 $', '2 campagnes · Search + Performance Max · ajustements chaque semaine')}
{item('Croissance', '499 $', '5 campagnes · Display, remarketing, GA4')}
{item('Performance', '599 $', '10 campagnes · Shopping, local, suivi des ventes')}
{sec('DESSERT OFFERT')}
<div style="text-align:center;font-size:28px;font-weight:600;margin-top:14px;line-height:1.5">Aucun contrat · Compte à votre nom<br>Bilan mensuel avec appel</div>
<div style="text-align:center;font-size:20px;color:#6e6680;margin-top:16px">Budget publicitaire payé directement à Google.</div></div>
<div class="abs" style="left:90px;right:90px;top:1160px;font-size:30px;font-weight:600;color:#fff">L'Essentiel : environ <span style="color:#f7a823">un souper au resto par semaine.</span></div>
{foot('radigital.ca', CTA('Écrivez « MENU » en DM'))}''')

# ───────── 4. Jeudi : carrousel vrai ou faux santé (6 slides) ─────────
out('jeu-vraifaux-1', f'''{star(860,90,110,O,10)}{star(980,260,44,Y)}{dots(80,1040,'rgba(255,255,255,.1)')}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:72px"></div>
<div class="abs" style="left:90px;right:90px;top:290px">
<div style="display:flex;gap:24px"><span class="anton" style="background:#16a34a;color:#fff;font-size:80px;padding:6px 34px;border-radius:20px;transform:rotate(-4deg)">VRAI</span>
<span class="anton" style="font-size:80px;color:#fff;padding:6px 0">OU</span>
<span class="anton" style="background:#d9480f;color:#fff;font-size:80px;padding:6px 34px;border-radius:20px;transform:rotate(4deg)">FAUX</span></div>
<div style="font-size:76px;font-weight:700;line-height:1.08;margin-top:60px">Google Ads pour<br>les <span style="color:#f7a823">cliniques de santé</span></div>
<div style="font-size:34px;margin-top:30px;color:#e9def5">Dentistes, physios, chiros, optométristes :<br>testez-vous avant de glisser.</div></div>
{foot('radigital.ca','<span style="color:#f7a823;font-weight:600">Glissez →</span>')}''')

qs = [
 ('« Une clinique peut annoncer ce qu\'elle veut sur Google. »', False,
  'Google a des politiques précises pour la santé, et les ordres professionnels du Québec encadrent la publicité de leurs membres (promesses de résultats, témoignages, etc.). On écrit des annonces qui respectent les deux.'),
 ('« Cibler le mot-clé “clinique”, c\'est suffisant. »', False,
  'Les patients cherchent un besoin : « physio entorse cheville », « orthodontiste adulte », « examen de la vue enfant ». Un groupe d\'annonces par service, c\'est plus pertinent et plus facile à mesurer.'),
 ('« Quelqu\'un qui cherche “près de moi” est souvent prêt à réserver. »', True,
  'C\'est une recherche locale à forte intention. D\'où l\'importance d\'un ciblage géographique serré, d\'un bouton d\'appel et d\'une prise de rendez-vous en ligne simple.'),
 ('« Un clic sur votre annonce = un nouveau patient. »', False,
  'Un clic n\'est qu\'une visite. Ce qui compte : les appels et les rendez-vous réservés. Sans suivi des conversions, impossible de savoir quels mots-clés rapportent vraiment.'),
]
for k,(q,v,exp) in enumerate(qs):
    bg, fg, sub = (Y, P, '#3d2352') if k%2==0 else (C, P, '#5b4a6e')
    col = '#16a34a' if v else '#d9480f'
    out(f'jeu-vraifaux-{k+2}', f'''{star(900,90,70,O if k%2 else P,10)}<div class="abs anton" style="right:60px;top:420px;font-size:420px;line-height:1;color:rgba(24,1,43,.07)">?</div>
<div class="abs" style="left:90px;top:100px;font-size:26px;font-weight:600;letter-spacing:4px;color:{sub}">AFFIRMATION {k+1}/4</div>
<div class="abs" style="left:90px;right:90px;top:170px;font-size:58px;font-weight:700;line-height:1.12">{q}</div>
<div class="abs" style="left:90px;top:560px"><span class="anton" style="display:inline-block;background:{col};color:#fff;font-size:110px;padding:4px 44px;border-radius:24px;transform:rotate(-4deg)">{'VRAI' if v else 'FAUX'}</span></div>
<p class="abs" style="left:90px;right:90px;top:800px;font-size:36px;line-height:1.5;color:{sub}">{exp}</p>
{foot('radigital.ca',f'<span style="color:{P};font-weight:600">{k+2}/6 →</span>',dark=False)}''', bg=bg, fg=fg)

out('jeu-vraifaux-6', f'''{star(860,100,110,O,10)}{star(970,270,45,Y)}{buddy(720,800,280,O,P,'up')}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:72px"></div>
<div class="abs" style="left:90px;right:90px;top:280px"><div style="font-size:68px;font-weight:700;line-height:1.08">Votre clinique mérite<br>un spécialiste<br><span style="color:#f7a823">de la santé.</span></div>
<div style="margin-top:44px;font-size:31px;line-height:1.9;color:#e9def5;max-width:600px">✦ Mots-clés par spécialité<br>✦ Annonces conformes aux règles<br>✦ Suivi des appels et rendez-vous<br>✦ Aucun contrat, dès 250 $/mois</div></div>
{foot('radigital.ca', CTA('Écrivez « PATIENTS » en DM'))}''')

# ───────── 5. Vendredi : prévisions météo 2027 ─────────
fc = [('☀️','JANV.','Ensoleillé','si vos annonces sont prêtes au retour'),
      ('🌤️','FÉVR.','Doux','Saint-Valentin, relâche : planifiez tôt'),
      ('🌨️','MARS','Rafales','pneus, impôts, rénos : la demande bouge'),
      ('⛈️','2027','Alerte verglas','campagne jamais retouchée : ça glisse')]
rows = ''.join(f'''<div style="display:flex;align-items:center;gap:26px;padding:18px 0;border-top:2px solid rgba(255,255,255,.18)">
<div style="font-size:54px;width:74px;text-align:center">{e}</div>
<div style="width:150px;font-size:28px;font-weight:700;letter-spacing:2px">{m}</div>
<div style="flex:1"><div style="font-size:32px;font-weight:700;color:{Y}">{t}</div><div style="font-size:25px;color:#f3eafb">{d}</div></div></div>''' for e,m,t,d in fc)
out('ven-meteo', f'''{star(860,70,70,Y,10)}{star(980,220,36,'#fff')}
<div class="abs" style="left:80px;right:80px;top:70px">
<div style="font-size:28px;color:#f3eafb;font-weight:500">📍 Montréal · Votre compte Google Ads</div>
<div style="display:flex;align-items:flex-end;gap:26px;margin-top:6px"><div style="font-size:200px;font-weight:300;line-height:1;letter-spacing:-6px">2027</div>
<div style="font-size:34px;font-weight:600;padding-bottom:28px;color:{Y}">Prévisions<br>de l'année</div></div></div>
<div class="abs" style="left:70px;right:70px;top:390px;background:rgba(24,1,43,.38);border-radius:36px;padding:16px 40px">{rows}</div>
<div class="abs" style="left:80px;right:80px;top:1050px;font-size:40px;font-weight:700;line-height:1.18">Les prévisions changent.<br><span style="color:{Y}">Un bon gestionnaire s'ajuste aussi.</span></div>
<div class="abs hand" style="right:80px;top:300px;font-size:44px;color:{Y};transform:rotate(-4deg)">Joyeux Noël ! 🎄</div>
{foot('radigital.ca', CTA('Appel gratuit : DM « 2027 »'))}''', bg=f'linear-gradient(170deg,{P} 0%,#4a1a6b 45%,#c2561a 85%,{O} 100%)', fg='#fff')
print('ok')
