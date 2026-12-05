from gen import *
O='#f7931e'; Y='#f2d54a'; P='#18012b'; L='#d9c6ef'

# ========== POST 1: carrousel 5 erreurs (7 slides) ==========
t = THEMES['dark']
render('p1-1', 'dark', f'''{star(820,150,120,O,10)}{star(930,330,60,Y)}{star(120,1010,50,Y,20)}{buddy(700,760,300,O,P,'down')}
<div class="wrap">{t['logo']}<div style="margin-top:110px"><span class="pill">Google Ads</span></div>
<h1 style="font-size:104px;margin-top:36px">5 erreurs<br>qui <em>brûlent</em><br>votre budget</h1>
<p class="sub" style="font-size:34px;margin-top:34px;max-width:560px">La plupart des comptes qu'on audite en font au moins 3.</p></div>''',
 '<span>radigital.ca</span><span class="swipe">Glissez →</span>')

errs = [
 ('Aucun suivi des conversions', "Sans suivi, Google optimise pour des clics, pas pour des clients. Vous payez sans savoir ce qui rapporte.", "Installer Google Tag Manager et suivre les appels, formulaires et ventes."),
 ('Pas de mots-clés négatifs', "Votre annonce s'affiche pour « gratuit », « emploi » ou « formation ». Chaque clic inutile est payé.", "Nettoyer les termes de recherche chaque semaine."),
 ('Un ciblage trop large', "Vos annonces sortent dans des villes que vous ne desservez pas, ou à des heures où personne ne répond.", "Cibler votre vraie zone de service et vos heures d'ouverture."),
 ('Une seule annonce pour tout', "Un message générique convainc moins. Chaque service mérite son groupe d'annonces et son texte.", "Une campagne structurée par service, avec des annonces sur mesure."),
 ('« On lance et on oublie »', "Google Ads change chaque jour : concurrence, enchères, recherches. Un compte laissé seul se dégrade.", "Des optimisations chaque semaine, plusieurs fois pour nos forfaits avancés."),
]
themes = ['cream','lilac','cream','lilac','cream']
for i,(tt,pb,fx) in enumerate(errs):
    th = THEMES[themes[i]]
    deco = [star(860,120,90,O,15)+dots(860,1040,'rgba(24,1,43,.15)'),
            squiggle(640,300,260,O)+star(900,1010,70,O),
            star(860,120,90,Y,5)+star(960,250,45,O)+dots(80,1060,'rgba(24,1,43,.15)'),
            squiggle(640,300,260,O)+star(150,1050,60,O,30),
            star(860,120,90,O,15)+buddy(850,1030,140,O,P,'up')][i]
    render(f'p1-{i+2}', themes[i], f'''{deco}<div class="wrap">{th['logo']}
<div class="num" style="margin-top:70px">0{i+1}</div>
<h1 style="font-size:66px;margin-top:20px;max-width:880px">{tt}</h1>
<div class="card" style="margin-top:44px;padding:34px 38px;max-width:900px"><p style="font-size:24px;font-weight:600;letter-spacing:3px;color:#b0476a">LE PROBLÈME</p><p class="sub" style="font-size:31px;margin-top:10px">{pb}</p></div>
<div class="card" style="margin-top:22px;padding:34px 38px;max-width:900px;border-color:{O}"><p style="font-size:24px;font-weight:600;letter-spacing:3px;color:{O}">CE QU'ON FAIT</p><p style="font-size:31px;margin-top:10px;line-height:1.45;font-weight:500">{fx}</p></div>
</div>''', f'<span>radigital.ca</span><span class="swipe">{i+2}/7 →</span>')

t = THEMES['orange']
render('p1-7','orange', f'''{star(840,140,130,'#ffffff',10)}{star(960,330,55,P)}{buddy(690,820,290,P,'#f7a823','up')}
<div class="wrap">{t['logo']}<h1 style="font-size:84px;margin-top:100px">On s'occupe<br>de tout ça<br><em style="color:#fff">pour vous.</em></h1>
<div style="margin-top:46px;max-width:600px"><span class="badge">✓ Aucun contrat</span><span class="badge">✓ Dès 250 $/mois</span><span class="badge">✓ Compte à votre nom</span><span class="badge">✓ Bilan mensuel</span></div></div>''',
 '<span>radigital.ca</span><span class="ctad">Écrivez « AUDIT » en DM</span>')

# ========== POST 2: single, cream — vos clients vous cherchent ==========
t = THEMES['cream']
render('p2-1','cream', f'''{star(860,130,100,O,10)}{star(960,290,45,Y)}{dots(80,1030,'rgba(24,1,43,.13)')}{buddy(760,880,220,O,P,'up')}
<div class="wrap">{t['logo']}<div style="margin-top:90px"><span class="pill">Pourquoi Google Ads</span></div>
<h1 style="font-size:86px;margin-top:34px">Vos clients vous<br><em>cherchent déjà.</em></h1>
<div class="card" style="margin-top:56px;padding:26px 34px;display:flex;align-items:center;gap:22px;border-radius:60px;max-width:860px;box-shadow:0 14px 40px rgba(24,1,43,.10)">
<svg width="44" height="44" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7" stroke="{P}" stroke-width="2.4" fill="none"/><path d="M15 15 L21 21" stroke="{P}" stroke-width="2.4" stroke-linecap="round"/></svg>
<span style="font-size:36px;font-weight:500">plombier urgence montréal</span><span style="width:3px;height:40px;background:{O}"></span></div>
<p class="sub" style="font-size:33px;margin-top:46px;max-width:620px">Sur Google, la personne a déjà un besoin. La seule question : est-ce qu'elle tombe sur vous ou sur votre concurrent ?</p></div>''',
 '<span>radigital.ca</span><span class="cta">Soyez en haut → DM</span>')

# ========== POST 3: carrousel ROI (5 slides) ==========
t = THEMES['orange']
render('p3-1','orange', f'''{star(830,140,140,'#fff',8)}{star(950,350,60,P)}{squiggle(90,1000,300,P)}
<svg style="position:absolute;left:640px;top:760px" width="340" height="300" viewBox="0 0 340 300"><rect x="10" y="190" width="60" height="100" rx="12" fill="{P}" opacity=".35"/><rect x="95" y="140" width="60" height="150" rx="12" fill="{P}" opacity=".55"/><rect x="180" y="80" width="60" height="210" rx="12" fill="{P}" opacity=".8"/><rect x="265" y="20" width="60" height="270" rx="12" fill="{P}"/></svg>
<div class="wrap">{t['logo']}<div style="margin-top:100px"><span class="pill">Rentabilité</span></div>
<h1 style="font-size:100px;margin-top:34px">Le ROI de<br>Google Ads,<br><em>expliqué simplement</em></h1></div>''',
 '<span>radigital.ca</span><span style="font-weight:600">Glissez →</span>')

t = THEMES['dark']
render('p3-2','dark', f'''{star(860,130,90,O,10)}{dots(860,1050,'rgba(255,255,255,.12)')}
<div class="wrap">{t['logo']}<h1 style="font-size:64px;margin-top:90px">Le ROI, c'est ce que<br>chaque dollar <em>vous rapporte.</em></h1>
<div class="card" style="margin-top:56px;padding:56px 40px;text-align:center">
<div style="font-size:38px;font-weight:600">ROI =</div>
<div style="display:inline-block;margin-top:20px;font-size:40px"><div style="padding:0 20px 16px;border-bottom:4px solid {O}">Revenus générés − Coût total</div><div style="padding-top:16px">Coût total</div></div></div>
<p class="sub" style="font-size:31px;margin-top:40px">Le coût total inclut le budget publicitaire <b style="color:#fff;font-weight:600">et</b> la gestion. C'est le seul chiffre qui compte vraiment.</p></div>''',
 '<span>radigital.ca</span><span class="swipe">2/5 →</span>')

t = THEMES['lilac']
render('p3-3','lilac', f'''{star(860,130,90,O,10)}{buddy(770,880,200,O,P,'down')}
<div class="wrap">{t['logo']}<h1 style="font-size:66px;margin-top:90px">Plus de clics ≠<br><em>plus de profit</em></h1>
<div style="display:flex;gap:22px;margin-top:56px">
<div class="card" style="flex:1;padding:34px 30px"><p style="font-size:24px;font-weight:600;letter-spacing:3px;color:#b0476a">CE QU'ON VOIT SOUVENT</p><p style="font-size:30px;margin-top:14px;line-height:1.5">Beaucoup de clics<br>Un coût par clic bas<br>Peu d'appels</p></div>
<div class="card" style="flex:1;padding:34px 30px;border-color:{O}"><p style="font-size:24px;font-weight:600;letter-spacing:3px;color:{O}">CE QU'ON VISE</p><p style="font-size:30px;margin-top:14px;line-height:1.5">Des clics qualifiés<br>Des demandes réelles<br>Des ventes mesurées</p></div></div>
<p class="sub" style="font-size:31px;margin-top:44px;max-width:640px">Un clic ne paie pas vos factures. Un client, oui.</p></div>''',
 '<span>radigital.ca</span><span class="swipe">3/5 →</span>')

t = THEMES['cream']
levers = [('Suivi des conversions','On sait exactement ce qui rapporte.'),('Mots-clés négatifs','On coupe les clics inutiles.'),('Enchères intelligentes','Google mise sur les bons prospects.'),('Annonces sur mesure','Le bon message pour chaque service.')]
items = ''.join(f'<div style="display:flex;gap:26px;align-items:center;margin-bottom:26px"><div style="flex:0 0 70px;height:70px;border-radius:20px;background:linear-gradient(135deg,{O},{Y});display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:700;color:{P}">{k+1}</div><div><div style="font-size:35px;font-weight:600">{a}</div><div class="sub" style="font-size:27px">{b}</div></div></div>' for k,(a,b) in enumerate(levers))
render('p3-4','cream', f'''{star(860,130,90,O,10)}{star(960,270,40,Y)}
<div class="wrap">{t['logo']}<h1 style="font-size:64px;margin-top:90px">Nos 4 leviers pour<br><em>améliorer votre ROI</em></h1>
<div style="margin-top:56px">{items}</div></div>''',
 '<span>radigital.ca</span><span class="swipe">4/5 →</span>')

t = THEMES['dark']
render('p3-5','dark', f'''{star(820,140,130,O,10)}{star(950,330,55,Y)}{buddy(700,800,280,O,P,'up')}
<div class="wrap">{t['logo']}<h1 style="font-size:80px;margin-top:110px">Votre compte est-il<br><em>vraiment rentable ?</em></h1>
<p class="sub" style="font-size:33px;margin-top:36px;max-width:560px">On analyse votre compte Google Ads et on vous dit honnêtement ce qui fonctionne, et ce qui ne fonctionne pas.</p></div>''',
 '<span>radigital.ca</span><span class="cta">Écrivez « ROI » en DM</span>')

# ========== POST 4: forfaits single (dark w/ orange) ==========
t = THEMES['dark']
plans = [('Essentiel','250','Jusqu\'à 2 campagnes','Search + Performance Max','Suivi des conversions',False),
         ('Croissance','499','Jusqu\'à 5 campagnes','Display + remarketing','Optimisé plusieurs fois/sem.',True),
         ('Performance','599','Jusqu\'à 10 campagnes','Shopping + local','Suivi de la rentabilité',False)]
cards=''.join(f'''<div class="card" style="flex:1;padding:30px 24px;{'border-color:'+O+';background:rgba(247,147,30,.12)' if hl else ''}">{'<div style="font-size:18px;font-weight:700;letter-spacing:2px;color:'+P+';background:linear-gradient(90deg,'+O+','+Y+');display:inline-block;padding:5px 12px;border-radius:20px;margin-bottom:10px">POPULAIRE</div>' if hl else '<div style="height:39px"></div>'}
<div style="font-size:30px;font-weight:600">{n}</div><div style="font-size:56px;font-weight:700;margin-top:4px">{p} $<span style="font-size:20px;color:#b8a8cc;font-weight:400">/mois</span></div>
<div style="font-size:22px;color:#d9cfe6;line-height:1.7;margin-top:14px">{a}<br>{b}<br>{c}</div></div>''' for n,p,a,b,c,hl in plans)
render('p4-1','dark', f'''{star(860,120,100,O,10)}{star(975,270,45,Y)}{dots(80,1080,'rgba(255,255,255,.10)')}
<div class="wrap">{t['logo']}<div style="margin-top:80px"><span class="pill">Nos forfaits</span></div>
<h1 style="font-size:70px;margin-top:30px">Une gestion experte,<br><em>sans engagement.</em></h1>
<div style="display:flex;gap:20px;margin-top:50px">{cards}</div>
<div style="margin-top:36px"><span class="badge" style="color:{Y};border-color:rgba(242,213,74,.5)">✓ Aucun contrat</span><span class="badge" style="color:{Y};border-color:rgba(242,213,74,.5)">✓ Compte à votre nom</span><span class="badge" style="color:{Y};border-color:rgba(242,213,74,.5)">✓ Bilan mensuel</span></div></div>''',
 '<span>radigital.ca</span><span class="cta">Réservez votre appel → DM</span>')

# ========== POST 5: single lilac — pas de mesure ==========
t = THEMES['lilac']
render('p5-1','lilac', f'''{star(860,130,100,O,10)}{star(965,290,45,O)}{squiggle(90,1040,260,O)}
<div class="wrap">{t['logo']}<div style="margin-top:90px"><span class="pill">Conseil d'expert</span></div>
<h1 style="font-size:96px;margin-top:34px">Pas de mesure ?<br><em>Pas de profit.</em></h1>
<p class="sub" style="font-size:33px;margin-top:30px;max-width:860px">Le suivi des conversions est la première chose qu'on vérifie dans chaque compte.</p>
<div style="display:flex;gap:22px;margin-top:50px">
<div class="card" style="flex:1;padding:32px 30px"><div style="font-size:44px">😬</div><p style="font-size:30px;font-weight:600;margin-top:8px">Sans suivi</p><p class="sub" style="font-size:25px;margin-top:8px">Google optimise pour des clics. Impossible de savoir quelle annonce rapporte.</p></div>
<div class="card" style="flex:1;padding:32px 30px;border-color:{O}"><div style="font-size:44px">🎯</div><p style="font-size:30px;font-weight:600;margin-top:8px">Avec suivi</p><p class="sub" style="font-size:25px;margin-top:8px">Chaque appel et formulaire est mesuré. Chaque dollar est justifié.</p></div></div></div>''',
 '<span>radigital.ca</span><span class="ctad">Vérifions votre compte → DM</span>')
print('done')
