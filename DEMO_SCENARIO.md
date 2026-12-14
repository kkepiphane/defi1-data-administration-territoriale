# Démo du tableau de bord — scénario (≈ 6 minutes)

## L'idée directrice

Les diapositives ont déjà donné les chiffres. La démo ne doit **pas** les relire.
Elle doit prouver trois choses :

1. **L'outil répond à une question** : « où agir, et pourquoi là ? »
2. **Tout est relié** : un clic sur un territoire filtre toute l'application.
3. **Tu maîtrises tes données** : tu sais ce qu'elles disent, ce qu'elles ne disent pas, et d'où vient chaque chiffre.

Fil rouge : **on suit une préfecture, Danyi**, de la carte jusqu'aux recommandations.
Une seule histoire racontée jusqu'au bout vaut mieux que de survoler les 5 onglets.

Règle d'or : **annoncer → cliquer → commenter.**
« Je vais cliquer sur Danyi… [clic] … et vous voyez que tout le tableau de bord se met à jour. »
On ne parle jamais pendant que l'écran charge, et on ne clique jamais sans avoir dit pourquoi.

---

## Avant de monter sur scène (check-list)

- [ ] Lancer l'application **15 minutes avant** : `./demarrer_linux.sh` (ou `demarrer_windows.bat` sur un PC Windows). Laisser la fenêtre du terminal ouverte.
- [ ] **Vérifier que les cartes s'affichent** sur l'ordinateur de la présentation. Elles demandent WebGL2 (accélération graphique). Sur un PC sans carte graphique activée, ou dans certains navigateurs, elles restent **blanches**. Tester dans Chrome ou Firefox ; si c'est blanc, changer de navigateur ou d'ordinateur.
- [ ] Zoom du navigateur à **110–125 %** pour que la salle lise les chiffres (Ctrl + « + »). Plein écran : F11.
- [ ] Préparer **3 onglets** dans le navigateur (filet de sécurité, on y saute en un clic si quelque chose bloque) :
  - `http://127.0.0.1:8050/?vue=overview`
  - `http://127.0.0.1:8050/?vue=reseau&prefecture=DANYI`
  - `http://127.0.0.1:8050/?vue=reco`
- [ ] Cliquer sur **« Réinitialiser les filtres »** juste avant de commencer.
- [ ] Ne **pas** cocher « Fond de plan (internet) » : il dépend du wifi de la salle.
- [ ] Avoir des **captures d'écran** de chaque étape (dossier `captures/`) au cas où tout plante.
- [ ] Couper les notifications et fermer les autres onglets.

---

## Le déroulé

### Étape 1 — Vue d'ensemble : se repérer (≈ 45 s)

**Écran :** onglet *Vue d'ensemble*, filtres réinitialisés.

**Montrer avec la souris :**
- La barre de filtres, en haut : « Tous les filtres sont ici : période, région, préfecture, type de véhicule, permis, état des routes. »
- La légende **National / Territorial** à droite de la barre de filtres, et les badges sur chaque graphique.

**À dire :**
> « Chaque graphique porte une étiquette : *National* ou *Territorial*. C'est important : elle dit honnêtement à quelle échelle la donnée existe. Les accidents sont nationaux ; les routes et les auto-écoles sont territoriales. L'outil ne mélange jamais les deux. »

- Pointer le cadre **Alertes** à droite : « L'outil résume lui-même ce qu'il faut retenir. Ces alertes sont calculées, pas écrites à la main. »

### Étape 2 — Où agir ? Le clic qui filtre tout (≈ 1 min) ⭐

**Écran :** descendre jusqu'à *Où agir en priorité ?* et *Préfectures les plus prioritaires*.

> « Voici la question centrale du tableau de bord : où agir en priorité ? Sept préfectures sont en priorité élevée. Mô arrive en tête avec 90 sur 100. »

**Action :** cliquer **au milieu** de la barre **Danyi** dans le classement (testé : ça marche). Viser bien la barre, pas l'étiquette « Danyi » à gauche. Attendre que l'infobulle apparaisse au survol avant de cliquer.
Si le clic ne prend pas : choisir Danyi dans le menu **Préfecture** de la barre de filtres (même résultat).

> « Je clique sur Danyi… Regardez la barre de filtres : la région Plateaux et la préfecture Danyi se sont sélectionnées toutes seules, et l'en-tête indique maintenant *Danyi (Plateaux)*. Tout le tableau de bord travaille désormais sur ce territoire. »

### Étape 3 — Réseau routier et formation : comprendre *pourquoi* (≈ 1 min 30) ⭐

**Action :** ouvrir l'onglet *Réseau routier et formation* (le filtre Danyi est conservé).

**Montrer :**
- Les indicateurs du haut : **100 % du réseau évalué en mauvais état**, **0 auto-école**.
- Le panneau **Détail du territoire** à droite : 40 240 habitants, score 73, et les **3 tronçons nommés** (RN30, RN31/30, RN30A).

> « Le score n'est pas une boîte noire. Si je demande pourquoi Danyi est prioritaire, l'outil répond : 52 km de routes évaluées, toutes en mauvais état en 2020, et aucune auto-école pour 40 000 habitants. On descend jusqu'au nom de la route. »

**Action :** basculer le bouton **État des routes → Accès à la formation** sur la carte.

> « La même carte, vue sous l'angle de la formation. »

⚠️ **Rebasculer sur « État des routes » juste après.** Le bouton « Réinitialiser les filtres » ne remet **pas** ce réglage (testé).

**Action :** descendre jusqu'à *Territoires cumulant réseau dégradé et faible formation*.

> « Ce graphique croise les deux dimensions. Dans les Plateaux, quatre préfectures cumulent les deux difficultés : Danyi, Est-Mono, Anié et Ogou. »

(Le filtre Plateaux est actif à ce moment-là. Sans filtre, le graphique en montre **5** : les mêmes, plus Zio.)

**Action (optionnelle, si le temps le permet) :** le comparateur **Savanes vs Plateaux** : « Je peux aussi comparer deux régions côte à côte. »

### Étape 4 — Sécurité routière : montrer l'honnêteté (≈ 45 s)

**Action ⭐ :** **garder le filtre Danyi** et cliquer sur l'onglet *Sécurité routière*.
L'en-tête affiche alors : **« Séries nationales : le filtre territorial ne s'applique pas à cette vue »** (testé).

> « Regardez : j'ai toujours Danyi sélectionné, mais l'outil me prévient que les accidents n'existent qu'au niveau national. Il ne me montre pas de faux chiffres pour Danyi. »

**Puis** cliquer sur **Réinitialiser les filtres**.

**Montrer :**
- La case **Carte des taux par territoire : Indisponible**.

> « Ici, j'aurais pu dessiner une carte des accidents par préfecture. Je ne l'ai pas fait, parce que la donnée n'existe pas à cette échelle. L'outil le dit au lieu d'inventer. »

- Le nuage de points *Plus de véhicules, plus d'accidents ?* : **r = 0,14**.

> « C'est le graphique qui appuie ce que je disais tout à l'heure : la corrélation entre immatriculations et accidents est faible. »

- Dans le tableau annuel, la colonne **Anomalie signalée** sur la ligne 2010 : « Les valeurs atypiques ne sont pas supprimées : elles sont signalées. »

### Étape 5 — Recommandations : l'outil d'aide à la décision (≈ 1 min) ⭐

**Action :** onglet *Recommandations et qualité*.

> « 51 recommandations, 18 en priorité élevée. Chacune suit la même structure : le problème mesuré, l'indicateur chiffré, l'action proposée. »

**Action :** cliquer sur le filtre **Formation**. Montrer Haho, Dankpen, Est-Mono, Oti-Sud.

**Action ⭐ :** le panneau **Score de priorité : pondérations** à droite. Déplacer un curseur (par exemple mettre le déficit de formation au maximum).

> « Les pondérations sont un choix, pas une vérité. Un décideur qui veut d'abord investir dans la formation peut changer les poids, et le classement se met à jour en direct. »

**Résultats testés** (les poids sont automatiquement ramenés à 100 %) :

| Réglage | Top 5 |
|---|---|
| Par défaut (40 / 35 / 25) | Mô 90, Danyi 73, Blitta 72, Tchamba 72, Est-Mono 70 |
| Formation au maximum (→ 24 / 61 / 15) | Mô 86, Danyi 77, Est-Mono 75, Akébou 74, **Haho 71** |
| Réseau au maximum (→ 62 / 22 / 16) | Mô 90, Danyi 83, Blitta 81, Tchamba 77, **Agou 71** |

> « Et ce qui est intéressant : quels que soient les poids, **Mô et Danyi restent en tête**. Le classement est robuste ; seules les places suivantes bougent. Si on privilégie la formation, Haho entre dans le top 5 : c'est la préfecture la plus peuplée sans auto-école. »

Astuce de manipulation : cliquer sur la poignée du curseur, puis touche **Fin** (= maximum). Pour revenir : flèche gauche, ou recharger la page (F5).
**Remettre 40 / 35 / 25 avant de passer à la suite** : le bouton « Réinitialiser les filtres » ne touche pas aux poids.

### Étape 6 — Qualité des données : la preuve de rigueur (≈ 45 s)

**Action :** descendre jusqu'à *Qualité des données*, cliquer sur **Contrôles**.

> « Voici les 52 contrôles dont je parlais : 44 conformes, 7 informations, 1 écart. Tout est consultable, rien n'est caché. »

**Action :** cliquer sur **Journal** (ou **Anomalies**) : montrer la correction du libellé « accidents mortels ».

**Action :** cliquer sur **Exporter CSV** au-dessus des recommandations (avec le filtre Formation encore actif).

> « Et tout ce que vous voyez peut être exporté en CSV, avec les filtres appliqués, pour être réutilisé par une administration. »

(Testé : le fichier ne contient que les recommandations filtrées, séparateur « ; », il s'ouvre directement dans Excel.)

**Conclusion (10 s) :**
> « En résumé : on part d'une question, on descend jusqu'au tronçon de route, et chaque chiffre est traçable jusqu'à sa source. Merci, je suis prêt pour vos questions. »

---

## Ce qu'il ne faut PAS montrer

| À éviter | Pourquoi |
|---|---|
| Les 5 onglets en détail | Trop long ; le jury décroche. L'onglet *Mobilité et permis* peut être sauté : ses chiffres sont déjà dans les diapositives 5 et 2. |
| Faire défiler les 51 recommandations | Filtrer sur une catégorie suffit. |
| L'accordéon *Méthodologie* | Trop dense à l'écran ; garde-le pour répondre à une question. |
| « Fond de plan (internet) » | Dépend du réseau de la salle. |
| Le terminal, le code Python | Sauf si on te le demande. |
| Combiner plein de filtres au hasard | Risque de tomber sur un graphique vide devant le jury. |
| Le filtre **Catégorie de permis** seul | Avec « A · Moto » seul, le texte dit « A représente 100 % des permis » : vrai mais absurde à l'écran. |
| La bascule « Deux-roues » du nuage de points | Elle affiche r = 0,05 et non 0,14 : ça contredit ta diapositive si tu ne l'expliques pas. |
| Le bouton « Share chart… » de la barre d'outils des graphiques | Il envoie le graphique vers un service en ligne. |

---

## Deux pièges à connaître (l'écran ne dit pas exactement comme les diapositives)

1. **Décès 2022 : +17 % ou +11 % ?**
   - Diapositive 2 : +17 % par rapport à la moyenne **2017–2019** (584 décès).
   - Alerte de la vue d'ensemble : +11 % par rapport à la moyenne **2010–2021** (617 décès).
   - Les deux sont justes : ce sont deux périodes de référence. Si on te le demande :
     > « La période 2017–2019 est la référence récente d'avant le Covid. Sur toute la période 2010–2021, la hausse est de 11 %. Dans les deux cas, 2022 est au-dessus de la moyenne. »

2. **Permis A : 0,5 ou 7,2 ?**
   - Diapositive 2 et onglet Mobilité : **0,5** permis A pour 100 deux-roues (médiane 2010–2022).
   - Recommandation R03 : **7,2 en 2022**, marqué « valeur atypique, à confirmer ».
   - Réponse :
     > « 2022 sort nettement de la série ; je ne l'ai pas supprimée, je l'ai signalée. C'est pour ça que je raisonne sur la médiane, qui est robuste à ce type de valeur. »

---

## Questions probables du jury

**« Pourquoi ces poids 40 / 35 / 25 ? »**
> « Ce sont des choix d'expert, et je les assume comme tels. C'est justement pour ça qu'ils sont modifiables dans l'outil : un décideur peut tester ses propres priorités. »

**« Votre score dit-il que Mô est la préfecture la plus dangereuse ? »**
> « Non. Il mesure des fragilités : état des routes, accès à la formation, desserte. Les accidents ne sont publiés qu'au niveau national, je ne peux donc pas classer les préfectures par accidentalité. »

**« Les données de routes datent de 2020, est-ce encore valable ? »**
> « C'est une photographie de 2020, et l'outil l'indique partout. C'est d'ailleurs une de mes recommandations : actualiser régulièrement les relevés routiers. »

**« Comment avez-vous rattaché les tronçons aux préfectures ? »**
> En trois étapes : code régional dans le libellé ; sinon appariement avec les géométries (similarité des noms et longueur à ± 5 %) ; sinon toponymes du RGPH-5. 80 tronçons sur 84 sont retrouvés, soit 97 % des kilomètres. *(Détail dans l'accordéon Méthodologie.)*

**« Pourquoi 2010 est écarté dans le graphique d'évolution ? »**
> « La valeur d'accidents de 2010 (3 101) est atypique : elle est deux fois plus basse que 2011. Je la garde dans les données, mais je ne la prends pas comme base 100 pour ne pas fausser l'évolution. »

**« Et si on veut refaire l'analyse avec de nouvelles données ? »**
> « Le traitement est rejouable : `python app.py --rebuild` régénère toutes les données à partir des fichiers sources. »

**« Pourquoi Dash et pas Power BI ? »**
> « Open source, gratuit, rejouable, et il permet des règles métier précises : contrôles qualité, recommandations générées par règles, liens partageables. »

---

## Ce qui a été testé (23 octobre 2026)

| Élément | Résultat |
|---|---|
| Clic sur une barre du classement → filtre région + préfecture | ✅ |
| Filtre conservé en changeant d'onglet | ✅ |
| Filtres Région, Type de véhicule, Catégorie de permis, État routier, Période | ✅ |
| Réinitialiser les filtres | ✅ (ne remet ni la bascule de carte, ni les poids, ni les boutons Volumes/Parts) |
| Bascules : État des routes / Formation, Volumes / Parts %, indicateurs de sécurité, axes du nuage de points | ✅ |
| Comparateur de régions | ✅ |
| Curseurs de pondération | ✅ |
| Filtre de catégorie des recommandations, vues Contrôles / Journal | ✅ |
| Export CSV (recommandations) | ✅ |
| Liens directs `?vue=…&prefecture=…` | ✅ |
| **Cartes** (vue d'ensemble, réseau) | ❌ **non vérifiables ici** : le navigateur de test n'a pas WebGL2. **À tester toi-même sur la machine de la présentation.** |
| Clic **sur la carte** (plutôt que sur le classement) | ❌ non testé, pour la même raison |
| Affichage sur un écran étroit (1024 px) | ⚠️ certains libellés sont coupés (noms de régions). Prévoir un écran d'au moins 1280 px de large, ou un zoom à 90 %. |

## Plan B si ça plante

- Une page blanche ou figée → **F5**, ou sauter sur un des 3 onglets préparés.
- L'application ne démarre plus → montrer les **captures d'écran** et continuer le récit à l'identique.
- Ne jamais déboguer devant le jury. Une phrase suffit : « Je passe sur la vue préparée. »
