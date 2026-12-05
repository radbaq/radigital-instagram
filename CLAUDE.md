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
- `outils/gen.py` contient le gabarit ; `outils/week1.py` est un exemple complet d'une semaine.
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

## Forfaits (source : outils/Radigital_Forfaits_Google_Ads.pdf)
- Frais de démarrage uniques : 250 $. Aucun contrat, résiliable en tout temps. Compte Google Ads au nom du client.
- Essentiel 250 $/mois : jusqu'à 2 campagnes, Search + Performance Max, GTM inclus, appels et formulaires, ajustements chaque semaine.
- Croissance 499 $/mois : jusqu'à 5 campagnes, Display, remarketing, GA4, ajustements plusieurs fois par semaine.
- Performance 599 $/mois : jusqu'à 10 campagnes, Shopping, local, remarketing avancé, suivi des ventes et de la rentabilité, ajustements plusieurs fois par semaine.
- Budget publicitaire payé directement à Google. Pas de YouTube Ads. Bilan mensuel avec appel.
