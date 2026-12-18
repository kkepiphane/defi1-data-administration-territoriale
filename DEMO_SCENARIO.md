# Démo du tableau de bord — scénario (≈ 5 minutes)

## L'idée directrice

Le tableau de bord tient sur **une seule page**, disposée comme les cas d'usage du géoportail
(analyse.geoportail.gouv.tg). Les diapositives ont déjà donné les chiffres : la démo ne les relit **pas**.
Elle doit prouver trois choses :

1. **L'outil répond à une question** : « où agir, et pourquoi là ? »
2. **Tout est relié** : un clic sur la carte filtre toute la page.
3. **Tu maîtrises tes données** : ce qu'elles disent, ce qu'elles ne disent pas, et d'où vient chaque chiffre
   (note « Détails » et notebooks).

Fil rouge : **on suit une préfecture, Danyi**, de la carte jusqu'aux recommandations.

Règle d'or : **annoncer → cliquer → commenter.**
« Je vais cliquer sur Danyi… [clic] … et vous voyez que toute la page se met à jour. »
On ne parle jamais pendant que l'écran charge, et on ne clique jamais sans avoir dit pourquoi.

![Page unique](captures/page_unique.png)

---

## Avant de monter sur scène (check-list)

- [ ] Lancer l'application **15 minutes avant** : `./demarrer_linux.sh` (ou `demarrer_windows.bat`), ou ouvrir
      l'adresse en ligne (Dokploy). Laisser la fenêtre du terminal ouverte en local.
- [ ] **Vérifier que la carte s'affiche** sur l'ordinateur de la présentation : elle demande WebGL2
      (accélération graphique). Si elle reste blanche, changer de navigateur (Chrome, Firefox) ou d'ordinateur.
- [ ] Zoom du navigateur à **100–110 %** : la page est prévue pour tenir sur un écran de 1440 px. Plein écran :
      le bouton carré à droite de « Détails » (ou F11).
- [ ] Préparer **3 onglets** de secours :
  - `http://127.0.0.1:8050/`
  - `http://127.0.0.1:8050/?prefecture=DANYI`
  - `http://127.0.0.1:8050/?region=Centrale`
- [ ] Filtres sur **« Toutes »** et carte sur **« Priorité »** juste avant de commencer (recharger la page : F5).
- [ ] Ouvrir dans un autre onglet le notebook **`notebooks/html/05_priorisation_et_recommandations.html`**
      (s'ouvre dans le navigateur, sans Python) pour répondre aux questions sur le score.
- [ ] Avoir les **captures** du dossier `captures/` au cas où tout plante.
- [ ] Couper les notifications et fermer les autres onglets.

---

## Le déroulé

### Étape 1 — Lire la page en 3 secondes (≈ 40 s)

**Écran :** la page, filtres sur « Toutes », carte sur « Priorité ».

**Montrer avec la souris, de haut en bas :**
- La phrase sous le titre : **« 7 préfectures à traiter en priorité : Mô, Danyi, Blitta… · 683 décès sur les
  routes en 2022 · 21 % du réseau en mauvais état »**.

> « Tout le message tient dans cette phrase. Le reste de la page sert à la justifier. »

- Les **4 cartes** de gauche : décès, réseau en mauvais état, auto-écoles pour 100 000 habitants, préfectures
  prioritaires. Survoler une carte : l'infobulle donne l'année, la source et l'évolution.
- Les étiquettes **National / Territorial** sur chaque bloc.

> « Chaque bloc dit honnêtement à quelle échelle la donnée existe. Les accidents ne sont publiés qu'au niveau
> national ; les routes et les auto-écoles sont territoriales. L'outil ne mélange jamais les deux. »

### Étape 2 — Où agir ? Le clic qui filtre tout (≈ 1 min) ⭐

**Écran :** la carte *Où agir en priorité ?* et le *Top 10* à gauche.

> « La carte colore chaque préfecture par son score de priorité, de 0 à 100. Le top 10 reprend le même
> classement : Mô 90, Danyi 73, Blitta 72… »

**Action :** cliquer sur **Danyi** sur la carte (sud-ouest des Plateaux, à la frontière du Ghana). Testé : un clic
sur une préfecture la sélectionne.
Si le clic tombe à côté : choisir **Danyi** dans la liste **Préfecture** (même résultat).

> « Je clique sur Danyi… La région Plateaux et la préfecture Danyi se sont sélectionnées toutes seules. Toute la
> page travaille maintenant sur ce territoire. »

**Montrer :**
- Les cartes : **≈ 100 % du réseau en mauvais état**, **0,0 auto-école pour 100 000 hab.**, **score 73 / 100**.
- Danyi **surlignée en vert** dans le top 10 (2ᵉ).
- Le graphique *État du réseau par région* : **Plateaux** en gras.

> « Le score n'est pas une boîte noire : réseau évalué entièrement en mauvais état en 2020, et aucune auto-école
> pour 40 000 habitants. »

### Étape 3 — Changer de regard sur la carte (≈ 1 min) ⭐

**Action :** cliquer **État des routes** au-dessus de la carte.

> « La même carte, couche routes : on voit les tronçons et leur état. Le rouge, ce sont les routes en mauvais
> état. »

Survoler un tronçon rouge : l'infobulle donne le nom de la route et la répartition de son état.

**Action :** cliquer **Auto-écoles**.

> « Et sous l'angle de la formation : les préfectures sans aucune auto-école apparaissent immédiatement. »

**Action :** revenir sur **Priorité**, puis vider le filtre **Préfecture** (croix dans la liste).

**Action (optionnelle) :** cliquer la barre **Centrale** dans *État du réseau par région*.

> « Un clic sur une région filtre aussi la page : la Centrale a 40 % de son réseau en mauvais état. »

### Étape 4 — L'honnêteté sur les données (≈ 40 s)

**Écran :** le graphique *Accidents et décès par an* (badge **National**).

> « Ici, j'aurais pu dessiner une carte des accidents par préfecture. Je ne l'ai pas fait, parce que la donnée
> n'existe pas à cette échelle : la note sous le graphique le dit. »

- Les **cercles** sur les accidents de 2010 et 2015 : « Ces valeurs sont atypiques. Je ne les ai pas supprimées :
  elles sont signalées. »

### Étape 5 — « Détails » et notebooks : la preuve de rigueur (≈ 1 min) ⭐

**Action :** cliquer **Détails**.

> « Comme sur le géoportail, chaque tableau de bord a sa note. On y trouve le contexte, la définition des quatre
> indicateurs de la page, les formules, les sources, les constats, la méthode, les limites des données et les
> recommandations. »

Faire défiler jusqu'à **Limites des données**, puis **Notebooks**.

> « Et toute la démarche est rejouable dans cinq notebooks : inventaire et qualité, nettoyage, calcul des
> indicateurs, analyses, priorisation. Ils appellent le même code que le tableau de bord, et des vérifications
> automatiques garantissent que les chiffres sont identiques. »

**Action :** basculer sur l'onglet du notebook **05**, section *Sensibilité aux pondérations*.

> « Les pondérations du score sont un choix d'expert. J'ai testé cinq jeux de poids : Mô reste dans les deux
> premiers à chaque fois, et le classement reste très proche du classement par défaut. »

**Conclusion (10 s) :**
> « En résumé : une page qui répond à la question, un clic pour descendre jusqu'à la préfecture, et chaque chiffre
> traçable jusqu'à sa source dans les notebooks. Merci, je suis prêt pour vos questions. »

---

## Ce qu'il ne faut PAS montrer

| À éviter | Pourquoi |
|---|---|
| Lire les chiffres des cartes un par un | Ils sont sur les diapositives ; montrer le lien entre les blocs. |
| Faire défiler toute la note « Détails » | Trop dense ; aller directement aux sections utiles. |
| Exécuter un notebook en direct | Long et risqué ; montrer la version HTML déjà exécutée. |
| Le terminal, le code Python | Sauf si on te le demande. |
| Le bouton « Share chart… » de la barre d'outils d'un graphique | Il envoie le graphique vers un service en ligne. |

---

## Deux pièges à connaître (l'écran ne dit pas exactement comme les diapositives)

1. **Décès 2022 : +17 % ou +0,4 % ?**
   - Diapositive 2 : +17 % par rapport à la moyenne **2017–2019** (584 décès).
   - Infobulle de la carte « Décès » : +0,4 % par rapport à **2021** (680 décès).
   - Les deux sont justes : ce sont deux références différentes.
     > « D'une année sur l'autre, c'est stable ; mais par rapport à la période d'avant le Covid, la hausse est de 17 %. »

2. **Permis A : 0,5 ou 7,2 ?**
   - Diapositive 2 et notebook 04 : **0,5** permis A pour 100 deux-roues (médiane 2010–2022).
   - Recommandation R03 : **7,2 en 2022**, marqué « valeur atypique, à confirmer ».
     > « 2022 sort nettement de la série ; je ne l'ai pas supprimée, je l'ai signalée. Je raisonne sur la médiane,
     > qui est robuste à ce type de valeur. »

---

## Questions probables du jury

**« Pourquoi ces poids 40 / 35 / 25 ? »**
> « Ce sont des choix d'expert, que j'assume. Le notebook 05 teste cinq jeux de poids : poids égaux, réseau
> d'abord, formation d'abord, sans desserte. Les corrélations de rang avec le classement par défaut vont de 0,80
> à 0,97, et Mô reste dans les deux premiers. »

**« Votre score dit-il que Mô est la préfecture la plus dangereuse ? »**
> « Non. Il mesure des fragilités : état des routes, accès à la formation, desserte. Les accidents ne sont publiés
> qu'au niveau national, je ne peux donc pas classer les préfectures par accidentalité. Pour Mô, le réseau n'a
> pas été évalué : son score repose sur la formation et la desserte, ce que le notebook 05 détaille. »

**« Les données de routes datent de 2020, est-ce encore valable ? »**
> « C'est une photographie de 2020, et l'outil l'indique partout. C'est d'ailleurs une de mes recommandations :
> actualiser régulièrement les relevés routiers. »

**« Comment avez-vous rattaché les tronçons aux préfectures ? »**
> En trois étapes : code régional dans le libellé ; sinon appariement avec les géométries (similarité des noms et
> longueur à ± 5 %) ; sinon toponymes du RGPH-5. 80 tronçons sur 84 sont retrouvés, soit 97 % des kilomètres.
> *(Note « Détails » et notebook 02.)*

**« Où sont les recommandations ? »**
> « 51 recommandations générées par des règles, chacune justifiée par un indicateur : les quatre leviers sont dans
> la note « Détails », la liste complète dans le notebook 05 et dans `data/processed/recommandations.csv`. »

**« Et si on veut refaire l'analyse avec de nouvelles données ? »**
> « Le traitement est rejouable : `python app.py --rebuild` régénère toutes les données, et les notebooks se
> réexécutent en une commande. »

**« Pourquoi Dash et pas Power BI ? »**
> « Le programme demande JavaScript, Python ou R. Dash est open source, gratuit, rejouable, et permet des règles
> métier précises : contrôles qualité, recommandations par règles, liens partageables. »

---

## Ce qui a été testé (18 décembre 2026, Chrome avec WebGL)

| Élément | Résultat |
|---|---|
| Carte : couches Priorité, État des routes, Auto-écoles | ✅ |
| Clic sur une préfecture de la carte → filtre Région + Préfecture | ✅ (ex. Plateaux / Akébou) |
| Clic sur une région du graphique *État du réseau* → filtre Région | ✅ |
| Listes Région / Préfecture liées (la préfecture suit la région) | ✅ |
| Préfecture choisie : score, rang, ligne surlignée dans le top 10 | ✅ |
| Liens directs `?region=…` et `?prefecture=…` | ✅ |
| Note « Détails » (ouverture, fermeture) et plein écran | ✅ |
| Affichage sur téléphone (390 px), sans débordement | ✅ |
| Notebooks : exécution complète et vérifications automatiques | ✅ |

## Plan B si ça plante

- Une page blanche ou figée → **F5**, ou sauter sur un des 3 onglets préparés.
- La carte reste blanche → continuer avec le top 10 et le graphique du réseau, et montrer
  `captures/carte_etat_routes_centrale.png`.
- L'application ne démarre plus → montrer les **captures** et le notebook HTML, et continuer le récit à l'identique.
- Ne jamais déboguer devant le jury. Une phrase suffit : « Je passe sur la vue préparée. »
