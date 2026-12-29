"""Interactions de la page unique : filtres Région / Préfecture, sélection par clic sur la carte et les graphiques,
couches de la carte, note « Détails » et plein écran. Aucune combinaison de filtres ne casse l'interface."""
from __future__ import annotations

import math
from urllib.parse import parse_qs

import numpy as np
import pandas as pd
from dash import Input, Output, ctx, html, no_update

from . import figures as fg, indicators as ind
from .cleaning import fr_num, plural
from .config import ETATS, REGIONS, SEQ_RED, UNAVAILABLE
from .geo import bbox_view

NUM_TYPES = (int, float, np.integer, np.floating)
MAP_SIZE = (520, 700)  # largeur et hauteur de repli, tant que la taille réelle n'est pas connue


def fill(fig):
    """La figure prend la hauteur de sa carte (voir .fill dans assets/style.css)."""
    return fig.update_layout(height=None, autosize=True)


# ── Petites briques d'affichage ─────────────────────────────────────────────────────────

def is_na(v) -> bool:
    return v is None or (isinstance(v, NUM_TYPES) and (math.isnan(v) or math.isinf(v)))


def kpi(label, value, unit="", delta=None, good=None, foot=None, scope="nat", decimals=0, delta_unit="%",
        delta_ref=None, approx=False):
    """Tuile KPI. `good` : 'down' si une baisse est favorable, 'up' si une hausse l'est, None si neutre."""
    if is_na(value):
        val = html.Div(UNAVAILABLE, className="kpi-value na")
    else:
        val = html.Div([("≈ " if approx else "") + fr_num(value, decimals),
                        html.Span(unit, className="kpi-unit") if unit else None], className="kpi-value")
    d = None
    if delta is not None and not is_na(delta):
        arrow = "▲" if delta > 0 else ("▼" if delta < 0 else "■")
        tone = "neutral"
        if good == "down":
            tone = "bad" if delta > 0 else "good"
        elif good == "up":
            tone = "good" if delta > 0 else "bad"
        sign = "+" if delta > 0 else ("−" if delta < 0 else "")
        d = html.Div([html.Span(arrow, className="arrow"),
                      f"{sign}{fr_num(abs(delta), 1 if abs(delta) < 10 else 0)} {delta_unit}"],
                     className=f"kpi-delta {tone}")
    icon, tone = KPI_STYLE.get(label, ("fa-chart-simple", "grey"))
    # Comme demandé par le comité : la carte n'affiche que la valeur et le nom de l'indicateur.
    # Évolution, année, source et portée restent au survol ; les définitions sont dans « Détails ».
    evo = None
    if d is not None:
        evo = f"évolution {d.children[1]}" + (f" vs {delta_ref}" if delta_ref else "")
    hover = " · ".join(t for t in [label, foot, evo,
                                   "national" if scope == "nat" else "suit les filtres territoriaux"] if t)
    return html.Div([
        html.Div([val, html.Span(label, className="kpi-label")], className="kpi-text"),
        html.I(className=f"fa-solid {icon} kpi-icon", **{"aria-hidden": "true"}),
    ], className=f"kpi kpi-{tone}", title=hover)


# Icône (Font Awesome) et teinte pastel de chaque indicateur, comme les cartes du géoportail
KPI_STYLE = {
    "Décès sur les routes": ("fa-triangle-exclamation", "pink"),
    "Réseau en mauvais état": ("fa-road-circle-exclamation", "yellow"),
    "Auto-écoles / 100 000 hab.": ("fa-school", "teal"),
    "Préfectures prioritaires": ("fa-location-dot", "peach"),
    "Score de priorité": ("fa-ranking-star", "peach"),
}


def score_style(score) -> dict:
    """Cellule « Score » colorée sur la rampe jaune → rouge de la carte (même lecture que le portail)."""
    if is_na(score):
        return {}
    i = min(int(score / 100 * (len(SEQ_RED) - 1) + 0.5), len(SEQ_RED) - 1)
    return {"background": SEQ_RED[i], "color": "#FFFFFF" if i >= 3 else "#1A202C"}


def top10_table(sc: pd.DataFrame, selected_key=None):
    d = sc.dropna(subset=["score"]).sort_values("score", ascending=False).head(10)
    if d.empty:
        return html.P("Aucune préfecture classée pour cette sélection.", className="empty-msg")
    rows = [html.Tr([
        html.Td(f"{i}", className="num rank"),
        html.Td([html.Span(r.prefecture, className="strong"), html.Span(r.region, className="sub")]),
        html.Td(f"{fr_num(r.part_mauvais)} %" if pd.notna(r.part_mauvais) else "—", className="num"),
        html.Td(fr_num(r.ae_100k, 1), className="num"),
        html.Td(fr_num(r.score), className="num score", style=score_style(r.score)),
    ], className="on" if r.prefecture_key == selected_key else None,
        title=f"{r.prefecture} : {plural(r.ae_n, 'auto-école')}, priorité {r.priorite.lower()}")
        for i, r in enumerate(d.itertuples(), start=1)]
    return html.Table([
        html.Thead(html.Tr([html.Th("#"), html.Th("Préfecture"),
                            html.Th(["Réseau", html.Br(), "mauvais"], className="num", title="Part du réseau évalué "
                                    "en mauvais état (2020, estimation préfectorale)"),
                            html.Th(["Auto-", html.Br(), "écoles*"], className="num",
                                    title="Auto-écoles pour 100 000 habitants"),
                            html.Th("Score", className="num")])),
        html.Tbody(rows),
    ], className="top-table")


def scope_pref(pref: pd.DataFrame, region, pref_key) -> pd.DataFrame:
    if pref_key:
        return pref[pref.prefecture_key == pref_key]
    if region:
        return pref[pref.region == region]
    return pref


def selected_keys(data, region, pref_key):
    if pref_key:
        return [pref_key]
    if region:
        return list(data.pref.loc[data.pref.region == region, "prefecture_key"])
    return None


def view_for(data, region, pref_key, width=700, height=470):
    bounds = data.views.get(pref_key) or data.views.get(region) or data.views["Togo"]
    pad = 2.6 if pref_key else (1.35 if region else 1.15)  # garder du contexte autour d'une préfecture
    return bbox_view(*bounds, width_px=width, height_px=height, pad=pad)



# ── Enregistrement ──────────────────────────────────────────────────────────────────────

def register(app, data):
    pref_all = data.pref
    nat_ae_rate = pref_all.ae_n.sum() / pref_all.population.sum() * 1e5
    pref_region = dict(zip(pref_all.prefecture_key, pref_all.region))
    flags = data.meta.get("flags", {})
    tr = data.troncons
    sc = ind.priority_scores(pref_all, ind.DEFAULT_WEIGHTS)

    def pref_options(region):
        sub = pref_all if not region else pref_all[pref_all.region == region]
        return [{"label": r.prefecture, "value": r.prefecture_key} for r in sub.sort_values("prefecture").itertuples()]

    # Liens directs : ?region=Kara&prefecture=KOZAH
    @app.callback(Output("f-region", "value", allow_duplicate=True), Output("f-pref", "value", allow_duplicate=True),
                  Input("url", "search"), prevent_initial_call="initial_duplicate")
    def from_url(search):
        q = parse_qs((search or "").lstrip("?"))
        region = q.get("region", [None])[0]
        pref_key = (q.get("prefecture", [None])[0] or "").upper().replace("-", " ") or None
        if pref_key not in pref_region:
            pref_key = None
        if region not in REGIONS:
            region = pref_region.get(pref_key) if pref_key else None
        return (region or no_update), (pref_key or no_update)

    # Note « Détails » : ouverture par le bouton, fermeture par la croix, le bouton Fermer ou le fond
    app.clientside_callback(
        """function() {
            const id = (dash_clientside.callback_context.triggered[0] || {}).prop_id || "";
            return !id.startsWith("details-open");
        }""",
        Output("details-modal", "hidden"),
        Input("details-open", "n_clicks"), Input("details-close", "n_clicks"),
        Input("details-close-2", "n_clicks"), Input("details-backdrop", "n_clicks"),
        prevent_initial_call=True)

    # Plein écran, comme le bouton du portail
    app.clientside_callback(
        """function(n) {
            if (document.fullscreenElement) { document.exitFullscreen(); }
            else if (document.documentElement.requestFullscreen) { document.documentElement.requestFullscreen(); }
            return n;
        }""",
        Output("fullscreen-state", "data"), Input("btn-fullscreen", "n_clicks"), prevent_initial_call=True)

    # Cohérence région ↔ préfecture
    # (pas d'appel initial : il écraserait le filtre lu dans l'adresse ; les options initiales sont dans la page)
    @app.callback(Output("f-region", "value"), Output("f-pref", "value"), Output("f-pref", "options"),
                  Input("f-region", "value"), Input("f-pref", "value"), prevent_initial_call=True)
    def controller(region, pref_key):
        if ctx.triggered_id == "f-pref" and pref_key:
            region = pref_region.get(pref_key, region)
        if pref_key and region and pref_region.get(pref_key) != region:
            pref_key = None
        return region, pref_key, pref_options(region)

    # Sélection par clic : préfecture sur la carte, région sur le graphique de l'état du réseau
    @app.callback(Output("f-region", "value", allow_duplicate=True), Output("f-pref", "value", allow_duplicate=True),
                  Input("g-map", "clickData"), Input("g-state", "clickData"), prevent_initial_call=True)
    def click_select(map_click, state_click):
        try:
            if ctx.triggered_id == "g-map" and map_click:
                key = map_click["points"][0].get("location")
                if key in pref_region:
                    return pref_region[key], key
            elif ctx.triggered_id == "g-state" and state_click:
                reg = state_click["points"][0]["y"]
                if reg in REGIONS:
                    return reg, None
        except (KeyError, IndexError, TypeError):
            pass
        return no_update, no_update

    # Phrase-réponse de l'en-tête : le message à retenir en 3 secondes
    @app.callback(Output("hero-key", "children"), Input("url", "pathname"))
    def hero_key(_):
        high = sc[sc.priorite == "Élevée"].sort_values("score", ascending=False)
        parts = []
        if len(high):
            names = ", ".join(high.prefecture.head(3)) + ("…" if len(high) > 3 else "")
            parts += [html.B(f"{plural(len(high), 'préfecture')} à traiter en priorité"), f" : {names}"]
        y, v = ind.last_valid(data.safety.deces)
        if y:
            parts += [" · ", html.B(f"{fr_num(v)} décès"), f" sur les routes en {y}"]
        part = 100 * tr.Mauvais.sum() / tr.Total.sum() if tr.Total.sum() else np.nan
        if not is_na(part):
            parts += [" · ", html.B(f"{fr_num(part)} %"), " du réseau en mauvais état"]
        return parts

    # Indicateurs, top 10 et graphiques
    @app.callback(Output("kpis", "children"), Output("top10", "children"), Output("top10-sub", "children"),
                  Output("g-safety", "figure"), Output("g-state", "figure"),
                  Input("f-region", "value"), Input("f-pref", "value"))
    def summary(region, pref_key):
        sp = scope_pref(sc, region, pref_key)
        k = []
        s = data.safety
        y_d, v_d = ind.last_valid(s.deces)
        d_d, ref_d = ind.yoy(s.deces)
        k.append(kpi("Décès sur les routes", v_d, delta=d_d, good="down", delta_ref=ref_d,
                     foot=f"{y_d} · national (pas de ventilation territoriale)"))
        if pref_key:
            p = sp.iloc[0]
            k.append(kpi("Réseau en mauvais état", p.part_mauvais, "%", scope="ter", approx=True,
                         foot=f"{p.prefecture} · ≈ {fr_num(p.km_evalue_est)} km évalués (2020)"))
            k.append(kpi("Auto-écoles / 100 000 hab.", p.ae_100k, decimals=1, scope="ter",
                         foot=f"{plural(p.ae_n, 'auto-école')} · moyenne nationale {fr_num(nat_ae_rate, 1)}"))
            rank = int(sc.score.rank(ascending=False, method="min")[sc.prefecture_key == pref_key].iloc[0])
            k.append(kpi("Score de priorité", p.score, " / 100", scope="ter",
                         foot=f"{rank}ᵉ sur {sc.score.notna().sum()} · priorité {str(p.priorite).lower()}"))
        else:
            sub = tr[tr.region == region] if region else tr
            km_eval = sub.Total.sum()
            k.append(kpi("Réseau en mauvais état", 100 * sub.Mauvais.sum() / km_eval if km_eval else np.nan, "%",
                         scope="ter", foot=f"{region or 'Togo'} · {fr_num(km_eval)} km évalués (2020)"))
            k.append(kpi("Auto-écoles / 100 000 hab.", sp.ae_n.sum() / sp.population.sum() * 1e5, decimals=1,
                         scope="ter", foot=f"{plural(sp.ae_n.sum(), 'auto-école')} · {region or 'Togo'}"))
            k.append(kpi("Préfectures prioritaires", (sp.priorite == "Élevée").sum(), scope="ter",
                         foot=f"priorité élevée (score ≥ 65) sur {plural(len(sp), 'préfecture')}"))
        rank_scope = scope_pref(sc, region or pref_region.get(pref_key), None)
        sub_txt = (f"{region or pref_region.get(pref_key)} · score sur 100" if (region or pref_key)
                   else "Togo · score sur 100")
        return (k, top10_table(rank_scope, pref_key), sub_txt, fill(fg.safety_multiples(s, flags, compact=True)),
                fill(fg.state_by_region(data.reg, "part", ETATS, region or pref_region.get(pref_key))))

    # Taille réelle de la carte ; assets/map-size.js la met à jour quand la fenêtre change
    app.clientside_callback("function() { return window.mapSize(); }",
                            Output("map-size", "data"), Input("url", "pathname"))

    # Carte : priorité, état des routes ou accès aux auto-écoles
    @app.callback(Output("g-map", "figure"), Input("f-region", "value"), Input("f-pref", "value"),
                  Input("map-mode", "value"), Input("map-size", "data"))
    def map_(region, pref_key, mode, size=None):
        sel = selected_keys(data, region, pref_key)
        width, height = size or MAP_SIZE
        view = view_for(data, region, pref_key, width, height)
        if mode == "priorite":
            return fill(fg.priority_map(sc, data.pref_geojson, view, sel, height, data.region_geojson))
        sp = scope_pref(sc, region, pref_key)
        ae = data.auto_ecoles if not (region or pref_key) else data.auto_ecoles[
            data.auto_ecoles.prefecture_key.isin(sp.prefecture_key)]
        layers = ["routes"] if mode == "reseau" else ["ae"]
        return fill(fg.road_map(data.roads, data.road_lines, ae, sc, data.pref_geojson, view, ETATS, layers, sel,
                           "formation" if mode == "formation" else "reseau", height, data.road_hover,
                           data.region_geojson))
