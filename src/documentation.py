"""Note « Détails » : documentation affichée dans le tableau de bord, sur le modèle des fiches du géoportail
(contexte, indicateurs, sources, constats, recommandations, méthode, limites, choix techniques, notebooks)."""
from __future__ import annotations

from dash import html

from .indicators import limitations

NOTEBOOKS = [
    ("01_inventaire_et_qualite", "sources, fichiers, variables, complétude, contrôles qualité et anomalies"),
    ("02_nettoyage_et_preparation", "chaque transformation des données, avant / après, et rattachement territorial"),
    ("03_indicateurs", "définition, formule et calcul pas à pas de chaque indicateur, vérifications croisées"),
    ("04_analyses_et_resultats", "motorisation, permis, sécurité routière, état du réseau, auto-écoles, croisements"),
    ("05_priorisation_et_recommandations", "score de priorité, sensibilité aux pondérations, recommandations"),
    ("06_dictionnaire_kpi", "chaque KPI : jeux de données, colonnes, calcul, explication"),
]

INDICATOR_DEFS = [
    ("Immatriculations", "Nombre de véhicules immatriculés dans l'année (flux), par type ; total = somme des types "
                         "sélectionnés. Croissance annuelle = (Nₜ / Nₜ₋₁ − 1) × 100 ; TCAM = (N_fin / N_début)^(1/années) − 1."),
    ("Part des deux-roues", "Deux-roues ÷ immatriculations de l'année (types sélectionnés) × 100."),
    ("Permis pour 100 véhicules", "Permis A ÷ deux-roues immatriculés × 100 ; permis B ÷ (voitures + utilitaires "
                                  "légers) × 100, même année."),
    ("Taux d'accidents pour 100 000 hab.", "Valeur publiée (libellé source erroné « accidents mortels »), "
                                           "vérifiée : accidents ÷ population × 100 000."),
    ("Taux de décès pour 100 000 hab.", "Décès ÷ population implicite × 100 000, où population implicite = accidents ÷ "
                                        "taux publié × 100 000 (2022 : identique au RGPH-5)."),
    ("Décès pour 100 accidents", "Indicateur de gravité : décès ÷ accidents × 100."),
    ("Accidents (décès) pour 10 000 immatriculations", "Accidents (décès) ÷ immatriculations de l'année × 10 000. "
                                                      "Proxy de tendance : le parc en circulation n'est pas publié."),
    ("Part du réseau en mauvais état", "Km « mauvais » ÷ km évalués × 100 (relevé 2020). Région : somme exacte des "
                                       "tronçons rattachés. Préfecture : estimation (km de chaque segment × répartition "
                                       "par état de son tronçon)."),
    ("Km dégradés pour 100 000 hab.", "Km en mauvais état ÷ population 2022 × 100 000."),
    ("Desserte routière", "Km de routes classées (longueur géodésique des géométries) ÷ superficie OCHA × 1 000."),
    ("Auto-écoles pour 100 000 hab.", "Auto-écoles recensées (toutes, agréées ou non) ÷ population 2022 × 100 000."),
    ("Score de priorité", "Moyenne pondérée des rangs centiles (0–100, 100 = plus défavorable) de : part en mauvais "
                          "état, déficit d'auto-écoles par habitant, faible densité routière. Élevée ≥ 65, moyenne "
                          "45–65, à surveiller < 45. Mortalité, accidentologie et motorisation sont exclues car "
                          "publiées au niveau national seulement."),
]


def _section(title, *children):
    return html.Section([html.H3(title), *children], className="doc-section")


def _items(pairs):
    return html.Ul([html.Li([html.B(f"{k} : "), v]) for k, v in pairs])


def documentation(data):
    n_roads, n_ae = len(data.roads), len(data.auto_ecoles)
    m = data.troncons.methode_attribution.value_counts()
    code_geo = data.controles.set_index("controle").resultat.get(
        "Région du code = région des géométries appariées", "—")
    return [
        _section("Contexte et objectifs", html.P(
            "Le Togo voit son parc motorisé croître rapidement, porté par les deux-roues, alors que l'accidentalité "
            "reste élevée et qu'une partie du réseau routier classé est dégradée. Ce tableau de bord réunit, dans un "
            "outil unique, la motorisation, la délivrance des permis, l'accidentalité, l'état du réseau routier et "
            "l'offre de formation des conducteurs, afin de :"),
            html.Ul([
                html.Li("suivre l'évolution du risque routier rapporté à la population et au parc ;"),
                html.Li("localiser les territoires qui cumulent réseau dégradé et faible accès à la formation ;"),
                html.Li("prioriser les préfectures et les tronçons, avec des recommandations traçables."),
            ])),
        _section("Les 4 indicateurs de la page", html.Table([
            html.Thead(html.Tr([html.Th("Indicateur"), html.Th("Ce que montre la carte"), html.Th("Portée")])),
            html.Tbody([html.Tr([html.Td(a, className="strong"), html.Td(b), html.Td(c)]) for a, b, c in [
                ("Décès sur les routes", "Nombre de décès de la dernière année publiée (2022) ; l'évolution par "
                 "rapport à l'année précédente s'affiche au survol.", "National (non publié par territoire)"),
                ("Réseau en mauvais état", "Part des km évalués en mauvais état (relevé 2020). Estimation « ≈ » pour "
                 "une préfecture.", "Suit les filtres Région / Préfecture"),
                ("Auto-écoles / 100 000 hab.", "Auto-écoles recensées rapportées à la population 2022.",
                 "Suit les filtres Région / Préfecture"),
                ("Préfectures prioritaires", "Nombre de préfectures dont le score de priorité est ≥ 65 ; devient le "
                 "« Score de priorité » (sur 100) quand une préfecture est choisie.",
                 "Suit les filtres Région / Préfecture"),
            ]]),
        ], className="tbl")),
        _section("Indicateurs clés retenus", html.Table([
            html.Thead(html.Tr([html.Th("Indicateur"), html.Th("Calcul")])),
            html.Tbody([html.Tr([html.Td(a, className="strong"), html.Td(b)]) for a, b in INDICATOR_DEFS]),
        ], className="tbl")),
        _section("Sources de données", _items([
            ("Portail national des données du Togo", f"{len(data.inventory_files)} fichiers CSV : immatriculations "
             "(1990–2022), permis (2007–2022), accidents, blessés et décès (2010–2022), état des routes par tronçon "
             f"(2020), {n_roads} segments de routes classées, {n_ae} auto-écoles géolocalisées."),
            ("RGPH-5 (2022)", "population résidente, du pays au canton, pour les taux par habitant."),
            ("OCHA COD-AB", data.meta.get("source_limites", "limites des préfectures") + "."),
        ])),
        _section("Principaux constats", _items([
            ("Motorisation", "les immatriculations ont presque doublé depuis 2010 ; les deux-roues en représentent "
                             "environ sept sur dix."),
            ("Formation", "très peu de permis A au regard des deux-roues immatriculés ; une large part des "
                          "préfectures n'a aucune auto-école et l'offre est concentrée dans le Grand Lomé."),
            ("Sécurité routière", "les décès de 2022 dépassent la moyenne 2017–2019 ; la croissance du parc n'explique "
                                  "pas à elle seule l'accidentalité."),
            ("Réseau", "la Centrale et les Plateaux ont la plus forte part de réseau en mauvais état ; plusieurs "
                       "routes nationales sont dégradées sur la quasi-totalité de leur longueur."),
        ]), html.P("Chiffres détaillés et graphiques : notebook 04.", className="muted")),
        _section("Recommandations et perspectives", html.Ul([
            html.Li("Contrôles (vitesse, alcool, casque) et chaîne de secours sur les axes nationaux."),
            html.Li("Campagne de permis moto ; antennes et sessions mobiles d'auto-écoles agréées dans les préfectures "
                    "non couvertes."),
            html.Li("Entretien prioritaire des tronçons les plus dégradés et programmes régionaux (Centrale, Plateaux)."),
            html.Li("Géocoder les accidents et publier le parc roulant par région pour affiner la priorisation."),
        ]), html.P(f"{len(data.recommandations)} recommandations, chacune justifiée par un indicateur : notebook 05 "
                   "et data/processed/recommandations.csv.", className="muted")),
        _section("Choix techniques", _items([
            ("Technologie", "Python 3 — Dash et Plotly pour l'interface et les graphiques, pandas et GeoPandas pour "
                            "le traitement ; aucune solution propriétaire."),
            ("Reproductibilité", "les fichiers sources ne sont jamais modifiés ; nettoyage, contrôles et indicateurs "
                                 "sont recalculés à chaque lancement et journalisés (notebooks 01 et 02)."),
            ("Interactivité", "une page unique au gabarit du portail : filtres Région et Préfecture, clic sur la carte "
                              "ou sur le graphique du réseau pour filtrer, trois couches de carte (priorité, état des "
                              "routes, auto-écoles), plein écran."),
            ("Charte", "gabarit et couleurs du géoportail (cartes indicateurs pastel, bouton Détails #005566, police "
                       "Century Gothic) ; thématique Routes : rouge pour la gravité et la série principale, niveaux "
                       "vert / jaune / rouge et cartes en dégradé jaune → rouge."),
        ])),
        _section("Méthode : rattachement territorial des tronçons", html.Ol([
            html.Li(f"Code régional dans le libellé (TGR + M/P/C/K/S) — {m.get('Code régional du libellé', 0)} tronçons."),
            html.Li("Sinon, appariement aux géométries : nom normalisé quasi identique (similarité ≥ 0,92), ou nom proche "
                    f"(≥ 0,60) et longueur concordante à ± 5 % — {m.get('Géométrie appariée', 0)} tronçons."),
            html.Li("Sinon, toponymes du libellé retrouvés dans la nomenclature RGPH-5 — "
                    f"{m.get('Toponymes (RGPH-5)', 0)} tronçons ; non attribués : {m.get('Non attribué', 0)}."),
            html.Li(f"Contrôle : région du code = région des géométries appariées pour {code_geo}."),
        ])),
        _section("Principes de traitement", html.Ul([
            html.Li("Aucune valeur observée n'est modifiée : seuls des libellés (coquilles) et le codage des manquants "
                    "sont corrigés, et chaque opération est journalisée."),
            html.Li("Les valeurs atypiques sont signalées (cercles sur les graphiques), jamais supprimées ni lissées."),
            html.Li("Le Grand Lomé (Golfe, Agoè-Nyivé) est rattaché à la région Maritime, comme dans les bases routes "
                    "et auto-écoles ; il reste distinct au niveau préfectoral."),
            html.Li("Le pipeline est rejouable : python app.py --rebuild régénère data/processed/ à l'identique."),
        ])),
        _section("Limites des données", html.Table([
            html.Thead(html.Tr([html.Th("Limite"), html.Th("Conséquence"), html.Th("Traitement")])),
            html.Tbody([html.Tr([html.Td(r.limite, className="strong"), html.Td(r.consequence), html.Td(r.traitement)])
                        for r in limitations(data).itertuples()]),
        ], className="tbl")),
        _section("Notebooks : la démarche pas à pas", html.P(
            "Le dossier notebooks/ retrace toute l'étude, du fichier brut aux recommandations. Chaque notebook est "
            "livré exécuté (.ipynb) et en version lisible sans Python (notebooks/html/) :"),
            html.Ul([html.Li([html.B(f"{n}.ipynb"), f" — {d}"]) for n, d in NOTEBOOKS])),
    ]


def details_modal(data):
    return html.Div([
        html.Div(id="details-backdrop", className="modal-backdrop", n_clicks=0),
        html.Div([
            html.Div([
                html.H2("Détails et note méthodologique", id="details-title"),
                html.Button("×", id="details-close", className="modal-x", n_clicks=0, title="Fermer",
                            **{"aria-label": "Fermer"}),
            ], className="modal-head"),
            html.Div(documentation(data), className="modal-body"),
            html.Div(html.Button("Fermer", id="details-close-2", className="btn btn-primary", n_clicks=0),
                     className="modal-foot"),
        ], className="modal-box", role="dialog", **{"aria-modal": "true", "aria-labelledby": "details-title"}),
    ], id="details-modal", className="modal", hidden=True)
