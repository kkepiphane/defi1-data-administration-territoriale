# Mobilité et sécurité routière au Togo

Tableau de bord décisionnel (Dash / Plotly) : immatriculations, permis, accidents, état du réseau routier et
auto-écoles, avec un score de priorité par préfecture et des recommandations.

![Page unique du tableau de bord](captures/page_unique.png)

## Démarrage

Prérequis : **Python 3.10 ou plus** ([python.org](https://www.python.org/downloads/) ; sous Windows, cocher
« Add python.exe to PATH » pendant l'installation) et une connexion internet **à la première utilisation
seulement**.

Décompresser l'archive, puis :

| Système | Fichier | Action |
|---|---|---|
| Windows | `demarrer_windows.bat` | double-clic |
| macOS | `demarrer_macos.command` | double-clic (la première fois : clic droit › Ouvrir, pour passer l'avertissement de sécurité) |
| Linux | `demarrer_linux.sh` | `./demarrer_linux.sh` dans un terminal |

### Ce qui se passe après le double-clic

Une fenêtre de console s'ouvre et affiche les étapes :

```
  [1/3] Première utilisation : création de l'environnement Python local .venv - environ 20 secondes...
  [2/3] Installation des bibliothèques : 2 à 5 minutes la première fois, connexion internet requise...
  [3/3] Démarrage du tableau de bord...

Préparation des données (lecture, nettoyage, indicateurs)...
Données prêtes en 5,2 s.

  Tableau de bord : http://127.0.0.1:8050
  Le navigateur va s'ouvrir automatiquement.
  Laissez cette fenêtre ouverte pendant l'utilisation ; fermez-la ou faites Ctrl+C pour arrêter.
```

1. **Environnement Python local** : un dossier `.venv` est créé dans le projet. Les bibliothèques y sont
   installées sans toucher au Python de l'ordinateur. Étape faite une seule fois.
2. **Bibliothèques** (Dash, Plotly, pandas, GeoPandas…) : téléchargées et installées la première fois, avec
   défilement des lignes d'installation pip. Aux lancements suivants, l'étape affiche « Bibliothèques déjà
   installées » et ne prend aucun temps (elle ne se relance que si `requirements.txt` change).
3. **Préparation des données** : à chaque lancement, les CSV de `data/raw/` sont relus, nettoyés et les
   indicateurs recalculés (5 à 10 secondes). Les fichiers sources ne sont jamais modifiés.
4. **Ouverture** : le navigateur par défaut s'ouvre sur <http://127.0.0.1:8050> dès que le serveur est prêt.
   L'interface s'affiche en 2 à 3 secondes ; les cartes peuvent mettre un peu plus longtemps.

| Lancement | Attente avant l'interface |
|---|---|
| Premier | 2 à 5 minutes selon la connexion (surtout le téléchargement des bibliothèques) |
| Suivants | une dizaine de secondes |

La fenêtre de console est le serveur : elle doit rester ouverte. Fermer l'onglet du navigateur ne l'arrête pas ;
fermer la console (ou Ctrl+C) arrête le tableau de bord. Un nouveau double-clic alors qu'il tourne déjà rouvre
simplement l'onglet.

### En cas de problème

| Message ou symptôme | Solution |
|---|---|
| « Python 3.10 ou plus est introuvable » | Installer Python depuis python.org (cocher « Add python.exe to PATH »), puis relancer. |
| « Le dossier n'est pas décompressé » | Clic droit sur le .zip › Extraire tout, puis lancer le fichier depuis le dossier extrait. |
| « L'installation des bibliothèques a échoué » | Vérifier la connexion internet (ou le proxy) et relancer : l'installation reprend. |
| Erreur « Long Path » ou « Impossible de créer l'environnement » | Chemin trop long pour Windows : déplacer le dossier près de la racine (ex. `C:\securite-routiere-togo`), supprimer `.venv` et relancer. |
| Le navigateur ne s'ouvre pas | Copier l'adresse affichée dans la console (`http://127.0.0.1:8050`) dans un navigateur. |
| « Port 8050 occupé » | Rien à faire : le port suivant libre est utilisé et son adresse est affichée. |
| Option « Fond de plan (internet) » sans effet | Elle nécessite une connexion ; sans elle, les cartes restent lisibles (limites administratives). |
| Repartir de zéro | Supprimer le dossier `.venv` et relancer. |

### Lancement manuel

```bash
pip install -r requirements.txt
python app.py
```

| Option | Effet |
|---|---|
| `--port 8060` | autre port |
| `--no-browser` | ne pas ouvrir le navigateur |
| `--rebuild` | régénérer les tables de `data/processed/` |
| `--host 0.0.0.0` | accès depuis les autres postes du réseau local |

Les options passent aussi par les scripts : `demarrer_windows.bat --port 8060`.

## Utilisation

Une **page unique**, disposée comme les cas d'usage du géoportail :

| Zone | Contenu |
|---|---|
| Carte titre | Titre, phrase-réponse (préfectures prioritaires, décès, réseau dégradé), bouton **« Détails »** et plein écran |
| Filtres | **Région** et **Préfecture** (« Toutes » par défaut) |
| Colonne gauche | 4 indicateurs : décès sur les routes, réseau en mauvais état, auto-écoles pour 100 000 hab., préfectures en priorité élevée (ou score de la préfecture choisie) ; **top 10 des préfectures prioritaires** avec score coloré |
| Colonne centrale | Accidents et décès par an (national) ; état du réseau routier par région |
| Colonne droite | Carte : **Priorité**, **État des routes** ou **Auto-écoles** |

- **Clic sur une préfecture** de la carte ou sur une région du graphique du réseau : filtre toute la page.
- **Survol** d'un indicateur : année, source et référence de l'évolution.
- **« Détails »** : contexte, indicateurs et formules, sources, constats, recommandations, méthode de rattachement,
  limites des données, choix techniques et liste des notebooks.
- **Liens directs** : `http://127.0.0.1:8050/?region=Kara` ou `?prefecture=KOZAH` ouvre la page déjà filtrée.

## Notebooks : la démarche pas à pas

Le dossier `notebooks/` retrace toute l'étude, du fichier brut aux recommandations. Chaque notebook appelle le
code du tableau de bord (`src/`) : les chiffres sont identiques, et des cellules de vérification le prouvent.
Ils sont livrés **exécutés**, avec une copie **HTML lisible sans Python** dans `notebooks/html/`.

| Notebook | Contenu |
|---|---|
| `01_inventaire_et_qualite` | Sources, inventaire des fichiers et variables, empreintes SHA-256, contrôles, anomalies, limites |
| `02_nettoyage_et_preparation` | Chaque transformation (libellés, manquants, population, auto-écoles, état des routes), rattachement territorial des tronçons, journal |
| `03_indicateurs` | Définition et calcul pas à pas de chaque indicateur, vérifiés contre le tableau de bord |
| `04_analyses_et_resultats` | Motorisation, permis, sécurité routière, état du réseau, auto-écoles, cartes, croisement territorial |
| `05_priorisation_et_recommandations` | Score de priorité, calcul détaillé, sensibilité aux pondérations, recommandations, vérification finale |
| `06_dictionnaire_kpi` | Chaque KPI : jeux de données, colonnes, calcul, explication, vérifié contre le tableau de bord |

Version à lire ou à imprimer du dictionnaire : [docs/KPI_Mobilite_securite_routiere.pdf](docs/KPI_Mobilite_securite_routiere.pdf).

Pour les réexécuter :

```
pip install -r requirements-notebooks.txt
cd notebooks
jupyter nbconvert --to notebook --execute --inplace 0*.ipynb
jupyter nbconvert --to html --output-dir html 0*.ipynb
```

## Charte graphique

Reprise du géoportail [analyse.geoportail.gouv.tg](https://analyse.geoportail.gouv.tg), valeurs relevées sur ses
dix tableaux de bord, et consigne du programme Data Challenge (« variantes de rouge pour les Routes ») :

- gabarit des cas d'usage du portail : carte titre (titre, sous-titre, bouton **« Détails »** `#005566`), filtres
  en haut, **indicateurs sur cartes pastel avec icône** empilés à gauche, analyses dans des cartes blanches ;
- fond `#F4F6F9`, titres `#1A202C`, texte secondaire `#4A5568`, police **Century Gothic** (Questrial ou
  URW Gothic si elle n'est pas installée), icônes Font Awesome ;
- élément actif en vert pâle `#DCFCE7`, comme la navigation et les onglets du portail ;
- **données** : rouge `#D11135` pour la série principale et la gravité, niveaux vert `#28A745` / jaune `#FFC107` /
  rouge `#D11135` (palette d'urgence du portail), cartes en dégradé jaune → rouge, gris ardoise pour le reste.

## Déploiement

Technologie : Python (Dash / Plotly), servi par **gunicorn** via [wsgi.py](wsgi.py).

```
pip install -r requirements.txt
gunicorn wsgi:server --bind 0.0.0.0:8050 --workers 2 --timeout 120
```

Ou avec Docker : `docker build -t securite-routiere-togo .` puis `docker run -p 8050:8050 securite-routiere-togo`.

- **Sous-chemin** (ex. `https://…/securite-routiere/`) : définir `DASH_URL_BASE_PATHNAME=/securite-routiere/`
  (ou `DASH_REQUESTS_PATHNAME_PREFIX` si le proxy retire le préfixe).
- **Intégration dans le portail (iframe)** : même convention que le géoportail — `?header=false` masque la
  carte titre (le portail affiche la sienne) ; les filtres restent visibles (ex. `…/?header=false&region=Kara`).
- Les données sont préparées au démarrage (quelques secondes) ; aucun accès en écriture n'est nécessaire si
  `data/processed/` est présent.

## Données

- `data/raw/` : fichiers CSV sources (non modifiés).
- `data/reference/tgo_admin2.geojson` : limites des préfectures, OCHA COD-AB Togo via HDX (CC BY-IGO).
- `data/processed/` : tables nettoyées, indicateurs et tables de contrôle qualité.

Accidents, immatriculations et permis ne sont disponibles qu'au niveau national : les comparaisons
territoriales portent sur le réseau routier, la population et les auto-écoles.

## Structure

```
app.py                    point d'entrée (local)
wsgi.py, Dockerfile       mise en ligne (gunicorn)
demarrer_windows.bat      démarrage Windows
demarrer_macos.command    démarrage macOS
demarrer_linux.sh         démarrage Linux
src/                      chargement, nettoyage, géographie, indicateurs, graphiques, interface
docs/                     dictionnaire des KPI (PDF)
notebooks/                démarche pas à pas (.ipynb exécutés) et copies HTML (notebooks/html/)
assets/                   style (charte du portail), mode intégration, armoiries
data/                     sources, référentiel géographique, tables traitées
tests/                    tests
```

Tests : `python -m pytest -q` (ou `python tests/test_dashboard.py`)

Méthodologie détaillée : [RAPPORT_METHODOLOGIQUE.md](RAPPORT_METHODOLOGIQUE.md)
