# Fiche de maîtrise — Mobilité et sécurité routière au Togo (Défi 1)

*À relire avant la présentation. Tous les chiffres ont été recalculés par le code du projet (décembre 2026) ;
ils sont identiques à ceux du tableau de bord, des notebooks et du PowerPoint.*

---

## 1. Le pitch en 60 secondes (à dire tel quel)

> « Au Togo, 683 personnes sont mortes sur les routes en 2022, 17 % de plus qu'en 2017–2019. Le parc motorisé a
> presque doublé depuis 2010, et sept immatriculations sur dix sont des deux-roues, alors qu'on délivre à peine un
> permis moto pour 200 motos immatriculées. Mon tableau de bord répond à une question : **où agir en priorité ?**
> Les accidents ne sont publiés qu'au niveau national ; je croise donc les trois fragilités mesurables par
> préfecture : l'état des routes, l'accès aux auto-écoles et la desserte routière. Résultat : **sept préfectures
> à traiter en priorité, toutes dans la Centrale et les Plateaux — Mô, Danyi, Blitta en tête**. Chaque chiffre est
> traçable jusqu'au fichier source, dans cinq notebooks rejouables. »

**Les 3 chiffres clés :** 683 décès (2022) · 21 % du réseau évalué en mauvais état · 15 préfectures sur 39 sans
aucune auto-école.

---

## 2. La question et la réponse

| | |
|---|---|
| **Question** | Où agir en priorité pour la sécurité routière au Togo, et pourquoi là ? |
| **Contrainte** | Les accidents, décès et immatriculations n'existent qu'au niveau **national** et **annuel**. |
| **Méthode** | Un score de priorité par préfecture (0–100) à partir de ce qui est mesuré localement : état du réseau, offre de formation, desserte. |
| **Réponse** | 7 préfectures en priorité élevée : Mô, Danyi, Blitta, Tchamba, Est-Mono, Akébou, Anié (Centrale et Plateaux). |
| **Leviers** | Former et contrôler les motocyclistes ; réhabiliter les axes dégradés du centre ; étendre la formation hors de Lomé ; géolocaliser les accidents. |

---

## 3. D'où viennent les données

Tous les fichiers viennent du portail **opendata.gouv.tg** :

- [Statistiques clés des transports terrestres](https://opendata.gouv.tg/datasets/donnees-ouvertes-sur-les-statistiques-cles-des-transports-terrestres-au-togo) (`hxdpzbg`)
- [État du réseau routier](https://opendata.gouv.tg/datasets/donnees-ouvertes-sur-letat-du-reseau-routier-au-togo) (`tmdtnad`)
- [Routes classées](https://opendata.gouv.tg/datasets/donnees-ouvertes-sur-les-routes-routes-classees-au-togo) (`file-routes-…`)
- [Auto-écoles](https://opendata.gouv.tg/datasets/donnees-ouvertes-sur-les-entreprises-auto-ecoles-au-togo) (`file-entreprises-…`)
- [Population RGPH-5](https://opendata.gouv.tg/datasets/donnee-ouverte-de-recensement-general-de-la-population-et-de-lhabitat-rgph) (`kwwolwb`)
- [Parc automobile immatriculé](https://opendata.gouv.tg/datasets/donnees-ouvertes-sur-levolution-du-parc-automobile-immatricule-par-type-de-vehicules) (`akkouh`, `wklhvw`)
- [Permis de conduire par catégorie](https://opendata.gouv.tg/datasets/donnees-ouvertes-sur-le-nombre-de-permis-de-conduire-delivres-par-categorie-au-togo) (`wvtolmb`)

| Fichier | Ce que c'est | Période | Échelle | Lignes |
|---|---|---|---|---|
| `observationdata-akkouh` | Immatriculations par type de véhicule (7 types + total) | 1990–2022 | national | 264 |
| `observationdata-wklhvw` | Immatriculations détaillées, deux-roues par cylindrée | 2013–2019 | national | 70 |
| `observationdata-hxdpzbg` | 13 séries : accidents, décès, blessés, taux publié, trafic, fret, permis… | 1990–2022 | national | 209 |
| `observationdata-wvtolmb` | Permis délivrés par catégorie (A à F) | 2007–2022 | national | 106 |
| `observationdata-kwwolwb` | Population résidente RGPH-5, du pays au canton | 2022 | canton | 759 |
| `observationdata-tmdtnad` | État du réseau par tronçon (km bon, moyen, mauvais, travaux) | 2020 | 84 tronçons | 371 |
| `file-routes-routes-classees` | Routes classées : géométries, type, revêtement | export 12/2024 | 799 segments | 799 |
| `file-entreprises-auto-ecoles` | Auto-écoles : position, préfecture, agrément | export 01/2025 | 272 établissements | 272 |
| 2 dictionnaires | Description des champs routes et auto-écoles | — | — | 107 |

**Une seule source externe :** les limites des préfectures **OCHA COD-AB Togo**, sur la plateforme HDX
(https://data.humdata.org/dataset/cod-ab-tgo), licence CC BY-IGO. Elles servent à dessiner les cartes et à
calculer les superficies. Aucune autre donnée n'a été ajoutée.

**En tout :** 10 fichiers, 2 957 lignes, cellules complètes à 100 % (sauf 2 noms de route manquants), aucun doublon.

---

## 4. Le traitement en 5 étapes (= les 5 notebooks)

| Notebook | Ce qu'il fait | Ce qu'il faut savoir citer |
|---|---|---|
| **01 Inventaire et qualité** | Recense fichiers et variables, prouve que les sources ne sont jamais modifiées (empreinte SHA-256 avant/après), lance 52 contrôles. | 44 conformes, 7 informations, **1 écart** : 754 segments sur 799 ont un type de route cohérent avec leur revêtement. 20 anomalies tracées, aucune supprimée. |
| **02 Nettoyage** | Harmonise les libellés, recode les manquants, rattache les tronçons aux territoires ; 25 transformations journalisées. | Coquille « Voitues » → Voitures. Permis **2013 publiés à 0** → traités comme manquants. « TOTOAL AVE » → AVE. Statut « Néant » → non renseigné. Lomé Commune fusionnée avec Golfe (comme le RGPH-5). |
| **03 Indicateurs** | Recalcule chaque indicateur à la main et vérifie l'égalité avec le tableau de bord. | Le taux publié « accidents mortels / 100 000 hab. » porte en réalité sur **tous les accidents** : 7 507 ÷ 8 095 498 × 100 000 = **92,73**, exactement la valeur publiée. |
| **04 Analyses** | Motorisation, permis, accidents, réseau, auto-écoles, croisement territorial, cartes. | Corrélation immatriculations–accidents faible (r = 0,14 sur 13 ans). |
| **05 Priorisation** | Construit le score, le détaille pas à pas, teste 5 jeux de pondérations, génère les recommandations. | Le top 10 du tableau de bord est revérifié automatiquement. 51 recommandations : 18 élevées, 24 moyennes, 9 à surveiller. |

**Principe à répéter :** aucune valeur observée n'est modifiée ; les valeurs atypiques sont signalées (cerclées
sur les graphiques), jamais supprimées ni lissées.

---

## 5. Les calculs, avec les vrais chiffres

### Sécurité routière (national, 2022)

| Indicateur | Formule | Calcul |
|---|---|---|
| Taux d'accidents | accidents ÷ population × 100 000 | 7 507 ÷ 8 095 498 × 100 000 = **92,7** |
| Taux de décès | décès ÷ population × 100 000 | 683 ÷ 8 095 498 × 100 000 = **8,44** |
| Gravité | décès ÷ accidents × 100 | 683 ÷ 7 507 × 100 = **9,1 décès pour 100 accidents** |
| Hausse des décès | décès 2022 ÷ moyenne 2017–2019 − 1 | 683 ÷ 584 − 1 = **+17 %** |
| Évolution sur un an | décès 2022 ÷ décès 2021 − 1 | 683 ÷ 680 − 1 = **+0,4 %** |

**Années les plus meurtrières** (décès / 100 000 hab.) : 2014 (12,0), 2011 (11,9), 2012 (11,9).
**Population des autres années :** seule 2022 est connue (RGPH-5). Pour les autres années, on utilise la
**population implicite** du taux publié : accidents ÷ taux publié × 100 000.

### Motorisation et permis (national)

| Indicateur | Formule | Calcul |
|---|---|---|
| Croissance moyenne (TCAM) | (N₂₀₂₂ ÷ N₂₀₁₀)^(1/12) − 1 | (93 770 ÷ 49 378)^(1/12) − 1 = **5,5 % par an** |
| Part des deux-roues | deux-roues ÷ immatriculations × 100 | **72 %** en 2022 (65 à 78 % depuis 2010) |
| Permis A pour 100 deux-roues | permis A ÷ deux-roues immatriculés × 100 | **0,5** en médiane 2010–2022 |
| Permis B pour 100 voitures | permis B ÷ (voitures + utilitaires) × 100 | **70,7** en médiane |

Pourquoi la **médiane** : les permis A de 2019 et 2022 sont atypiques (× 9 et × 22). La médiane n'est pas
déformée par ces valeurs ; je les garde, je les signale.

### Réseau routier (relevé 2020)

| Indicateur | Formule | Calcul |
|---|---|---|
| Part en mauvais état | km mauvais ÷ km évalués × 100 | 669 ÷ 3 163 = **21,2 %** (et 24 % en travaux, 762 km) |
| Par région | même formule, somme **exacte** des tronçons de la région | Centrale **40 %**, Plateaux 28 %, Kara 15 %, Savanes 13 %, Maritime 9 % |
| Par préfecture | **estimation** : km de chaque segment × répartition des états de son tronçon | d'où le « ≈ » à l'écran (Danyi ≈ 100 %) |
| Desserte | km de routes classées ÷ superficie (OCHA) × 1 000 | Danyi : **130 km pour 1 000 km²** ; Mô : 0 |

**Rattachement des 84 tronçons** (le fichier d'état ne donne pas la région) : (1) code régional dans le libellé
— 64 tronçons ; (2) appariement aux géométries, nom quasi identique ou proche avec longueur à ± 5 % — 16 ;
(3) toponymes du libellé dans le RGPH-5 — 4. **97,3 % des kilomètres** sont retrouvés sur la carte.
Les longueurs de routes sont **géodésiques** (calculées sur l'ellipsoïde WGS84), pas en degrés.

### Formation (auto-écoles, janvier 2025)

| Indicateur | Formule | Calcul |
|---|---|---|
| Auto-écoles pour 100 000 hab. | auto-écoles ÷ population × 100 000 | 272 ÷ 8 095 498 × 100 000 = **3,4** |
| Préfectures sans auto-école | comptage | **15 sur 39**, soit **1,82 million d'habitants** |
| Concentration | auto-écoles de Golfe ÷ total | **52 %** dans la seule préfecture du Golfe |
| Non agréées | non agréées ÷ total | **51 %** |

### Le score de priorité (0–100)

1. Pour chaque préfecture, 3 composantes : part du réseau en mauvais état (plus c'est haut, plus c'est
   prioritaire), auto-écoles pour 100 000 hab. et desserte (plus c'est **bas**, plus c'est prioritaire).
2. Chaque composante est convertie en **rang centile** de 0 à 100 (100 = situation la plus défavorable).
3. Score = moyenne pondérée des rangs : **réseau 40 %, formation 35 %, desserte 25 %**.
4. Si une composante manque, elle est exclue et les poids restants sont renormalisés.
5. Seuils : **Élevée ≥ 65**, Moyenne 45–65, À surveiller < 45.

**Exemple Danyi :** réseau 100, formation 82,05, desserte 17,95
→ (100 × 40 + 82,05 × 35 + 17,95 × 25) ÷ 100 = **73,2**.

**Exemple Mô (1er) :** réseau non évalué → exclu ; formation 82,05, desserte 100
→ (82,05 × 35 + 100 × 25) ÷ 60 = **89,5**.

Pourquoi formation = 82,05 pour les deux : les **15 préfectures sans auto-école** sont à égalité, elles reçoivent
le même rang moyen.

**Pourquoi des rangs centiles et pas les valeurs brutes :** le Grand Lomé a 9,7 auto-écoles pour 100 000 hab.,
les autres moins de 2. Avec les valeurs brutes, Lomé écraserait l'échelle ; le rang neutralise ces extrêmes.

**Robustesse (notebook 05) :** 5 jeux de poids testés (défaut, poids égaux, réseau d'abord, formation d'abord,
sans desserte). Corrélation des rangs avec le classement par défaut : **0,80 à 0,97**. **Mô reste dans les deux
premiers dans les 5 scénarios.**

---

## 6. Les choix techniques, et pourquoi

| Choix | Pourquoi |
|---|---|
| **Python** | Autorisé par le programme (JavaScript, Python ou R ; **pas de Power BI**). Gratuit, open source, rejouable. |
| **Dash + Plotly** | Interface web interactive en Python pur : filtres liés, clic sur la carte qui filtre la page, déploiement comme un site. Plus de contrôle sur la mise en page que Streamlit, ce qui permet de reproduire le gabarit du géoportail. |
| **pandas, GeoPandas, pyproj** | Nettoyage tabulaire, jointures spatiales (chaque auto-école et chaque segment rattaché à son polygone), longueurs géodésiques. |
| **Carte MapLibre (Plotly)** | Carte vectorielle, fond blanc par défaut : fonctionne sans fond de carte internet. |
| **Page unique** | Demande du comité : même disposition que les cas d'usage du géoportail (titre, filtres, indicateurs à gauche, graphiques au centre, carte à droite). |
| **Charte du géoportail** | Bouton « Détails » et icônes #005566, cartes indicateurs pastel, Century Gothic ; thématique Routes : le **rouge est réservé aux données** (gravité, mauvais état), comme le demande le document du programme. |
| **Note « Détails »** | Documentation obligatoire : contexte, indicateurs et formules, sources, constats, méthode, limites, notebooks. |
| **Notebooks Jupyter** | Demande du comité : voir la démarche et les calculs. Ils **appellent le même code** que le tableau de bord, et des vérifications automatiques garantissent des chiffres identiques. Graphiques en images fixes : lisibles sur GitHub et en HTML sans Python. |
| **Tests (pytest)** | 8 tests : reproductibilité, valeurs de référence recalculées à la main, toutes les régions, les 39 préfectures, les 3 couches de carte, l'ordre du top 10, les clics. |
| **Docker + gunicorn + Dokploy** | Mise en ligne identique partout ; gunicorn est le serveur de production de Dash ; Dokploy construit l'image depuis GitHub. Intégration au portail possible en iframe avec `?header=false`. |

---

## 7. Les limites, et ce qu'il faut répondre

| Limite | Réponse |
|---|---|
| Accidents publiés au niveau national uniquement | « Je ne peux pas désigner les zones accidentogènes ; l'outil le dit au lieu d'inventer. C'est ma recommandation n° 1 sur les données : géocoder chaque accident. » |
| État des routes figé en 2020, par tronçon | « C'est une photographie ; l'état d'une préfecture est une estimation, signalée par « ≈ ». Il faut un relevé annuel par section géolocalisée. » |
| Pas de parc en circulation | « Les taux par véhicule utilisent les immatriculations de l'année : c'est une tendance, pas un risque par véhicule. » |
| Population connue pour 2022 seulement | « Pour les autres années, j'utilise la population implicite du taux publié, et je l'ai vérifiée sur 2022. » |
| Auto-écoles : un recensement à date | « Pas de capacité ni de taux de réussite : je mesure l'accès, pas la qualité. » |
| Limites OCHA 2021 | « Source externe documentée ; 98,5 % des auto-écoles tombent bien dans leur préfecture déclarée. » |

---

## 8. Les 10 questions pièges probables

1. **« Pourquoi les poids 40 / 35 / 25 ? »**
   Ce sont des choix d'expert, que j'assume : l'état du réseau pèse le plus car c'est la donnée la plus directe.
   J'ai testé 5 jeux de poids ; le classement reste très proche (corrélation 0,80 à 0,97).
2. **« Mô est 1er alors que son réseau n'est même pas évalué ? »**
   Oui : Mô n'a aucune route classée et aucune auto-école. Son score repose sur la formation et la desserte, et
   c'est indiqué dans le notebook 05. C'est justement un territoire oublié des données.
3. **« Votre score mesure-t-il le danger ? »**
   Non, il mesure des fragilités. La mortalité n'est pas publiée par préfecture.
4. **« +17 % ou +0,4 % pour les décès ? »**
   Les deux : +17 % par rapport à 2017–2019, +0,4 % par rapport à 2021. Deux références différentes.
5. **« 0,5 ou 7,2 permis A pour 100 motos ? »**
   7,2 est la valeur de 2022, atypique (× 22). La médiane 2010–2022 vaut 0,5 et n'est pas déformée.
6. **« Le libellé dit « accidents mortels », vous dites « accidents » ? »**
   7 507 ÷ 8 095 498 × 100 000 = 92,73, exactement le taux publié : il porte sur tous les accidents.
7. **« Comment avez-vous rattaché les routes aux préfectures ? »**
   Code régional, puis géométries, puis toponymes : 97,3 % des kilomètres retrouvés.
8. **« Pourquoi pas d'apprentissage automatique, de prédiction ? »**
   13 années de données nationales ne suffisent pas à un modèle fiable, et rien n'est localisé. Une méthode
   simple, explicable et testée vaut mieux pour décider.
9. **« Et si les données changent ? »**
   Tout est rejouable : `python app.py --rebuild` régénère les données, les notebooks se réexécutent en une
   commande, les tests vérifient les résultats.
10. **« Pourquoi Dash et pas Power BI ? »**
    Power BI n'est pas autorisé par le programme. Dash est open source, gratuit, et se déploie comme un site.

---

## 9. Les chiffres à connaître par cœur

- **683** décès en 2022 (+17 % vs 2017–2019) · **7 507** accidents · **9 918** blessés
- **8,4** décès et **92,7** accidents pour 100 000 hab. · **9,1** décès pour 100 accidents
- **93 770** immatriculations en 2022 (×1,9 depuis 2010, **5,5 %** par an) · **72 %** de deux-roues
- **0,5** permis A pour 100 deux-roues · **70,7** permis B pour 100 voitures
- **3 163 km** évalués : **21 %** en mauvais état, **24 %** en travaux · Centrale **40 %**
- **272** auto-écoles · **3,4** pour 100 000 hab. · **52 %** dans le Golfe · **15** préfectures sans aucune
  (1,8 million d'hab.) · **51 %** non agréées
- **7** préfectures prioritaires : Mô 90, Danyi 73, Blitta 72, Tchamba 72, Est-Mono 70, Akébou 69, Anié 68
- **52** contrôles (44 conformes, 1 écart) · **20** anomalies tracées · **51** recommandations (18 élevées)
