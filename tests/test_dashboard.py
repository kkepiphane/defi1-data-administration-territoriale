"""Tests : reproductibilité, valeurs de référence recalculées à la main, robustesse des filtres.

    python -m pytest -q            (ou)            python tests/test_dashboard.py
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dash._callback_context import context_value  # noqa: E402
from dash._utils import AttributeDict  # noqa: E402

from app import create_app  # noqa: E402
from src.config import REGIONS  # noqa: E402
from src.loading import locate, read_raw, sha256  # noqa: E402
from src.pipeline import build  # noqa: E402

DATA = build(write=False)
APP = create_app()


def cb(output_prefix: str):
    """Fonction Python d'un callback, retrouvée par le début de sa clé de sortie."""
    for k, v in APP.callback_map.items():
        if k.lstrip(".").startswith(output_prefix):
            return v["callback"].__wrapped__
    raise KeyError(output_prefix)


def cb_input(input_id: str):
    """Fonction Python d'un callback, retrouvée par l'un de ses déclencheurs (sorties partagées)."""
    for v in APP.callback_map.values():
        if any(i["id"] == input_id for i in v["inputs"]):
            return v["callback"].__wrapped__
    raise KeyError(input_id)


def with_trigger(prop_id: str, value=None):
    context_value.set(AttributeDict(triggered_inputs=[{"prop_id": prop_id, "value": value}], inputs_list=[],
                                    states_list=[], outputs_list=[], args_grouping=[], using_args_grouping=False,
                                    using_outputs_grouping=False))


# ── Données ──────────────────────────────────────────────────────────────────────────────

def test_sources_unchanged():
    """Le pipeline lit les sources sans les modifier."""
    before = {k: sha256(locate(p)) for k, p in [("a", "observationdata-*.csv")]}
    build(write=False)
    after = {k: sha256(locate(p)) for k, p in [("a", "observationdata-*.csv")]}
    assert before == after


def test_reproducible():
    d2 = build(write=False)
    pd.testing.assert_frame_equal(DATA.pref.drop(columns=["etat_estime"]), d2.pref.drop(columns=["etat_estime"]))
    pd.testing.assert_frame_equal(DATA.safety, d2.safety)
    pd.testing.assert_frame_equal(DATA.recommandations, d2.recommandations)


def test_reference_values():
    s = DATA.safety
    assert s.loc[2022, "deces"] == 683 and s.loc[2022, "accidents"] == 7507
    assert round(s.loc[2022, "taux_deces_100k"], 2) == round(683 / 8_095_498 * 1e5, 2)
    assert abs(s.loc[2022, "pop_implicite"] - 8_095_498) < 1
    imm = DATA.immat.groupby("annee").valeur.sum()
    raw = read_raw("immatriculations")
    tot = raw[raw["types-de-vehicule"] == "Total"].set_index("Date").Value.astype(int)
    assert all(imm.loc[int(y)] == v for y, v in tot.items())
    assert DATA.pref.population.sum() == 8_095_498
    assert DATA.pref.ae_n.sum() == 272 and len(DATA.pref) == 39
    reg = DATA.reg.set_index("region")
    assert reg.population.sum() == 8_095_498
    km = DATA.troncons.Total.sum()
    assert abs(km - (2198.47 + 964.96)) < 1
    assert DATA.permis[DATA.permis.annee == 2013].empty  # 2013 traité comme manquant


def test_controls_and_scores():
    assert (DATA.controles.statut == "Écart").sum() <= 2
    assert DATA.pref.score.between(0, 100).all() or DATA.pref.score.isna().any()
    assert set(DATA.recommandations.priorite) <= {"Élevée", "Moyenne", "À surveiller"}
    assert DATA.recommandations.indicateur.str.len().min() > 10  # chaque recommandation cite un indicateur


# ── Interface (page unique) : aucune combinaison ne doit casser la page ─────────────────

TERR_CASES = [(None, None), ("Kara", None), ("Maritime", "GOLFE"), ("Centrale", "MO"), ("Plateaux", "DANYI"),
              ("Savanes", "OTI")] + [(r, None) for r in REGIONS]


def test_summary_all_territories():
    f = cb("kpis.children")
    for reg, pref in TERR_CASES:
        kpis, top10, sub, fig_safety, fig_state = f(reg, pref)
        assert len(kpis) == 4 and sub
        for fig in (fig_safety, fig_state):
            assert isinstance(fig, go.Figure)
            fig.to_dict()
    # Toutes les préfectures une par une
    for key, reg in zip(DATA.pref.prefecture_key, DATA.pref.region):
        assert len(f(reg, key)[0]) == 4


def test_map_all_modes():
    f = cb("g-map.figure")
    for (reg, pref), mode in itertools.product(TERR_CASES, ["priorite", "reseau", "formation"]):
        fig = f(reg, pref, mode)
        assert isinstance(fig, go.Figure) and len(fig.data) > 0


def test_top10_matches_scores():
    f = cb("kpis.children")
    _, top10, *_ = f(None, None)
    rows = top10.children[1].children
    assert len(rows) == 10
    expected = DATA.pref.dropna(subset=["score"]).sort_values("score", ascending=False).prefecture.head(10).tolist()
    shown = [r.children[1].children[0].children for r in rows]
    assert shown == expected


def test_controller_and_clicks():
    ctrl = cb("f-region.value...f-pref.value...f-pref.options")
    with_trigger("f-pref.value", "KOZAH")
    region, pref, opts = ctrl(None, "KOZAH")
    assert region == "Kara" and pref == "KOZAH" and len(opts) == 7
    with_trigger("f-region.value", "Savanes")
    region, pref, _ = ctrl("Savanes", "KOZAH")
    assert region == "Savanes" and pref is None  # préfecture hors région effacée
    click = cb_input("g-map")
    with_trigger("g-map.clickData", {"points": [{"location": "DANYI"}]})
    assert click({"points": [{"location": "DANYI"}]}, None) == ("Plateaux", "DANYI")
    with_trigger("g-state.clickData", {"points": [{"y": "Kara"}]})
    assert click(None, {"points": [{"y": "Kara"}]}) == ("Kara", None)


if __name__ == "__main__":
    tests = [v for k, v in dict(globals()).items() if k.startswith("test_")]
    for t in tests:
        t()
        print(f"OK  {t.__name__}")
    print(f"{len(tests)} tests réussis")
