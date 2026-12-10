# Radigital Marketing — Instagram (@radigital_agence)

Ce dépôt sert à héberger publiquement les visuels Instagram de Radigital Marketing (radigital.ca),
agence montréalaise spécialisée en Google Ads pour les PME du Québec. Fondateur : Radwane Baqqali.
Les images sont publiées via Buffer à partir de leurs liens raw.githubusercontent.com.

## Cadence et publication
- 5 publications par semaine, du lundi au vendredi, à 12 h (America/Toronto).
- Au moins 2 carrousels par semaine (5 à 7 slides), le reste en images simples.
- Format : 1080 x 1350 px, PNG.
- Dossier par semaine : `AAAA-MM-JJ/` (date du lundi), fichiers en minuscules sans accents.
- Buffer : organisation « My organization » (id 6b136f5c59200caf1cf9a43b),
  canal Instagram radigital_agence (id 6b136fda8541f09ecb4e4f4f), compte business.
  `create_post` avec schedulingType automatic, mode customScheduled, metadata instagram type post, shouldShareToFeed true, altText sur chaque image.
- Plan Buffer gratuit : 10 publications programmées maximum à la fois.
- Lien public d'une image : https://raw.githubusercontent.com/radbaq/radigital-instagram/main/<dossier>/<fichier>.png
  (vérifier avec curl -I que le lien répond 200 avant de programmer).

## Identité visuelle
- Couleurs : violet foncé #18012B, orange #F7931E, jaune #F2D54A (dégradé orange vers jaune), crème #FFF6E9, lilas #EFE6F8.
- Police : Poppins. Logo : `outils/logo_light.png` (fonds foncés) et `outils/logo_dark.png` (fonds clairs).
- Varier les thèmes d'une publication à l'autre : dark, cream, lilac, orange (voir `outils/gen.py`).
- Éléments décoratifs : petit personnage orange (buddy), étoiles, vagues, points, graphiques.
- `outils/gen.py` contient des éléments réutilisables (star, buddy, squiggle, dots) ; `outils/week1.py` est l'ancien style (à limiter) et `outils/week2.py` montre la direction signature.
  Rendu : weasyprint (pip install weasyprint --break-system-packages) puis pdftoppm -r 96.
  Toujours vérifier visuellement chaque image (texte coupé, chevauchements) avant de publier.

## Contenu
- Objectif : générer des leads Google Ads et positionner Radigital comme expert.
- Mélange : best practices Google Ads, éducation (ROI, suivi des conversions, mots-clés, enchères, PMax, local, etc.),
  promotion des services et forfaits, mythes vs réalité, avant/après, checklists.
- Ton : professionnel, confiant, expert, en français québécois correct. Pas de familiarités.
- Chaque publication a un appel à l'action (DM avec mot-clé, appel gratuit, audit gratuit).
- Légendes riches en mots-clés (Google Ads, Montréal, PME, Québec), 3 à 5 hashtags maximum.
- NE JAMAIS inventer de résultats clients, de témoignages ou de statistiques chiffrées présentées comme réelles.
  Le fondateur ne veut pas de chiffres qui donnent de faux espoirs : parler de ROI et de méthode plutôt que de promesses.
- Ne pas répéter un sujet déjà traité : consulter et mettre à jour `historique.md`.

## Directives du fondateur (décembre 2026)
- PRIORITÉ ABSOLUE : générer des clients. Chaque semaine doit contenir au moins 2 publications orientées conversion
  (offre, forfaits, audit gratuit, appel découverte) et chaque publication se termine par un CTA clair.
- Niches santé : parler régulièrement (environ 1 à 2 publications par semaine) des professionnels de la santé
  comme clientèle cible : dentistes, physiothérapeutes, chiropraticiens, ostéopathes, optométristes, cliniques
  médicales privées, massothérapeutes, etc. Angles : pourquoi Google Ads fonctionne bien pour une clinique
  (recherches locales à forte intention, « dentiste près de moi »), mots-clés par spécialité, prise de rendez-vous
  en ligne, campagnes locales, saisonnalité, erreurs fréquentes des cliniques. Présenter Radigital comme spécialiste
  de ces domaines. Rester honnête : ne pas promettre de résultats chiffrés, ne pas dire que c'est « facile ».
  Mentionner au besoin que la publicité santé a des règles (politiques Google sur la santé, règles des ordres
  professionnels du Québec) et que Radigital les connaît : c'est un argument d'expertise.
- Parler des tarifs souvent : forfaits dès 250 $/mois, frais de démarrage 250 $, aucun contrat, comparaisons
  (« moins cher qu'un employé », « le prix d'un souper au resto par semaine »), quel forfait pour qui.
- Carte blanche créative : être original, drôle quand ça s'y prête, surprenant. Exemples de formats :
  mèmes originaux (pas d'images ou personnages protégés par droit d'auteur), faux textos ou conversations,
  « POV », quiz, « ceci ou cela », vrai ou faux, checklist à sauvegarder, glossaire Google Ads, « ce que le client
  pense vs la réalité », faux reçu humoristique clairement fictif, calendrier, bingo des erreurs, etc.
  Varier les couleurs et les mises en page en restant dans la palette Radigital (violet, orange, jaune, crème,
  lilas, blanc ; combinaisons et dégradés autorisés). L'humour ne doit jamais rabaisser un client ou un concurrent nommé.

## Direction créative « signature Radigital » (décembre 2026, prioritaire)
Le fondateur veut être DIFFÉRENT des autres agences (des concurrents publient des visuels qui se ressemblent tous).
Le gabarit de `outils/week1.py` (logo en haut, pastille, gros titre, cartes) est maintenant le style À ÉVITER par défaut :
au plus 1 publication par semaine peut lui ressembler. Prendre des risques créatifs.
- Chaque semaine : au moins 3 formats différents les uns des autres, et au moins 1 format jamais utilisé
  (vérifier `historique.md`, qui note le format de chaque publication).
- Formats « objet réel » qui arrêtent le défilement : écran verrouillé avec notifications, conversation texto,
  reçu de caisse, lettre manuscrite, post-it, billet, une de journal, fiche de bulletin, page de résultats Google,
  fenêtre d'erreur rétro, ticket de stationnement, menu de restaurant, prévisions météo, affiche de film,
  carte de bingo, test de vue (optométriste), ordonnance humoristique, etc. Exemples dans `outils/week2.py`.
- Analogies locales et québécoises : hiver, déneigement, nids-de-poule, cônes orange (couleur de la marque !),
  1er juillet, cabane à sucre, Canadiens, STM, poutine, expressions d'ici. Ton drôle mais professionnel.
- Typographie : Poppins (base), Anton (titres-chocs), Caveat (manuscrit), Space Mono (reçus, tickets).
  Polices dans `outils/fonts/` : `mkdir -p ~/.fonts && cp outils/fonts/*.ttf ~/.fonts/ && fc-cache -f`.
- Palette : violet, orange, jaune, crème, lilas, blanc ; oser les aplats orange plein, le jaune dominant,
  les dégradés, les fonds texturés (neige, papier ligné), les objets inclinés et les ombres.
- Personnages : la mascotte orange (buddy) peut revenir, mais ne jamais présenter une personne fictive
  comme un vrai client. Les mises en scène humoristiques doivent être clairement fictives.

## Calendrier saisonnier (adapter les sujets à la semaine)
- Déc. : temps des fêtes, assurances dentaires/santé à utiliser avant le 31, bilan de l'année, Boxing Day.
- Janv. : résolutions, renouvellement des régimes d'assurance, planification annuelle, froid extrême.
- Févr. : Saint-Valentin, relâche (fin févr./début mars). Mars-avr. : cabane à sucre, impôts, printemps, pneus d'été.
- Mai-juin : paysagement, rénovation, fête des Mères/Pères, fin des classes. Juill. : 1er juillet (déménagements), vacances de la construction.
- Août-sept. : rentrée scolaire, retour au bureau. Oct. : Halloween. Nov. : Black Friday, Movember, préparation des fêtes.
- Toujours relier la saison à un conseil Google Ads concret et à un CTA.

## Forfaits (source : outils/Radigital_Forfaits_Google_Ads.pdf)
- Frais de démarrage uniques : 250 $. Aucun contrat, résiliable en tout temps. Compte Google Ads au nom du client.
- Essentiel 250 $/mois : jusqu'à 2 campagnes, Search + Performance Max, GTM inclus, appels et formulaires, ajustements chaque semaine.
- Croissance 499 $/mois : jusqu'à 5 campagnes, Display, remarketing, GA4, ajustements plusieurs fois par semaine.
- Performance 599 $/mois : jusqu'à 10 campagnes, Shopping, local, remarketing avancé, suivi des ventes et de la rentabilité, ajustements plusieurs fois par semaine.
- Budget publicitaire payé directement à Google. Pas de YouTube Ads. Bilan mensuel avec appel.
