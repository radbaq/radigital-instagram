# Semaine du 28 décembre 2026 — formats « signature » Radigital
# Exécuter depuis le dossier outils :  python week4.py
import weasyprint, subprocess, os
from gen import star, buddy, squiggle, dots

P='#18012b'; O='#f7931e'; Y='#f2d54a'; C='#fff6e9'; L='#efe6f8'
R='#d9480f'; G='#16a34a'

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

# ───────── 1. Lundi : carrousel bulletin scolaire (6 slides) ─────────
paper = f'background:#fffdf7;color:{P};border-radius:10px;box-shadow:14px 18px 0 rgba(24,1,43,.18)'
matieres = ['Suivi des conversions','Mots-clés et recherches','Annonces et éléments','Page de destination']
rows = ''.join(f'''<div style="display:flex;align-items:center;border-top:2px solid rgba(24,1,43,.12);padding:18px 0">
<div style="flex:1;font-size:32px;font-weight:500">{m}</div>
<div class="hand" style="width:96px;height:72px;border:3px solid {P};border-radius:10px;text-align:center;font-size:56px;line-height:72px;color:{R}">?</div></div>''' for m in matieres)
out('lun-bulletin-1', f'''{star(900,60,90,P,10)}{star(70,1180,50,'#fff')}
<div class="abs" style="left:80px;right:80px;top:70px"><div class="anton" style="font-size:96px;line-height:1.14;color:{P}">VOTRE GOOGLE ADS<br>PASSE-T-IL<br><span style="color:#fff">SON ANNÉE ?</span></div></div>
<div class="abs" style="left:110px;right:110px;top:440px;{paper};padding:40px 50px;transform:rotate(-2deg)">
<div class="mono" style="font-size:22px;letter-spacing:3px;color:#5b4a6e">BULLETIN DE FIN D'ANNÉE · 2026</div>
<div style="font-size:30px;margin-top:14px"><b>Élève :</b> votre compte Google Ads</div>
<div style="font-size:26px;color:#5b4a6e;margin:6px 0 18px">Évaluateur : vous (oui, vous)</div>
{rows}
<div class="hand" style="font-size:40px;color:{R};margin-top:16px;transform:rotate(-2deg)">Commentaire : à compléter en glissant →</div></div>
{foot('radigital.ca',f'<span style="color:{P};font-weight:700">Glissez →</span>',dark=False)}''', bg=f'linear-gradient(160deg,{Y} 0%,#f5b33a 60%,{O} 100%)', fg=P)

crit = [
 ('Suivi des conversions',
  'Les appels, les formulaires et les rendez-vous sont mesurés dans Google Ads.',
  'Seuls les clics et les visites sont suivis.',
  '« On regarde le nombre de clics, ça suffit. »',
  'Sans mesure, impossible de savoir ce qui rapporte.'),
 ('Mots-clés et recherches',
  'Le rapport des termes de recherche est lu souvent et les mots-clés négatifs sont ajoutés.',
  'La liste de mots-clés n\'a pas été revue depuis le lancement.',
  'Requête large partout, aucune exclusion.',
  'Chaque recherche inutile est payée.'),
 ('Annonces et éléments',
  'Plusieurs titres testés, éléments remplis : appel, lieu, liens annexes.',
  'Une seule annonce générique par campagne.',
  'L\'annonce date d\'une autre décennie.',
  'Une annonce précise attire le bon client.'),
 ('Page de destination',
  'Une page par service, rapide sur cellulaire, bouton d\'appel bien visible.',
  'Tout le monde atterrit sur la page d\'accueil.',
  'Page lente et formulaire de douze champs.',
  'Le clic est payé. La page doit convertir.'),
]
for k,(m,a,c,e,com) in enumerate(crit):
    bg = C if k%2==0 else L
    line = lambda g,col,t: f'''<div style="display:flex;gap:28px;align-items:flex-start;padding:34px 0;border-top:2px solid rgba(24,1,43,.1)">
<div class="anton" style="width:84px;height:84px;flex:none;border-radius:16px;background:{col};color:#fff;font-size:58px;text-align:center;line-height:84px">{g}</div>
<div style="font-size:38px;line-height:1.36;padding-top:4px">{t}</div></div>'''
    out(f'lun-bulletin-{k+2}', f'''{star(910,80,70,O,10)}
<div class="abs mono" style="left:90px;top:100px;font-size:24px;letter-spacing:4px;color:#e8790b">MATIÈRE {k+1}/4</div>
<div class="abs" style="left:90px;right:90px;top:150px;font-size:64px;font-weight:700;line-height:1.08">{m}</div>
<div class="abs" style="left:90px;right:90px;top:310px">
{line('A',G,a)}{line('C','#e8a10b',c)}{line('E',R,e)}</div>
<div class="abs hand" style="left:90px;right:90px;top:1000px;font-size:54px;line-height:1.1;color:{R};transform:rotate(-1.5deg)">Commentaire : {com}</div>
{foot('radigital.ca',f'<span style="color:#e8790b;font-weight:600">{k+2}/6 →</span>',dark=False)}''', bg=bg, fg=P)

out('lun-bulletin-6', f'''{star(860,100,110,O,10)}{star(970,270,45,Y)}{buddy(700,780,300,O,P,'up')}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:72px"></div>
<div class="abs" style="left:90px;right:90px;top:280px"><div style="font-size:70px;font-weight:700;line-height:1.08">Trop de C et de E ?<br><span style="color:#f7a823">On remplit<br>le bulletin avec vous.</span></div>
<p style="font-size:32px;color:#e9def5;margin-top:36px;max-width:580px;line-height:1.5">Audit gratuit de votre compte Google Ads : ce qui fonctionne, ce qui coûte cher, quoi corriger en premier.</p></div>
{foot('radigital.ca', CTA('Écrivez « BULLETIN » en DM'))}''')

# ───────── 2. Mardi : post-its de résolutions 2027 ─────────
notes = [
 ('Mesurer les <u>appels</u>, pas juste les clics', Y, -4, 80, 290),
 ('Lire mes termes de recherche chaque semaine', '#fff6e9', 3, 560, 280),
 ('Arrêter de cibler tout le Québec quand je sers juste Laval', '#ffd8a8', 2, 80, 590),
 ('Préparer mes annonces de la relâche <b>avant</b> février', Y, -3, 560, 580),
 ('Une page par service, pas juste ma page d\'accueil', '#fff6e9', -2, 80, 890),
 ('Confier mon Google Ads à quelqu\'un qui s\'en occupe pour vrai', '#efe6f8', 4, 560, 880),
]
pits = ''.join(f'''<div class="abs" style="left:{x}px;top:{y}px;width:440px;height:262px;background:{c};transform:rotate({r}deg);box-shadow:10px 14px 0 rgba(24,1,43,.18);padding:44px 34px 20px">
<div class="abs" style="left:170px;top:-16px;width:100px;height:34px;background:rgba(255,255,255,.55);transform:rotate({-r}deg)"></div>
<div class="hand" style="font-size:50px;line-height:1.04;color:{P}">{t}</div></div>''' for t,c,r,x,y in notes)
check = f'<div class="abs hand" style="left:930px;top:1180px;font-size:90px;color:{G};transform:rotate(-8deg)">✓</div>'
out('mar-resolutions', f'''{dots(900,60,'rgba(24,1,43,.25)')}
<div class="abs" style="left:80px;right:200px;top:70px"><div class="anton" style="font-size:84px;line-height:1.04;color:{P}">MES RÉSOLUTIONS<br><span style="color:#fff">GOOGLE ADS 2027</span></div></div>
{pits}
{foot('<span style="color:'+P+'">radigital.ca</span>', CTAD('DM « RÉSOLUTION » : plan 2027 gratuit'), dark=False)}''', bg=f'linear-gradient(150deg,{O} 0%,#f5a12e 60%,#f5b33a 100%)', fg=P,
    css='.abs u{text-decoration-thickness:3px}')

# ───────── 3. Mercredi : ordonnance humoristique (santé) ─────────
rx = ['Campagne locale ciblée autour de la clinique',
      'Un groupe d\'annonces par service : « physio entorse », « examen de la vue »',
      'Prise de rendez-vous en ligne + bouton d\'appel',
      'Suivi des appels et des réservations']
rxl = ''.join(f'<div class="hand" style="font-size:44px;line-height:1.05;margin:12px 0;color:#2b2aa0">– {t}</div>' for t in rx)
out('mer-ordonnance', f'''{star(940,40,70,O,12)}
<div class="abs" style="left:80px;right:80px;top:56px"><div class="anton" style="font-size:72px;line-height:1.05">JANVIER : RELANCEZ L'AGENDA<br><span style="color:#f7a823">DE VOTRE CLINIQUE.</span></div>
<div style="font-size:28px;color:#e9def5;margin-top:10px">Bien des régimes d'assurance repartent en janvier.</div></div>
<div class="abs" style="left:100px;right:100px;top:330px;background:#fff;color:{P};border-radius:14px;padding:34px 46px;transform:rotate(1.5deg);box-shadow:16px 20px 0 rgba(0,0,0,.3)">
<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid {P};padding-bottom:14px">
<img src="logo_dark.png" style="height:48px"><div class="mono" style="font-size:19px;text-align:right;color:#5b4a6e">ORDONNANCE GOOGLE ADS<br>(non médicale)</div></div>
<div style="font-size:25px;margin-top:16px;line-height:1.55"><b>Patient :</b> votre clinique (dentaire, physio, chiro, optométrie…)<br><b>Symptôme :</b> <span class="hand" style="font-size:38px;color:#2b2aa0">plages libres en janvier</span></div>
<div style="display:flex;gap:22px;margin-top:12px"><div style="font-family:serif;font-size:96px;font-weight:700;line-height:1;color:{O}">℞</div><div style="flex:1">{rxl}</div></div>
<div style="font-size:24px;line-height:1.5;margin-top:10px;border-top:2px dashed rgba(24,1,43,.2);padding-top:14px">
<b>Posologie :</b> ajustements chaque semaine.<br>
<b>Mise en garde :</b> annonces conformes aux politiques santé de Google et aux règles de votre ordre professionnel.<br>
<b>Renouvelable :</b> oui, sans contrat.</div>
<div class="hand" style="text-align:right;font-size:40px;color:#2b2aa0;margin-top:4px">— Radigital</div></div>
{foot('radigital.ca', CTA('Écrivez « ORDONNANCE » en DM'))}''')

# ───────── 4. Jeudi : carrousel « ceci ou cela » forfaits (7 slides) ─────────
out('jeu-ceciou-1', f'''{star(860,80,110,O,12)}{star(980,260,44,Y)}{squiggle(90,1080,260,O)}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:72px"></div>
<div class="abs" style="left:90px;right:90px;top:300px">
<div class="anton" style="font-size:170px;line-height:1;color:#fff;opacity:.4;text-decoration:line-through;text-decoration-color:{R}">CECI</div>
<div class="anton" style="font-size:80px;line-height:1.1;color:#b8a8cc;margin:6px 0 6px 10px">OU</div>
<div class="anton" style="font-size:170px;line-height:1;color:#f7a823">CELA ?</div>
<div style="font-size:38px;font-weight:600;margin-top:44px;line-height:1.35">Gérer son Google Ads en 2027 :<br>4 choix à faire, 1 forfait à trouver.</div></div>
{foot('radigital.ca','<span style="color:#f7a823;font-weight:600">Glissez →</span>')}''')

duels = [
 ('Embaucher une personne à temps plein juste pour Google Ads','Une gestion experte dès <b>250 $/mois</b>','Moins cher qu\'un employé, sans vacances à planifier.'),
 ('Un contrat de 12 mois signé d\'avance','<b>Aucun contrat</b>, résiliable en tout temps','On garde votre confiance mois après mois.'),
 ('Un compte Google Ads au nom de l\'agence','Un compte <b>à votre nom</b>','Vos données et votre historique vous appartiennent.'),
 ('Lancer la campagne et l\'oublier','<b>Ajustements chaque semaine</b> + bilan mensuel avec appel','Un compte suivi de près, et des explications claires.'),
]
for k,(ceci,cela,note) in enumerate(duels):
    bgs = [C, L, C, L][k]
    out(f'jeu-ceciou-{k+2}', f'''
<div class="abs" style="left:0;right:0;top:0;height:560px;background:{bgs}"></div>
<div class="abs" style="left:0;right:0;top:560px;bottom:0;background:linear-gradient(150deg,{O},{Y})"></div>
<div class="abs mono" style="left:90px;top:90px;font-size:24px;letter-spacing:4px;color:#5b4a6e">CHOIX {k+1}/4 · CECI</div>
<div class="abs" style="left:90px;right:160px;top:150px;font-size:52px;font-weight:600;line-height:1.15;color:#8a7a9e;text-decoration:line-through;text-decoration-color:{R};text-decoration-thickness:4px">{ceci}</div>
<div class="abs anton" style="left:880px;top:300px;width:120px;height:120px;border-radius:60px;background:{R};color:#fff;font-size:76px;text-align:center;line-height:120px">✕</div>
<div class="abs anton" style="left:470px;top:510px;width:140px;height:100px;border-radius:50px;background:{P};color:#fff;font-size:52px;text-align:center;line-height:100px">OU</div>
<div class="abs mono" style="left:90px;top:660px;font-size:24px;letter-spacing:4px;color:{P}">CELA ✓</div>
<div class="abs" style="left:90px;right:90px;top:720px"><div style="font-size:66px;font-weight:700;line-height:1.1;color:{P}">{cela}</div>
<div style="font-size:36px;line-height:1.4;color:#3d2352;font-weight:500;margin-top:40px">{note}</div></div>
{foot('<span style="color:'+P+'">radigital.ca</span>',f'<span style="color:{P};font-weight:700">{k+2}/7 →</span>',dark=False)}''', bg=C, fg=P)

plans = [('Essentiel','250 $','Commerce local, clinique ou professionnel qui veut des appels et des formulaires. Jusqu\'à 2 campagnes, Search + Performance Max.'),
         ('Croissance','499 $','Plusieurs services à promouvoir. Jusqu\'à 5 campagnes, Display, remarketing, GA4.'),
         ('Performance','599 $','Boutique en ligne ou plusieurs points de service. Jusqu\'à 10 campagnes, Shopping, local, suivi des ventes.')]
pl = ''.join(f'''<div style="background:{'#fff' if i!=1 else P};color:{P if i!=1 else '#fff'};border-radius:26px;padding:26px 34px;margin-bottom:22px;{'border:3px solid '+O if i==1 else ''}">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:42px;font-weight:700">{n}</span><span style="font-size:42px;font-weight:800;color:{'#e8790b' if i!=1 else '#f7a823'}">{p}<span style="font-size:24px;font-weight:500">/mois</span></span></div>
<div style="font-size:27px;line-height:1.42;margin-top:6px;opacity:.9">{d}</div></div>''' for i,(n,p,d) in enumerate(plans))
out('jeu-ceciou-6', f'''{star(920,80,70,O,10)}
<div class="abs" style="left:90px;right:90px;top:90px"><div style="font-size:62px;font-weight:700;line-height:1.08">Quel forfait<br>pour <span style="color:#e8790b">votre entreprise ?</span></div></div>
<div class="abs" style="left:80px;right:80px;top:330px">{pl}</div>
<div class="abs" style="left:90px;right:90px;top:1110px;font-size:24px;color:#5b4a6e;line-height:1.5">Frais de démarrage uniques : 250 $. Budget publicitaire payé directement à Google.</div>
{foot('radigital.ca','<span style="color:#e8790b;font-weight:600">6/7 →</span>',dark=False)}''', bg=L, fg=P)

out('jeu-ceciou-7', f'''{star(860,100,110,O,10)}{star(970,270,45,Y)}{buddy(700,780,300,O,P,'up')}
<div class="abs" style="left:90px;top:90px"><img src="logo_light.png" style="height:72px"></div>
<div class="abs" style="left:90px;right:90px;top:290px"><div style="font-size:72px;font-weight:700;line-height:1.08">Pas certain<br>du forfait ?<br><span style="color:#f7a823">On choisit<br>avec vous.</span></div>
<p style="font-size:32px;color:#e9def5;margin-top:36px;max-width:560px;line-height:1.5">Appel découverte gratuit : vos objectifs, votre budget, le forfait qui a du sens.</p></div>
{foot('radigital.ca', CTA('Écrivez « FORFAIT » en DM'))}''')

# ───────── 5. Vendredi : une de journal du 1er janvier ─────────
qs = ['Mon objectif : des appels, des rendez-vous ou des ventes ?',
      'Quel budget mensuel puis-je soutenir toute l\'année ?',
      'Quels sont mes mois forts et mes mois tranquilles ?',
      'Est-ce que je mesure vraiment mes conversions ?']
ql = ''.join(f'<div style="font-size:25px;line-height:1.35;margin:0 0 14px"><b style="font-family:Anton;font-size:30px;color:{R}">{i+1}.</b> {q}</div>' for i,q in enumerate(qs))
out('ven-journal', f'''{star(1000,1160,36,Y)}
<div class="abs" style="left:70px;right:70px;top:60px;bottom:200px;background:#f6f1e6;color:#1d1626;padding:34px 44px;transform:rotate(-1deg);box-shadow:16px 20px 0 rgba(0,0,0,.3)">
<div style="display:flex;justify-content:space-between;font-size:18px;border-bottom:2px solid #1d1626;padding-bottom:8px" class="mono"><span>MONTRÉAL · VENDREDI 1<sup>er</sup> JANVIER 2027</span><span>ÉDITION SPÉCIALE · GRATUIT</span></div>
<div style="font-family:serif;font-weight:700;font-size:92px;text-align:center;letter-spacing:-1px;line-height:1.1;margin-top:6px">Le Quotidien des PME</div>
<div style="border-top:5px double #1d1626;border-bottom:2px solid #1d1626;height:10px;margin-top:4px"></div>
<div class="anton" style="font-size:104px;line-height:1.02;margin-top:20px;text-align:center">BONNE ANNÉE 2027 !</div>
<div style="font-family:serif;font-size:36px;font-style:italic;text-align:center;line-height:1.2;margin-top:10px">Planifier son Google Ads en janvier :<br>la résolution la plus payante de l'année ?</div>
<div style="display:flex;gap:34px;margin-top:26px;border-top:2px solid #1d1626;padding-top:20px">
<div style="flex:1.25"><div style="font-size:22px;font-weight:700;letter-spacing:2px;margin-bottom:12px">4 QUESTIONS POUR VOTRE PLAN 2027</div>{ql}</div>
<div style="flex:1;border-left:2px solid #1d1626;padding-left:28px">
<div style="background:{L};height:220px;position:relative;overflow:hidden;border:2px solid #1d1626">{buddy(85,30,190,O,P,'up')}</div>
<div style="font-size:18px;font-style:italic;margin-top:6px">La mascotte Radigital vous souhaite une bonne année.</div>
<div style="border:2px solid #1d1626;margin-top:16px;padding:12px 14px"><div style="font-size:18px;font-weight:700;letter-spacing:2px">PETITE ANNONCE</div>
<div style="font-size:21px;line-height:1.35;margin-top:4px">Agence Google Ads de Montréal cherche PME ambitieuses. Dès 250 $/mois, aucun contrat.</div></div></div></div></div>
{foot('radigital.ca · journal fictif', CTA('Appel gratuit : DM « PLAN »'))}''', bg=f'linear-gradient(170deg,{P} 0%,#3a0f5c 60%,#5b2380 100%)', fg='#fff')
print('ok')
