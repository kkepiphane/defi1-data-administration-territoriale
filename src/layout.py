"""Page unique au gabarit des cas d'usage du géoportail : carte titre, filtres Région / Préfecture, puis trois colonnes
(indicateurs et top 10 · deux graphiques · carte)."""
from __future__ import annotations

from dash import dcc, get_asset_url, html

from .config import PORTAL_TEAL, REGIONS, UPDATE_LABEL
from .documentation import details_modal
from .figures import config

DROPDOWN_LABELS = {"select_all": "Tout sélectionner", "deselect_all": "Tout désélectionner",
                   "selected_count": "{num_selected} sélectionné(s)", "search": "Rechercher",
                   "clear_search": "Effacer", "clear_selection": "Effacer la sélection",
                   "no_options_found": "Aucun résultat"}
MAP_MODES = [("priorite", "Priorité"), ("reseau", "État des routes"), ("formation", "Auto-écoles")]


# ── Briques ─────────────────────────────────────────────────────────────────────────────

def card(title, *children, sub_id=None, sub=None, tools=None, foot=None, className="", badge=None, question=None):
    head = html.Div([
        html.Div([
            html.Div([html.H2(title), html.Span(badge, className="badge") if badge else None], className="card-title"),
            html.P(question, className="card-question") if question else None,
            html.P(sub, id=sub_id, className="card-sub") if sub_id else (html.P(sub, className="card-sub") if sub else None),
        ], className="card-head-text"),
        html.Div(tools, className="card-tools") if tools is not None else None,
    ], className="card-head")
    return html.Section([head, *children, html.P(foot, className="card-foot") if foot else None],
                        className=f"card {className}".strip())


def graph(id_, filename):
    """Graphique qui remplit sa carte : la hauteur vient du style (page calée sur l'écran), pas de la figure."""
    return dcc.Loading(dcc.Graph(id=id_, config=config(filename), responsive=True, className="fill-graph"),
                       type="dot", color=PORTAL_TEAL, delay_show=250, parent_className="fill",
                       overlay_style={"visibility": "visible", "opacity": 0.45})


def segmented(id_, options, value, className=""):
    return dcc.RadioItems(id=id_, options=[{"label": l, "value": v} for v, l in options], value=value,
                          className=f"seg {className}".strip(), inline=True, persistence=True,
                          persistence_type="memory")


def kpis(id_, n):
    return html.Div(id=id_, className=f"kpis kpis-{n}")


# ── Page ────────────────────────────────────────────────────────────────────────────────

def header():
    return html.Header([
        html.Img(src=get_asset_url("armoiries.png"), alt="Armoiries de la République togolaise", className="hero-logo"),
        html.Div([
            html.H1("Mobilité et sécurité routière"),
            html.P(id="hero-key", className="hero-key"),
        ], className="hero-text"),
        html.Div([
            html.Button([html.I(className="fa-solid fa-circle-info"), "Détails"], id="details-open",
                        className="btn btn-details", n_clicks=0, title="Contexte, indicateurs, sources, méthode, notebooks"),
            html.Button(html.I(className="fa-solid fa-expand"), id="btn-fullscreen", className="btn btn-square",
                        n_clicks=0, title="Plein écran", **{"aria-label": "Plein écran"}),
        ], className="hero-actions"),
    ], className="hero")


def filters(data):
    pref_opts = [{"label": r.prefecture, "value": r.prefecture_key} for r in data.pref.sort_values("prefecture").itertuples()]
    return html.Section([
        html.Div([
            html.Label("Région", htmlFor="f-region"),
            dcc.Dropdown(id="f-region", options=[{"label": r, "value": r} for r in REGIONS], value=None,
                         placeholder="Toutes", clearable=True, searchable=False, labels=DROPDOWN_LABELS),
        ], className="filter"),
        html.Div([
            html.Label("Préfecture", htmlFor="f-pref"),
            dcc.Dropdown(id="f-pref", options=pref_opts, value=None, placeholder="Toutes", clearable=True,
                         labels=DROPDOWN_LABELS),
        ], className="filter"),
    ], className="filters")


def body():
    left = html.Div([
        kpis("kpis", 4),
        card("Top 10 : préfectures prioritaires", html.Div(id="top10", className="top10"), sub_id="top10-sub",
             badge="Territorial", className="top10-card",
             foot="* Auto-écoles pour 100 000 hab. Score : état du réseau, formation, desserte (notebook 05)."),
    ], className="col col-left")
    center = html.Div([
        card("Accidents et décès par an", graph("g-safety", "accidents-deces"), badge="National",
             foot="Publiés au niveau national uniquement : pas de carte des accidents. Blessés : notebook 04."),
        card("État du réseau routier par région", graph("g-state", "etat-reseau-regions"), badge="Territorial",
             foot="Relevé 2020 · cliquez une région pour filtrer."),
    ], className="col col-center")
    right = html.Div([
        card("Où agir en priorité ?", graph("g-map", "carte"), badge="Territorial",
             tools=segmented("map-mode", MAP_MODES, "priorite"), className="map-card",
             foot="Cliquez une préfecture pour filtrer la page."),
    ], className="col col-right")
    return html.Div([left, center, right], className="uc3")


def build_layout(data):
    return html.Div([
        html.Main([
            header(),
            filters(data),
            body(),
        ], className="main"),
        # Pied de page identique à celui du géoportail ; les sources sont dans « Détails »
        html.Footer([html.Span("© République Togolaise"), html.Span(UPDATE_LABEL, className="footer-date")],
                    className="footer"),
        dcc.Location(id="url", refresh=False),
        dcc.Store(id="fullscreen-state"),
        dcc.Store(id="map-size"),  # taille réelle de la carte, pour cadrer le Togo
        details_modal(data),
    ], className="shell")
